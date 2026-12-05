"""MTSpec expression language.

A safe, side-effect-free subset of Python *expressions*.  Contracts, invariants
and property expectations in a spec are written in this language, e.g.::

    result.total == subtotal - result.discount + result.shipping
    implies(coupon, result.discount >= COUPON_AMOUNT)
    all(0 <= state.reserved.get(s, 0) <= n for s, n in state.on_hand.items())

Design notes
------------
* Python expression syntax was chosen because it is the notation LLMs produce
  most reliably and humans can review without training.
* The source is parsed with :mod:`ast` and *interpreted* by this module
  (``eval`` is never used).  Only whitelisted node types, functions and
  non-mutating methods are available, so evaluation cannot perform I/O or
  mutate data.
* Convenience extensions over Python:
  - ``obj.key`` reads a key of a JSON object (``result.total`` == ``result["total"]``)
  - ``true`` / ``false`` / ``null`` are accepted as aliases of ``True`` / ``False`` / ``None``
  - ``implies(a, b)`` is a lazy logical implication
"""
from __future__ import annotations

import ast
import difflib
import json
import math
import re
from functools import lru_cache
from typing import Any, Callable, Iterable

__all__ = [
    "ExprError",
    "EvalError",
    "FUNCTIONS",
    "FUNCTION_DOCS",
    "parse",
    "evaluate",
    "evaluate_bool",
    "free_names",
    "attribute_roots",
    "literal_constants",
    "explain",
    "type_of",
    "fmt",
]

MAX_RANGE = 100_000
MAX_REPEAT = 100_000
MAX_POW_EXPONENT = 4_096

ALIASES = {"true": True, "false": False, "null": None}


class ExprError(Exception):
    """A static problem with an expression (syntax or disallowed construct)."""

    def __init__(self, message: str, *, code: str = "expr-syntax", hint: str | None = None):
        super().__init__(message)
        self.message = message
        self.code = code
        self.hint = hint


class EvalError(Exception):
    """A runtime problem while evaluating an expression."""


# --------------------------------------------------------------------------
# helpers available inside expressions
# --------------------------------------------------------------------------

def type_of(value: Any) -> str:
    """JSON type name of a value."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, int):
        return "integer"
    if isinstance(value, float):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, (list, tuple)):
        return "array"
    if isinstance(value, dict):
        return "object"
    if isinstance(value, (set, frozenset)):
        return "set"
    return type(value).__name__


def _approx(a: Any, b: Any, **kw: Any) -> bool:
    rel = kw.pop("rel", 1e-9)
    tol = kw.pop("abs", kw.pop("tol", 0.0))
    if kw:
        raise EvalError(f"approx() got unexpected keyword(s): {', '.join(kw)}")
    return math.isclose(float(a), float(b), rel_tol=rel, abs_tol=tol)


def _matches(pattern: str, s: Any) -> bool:
    if not isinstance(s, str):
        raise EvalError(f"matches(): second argument must be a string, got {type_of(s)}")
    return re.fullmatch(pattern, s) is not None


def _freeze(v: Any) -> Any:
    if isinstance(v, (dict, list, tuple, set)):
        return json.dumps(v, sort_keys=True, default=str)
    return v


def _all_distinct(xs: Iterable[Any]) -> bool:
    items = list(xs)
    return len({_freeze(x) for x in items}) == len(items)


def _is_sorted(xs: Iterable[Any], reverse: bool = False) -> bool:
    items = list(xs)
    pairs = zip(items, items[1:])
    if reverse:
        return all(a >= b for a, b in pairs)
    return all(a <= b for a, b in pairs)


def _same_except(a: Any, b: Any, *keys: Any) -> bool:
    if not isinstance(a, dict) or not isinstance(b, dict):
        raise EvalError("same_except(a, b, *keys): a and b must be objects")
    excluded = set(keys)
    return {k: v for k, v in a.items() if k not in excluded} == {
        k: v for k, v in b.items() if k not in excluded
    }


def _range(*args: int) -> list[int]:
    r = range(*args)
    if len(r) > MAX_RANGE:
        raise EvalError(f"range() too large ({len(r)} > {MAX_RANGE})")
    return list(r)


def _keys(d: Any) -> list:
    if not isinstance(d, dict):
        raise EvalError(f"keys(): expected object, got {type_of(d)}")
    return list(d.keys())


def _values(d: Any) -> list:
    if not isinstance(d, dict):
        raise EvalError(f"values(): expected object, got {type_of(d)}")
    return list(d.values())


FUNCTIONS: dict[str, Callable[..., Any]] = {
    # Python builtins (pure)
    "len": len,
    "abs": abs,
    "min": min,
    "max": max,
    "sum": sum,
    "all": all,
    "any": any,
    "sorted": sorted,
    "reversed": lambda xs: list(reversed(list(xs))),
    "round": round,
    "int": int,
    "float": float,
    "str": str,
    "bool": bool,
    "list": list,
    "set": set,
    "dict": dict,
    "range": _range,
    "enumerate": lambda xs, start=0: list(enumerate(xs, start)),
    "zip": lambda *xs: list(zip(*xs)),
    "floor": math.floor,
    "ceil": math.ceil,
    # MTSpec helpers
    "approx": _approx,
    "matches": _matches,
    "same_except": _same_except,
    "all_distinct": _all_distinct,
    "is_sorted": _is_sorted,
    "type_of": type_of,
    "keys": _keys,
    "values": _values,
    "implies": lambda a, b: (not a) or b,  # evaluated lazily by the interpreter
}

FUNCTION_DOCS: dict[str, str] = {
    "implies(a, b)": "論理含意。a が偽なら b を評価せず true（遅延評価）",
    "approx(a, b, rel=1e-9, abs=0)": "浮動小数点の近似比較",
    "matches(pattern, s)": "正規表現に s 全体が一致するか（re.fullmatch）",
    "same_except(a, b, *keys)": "オブジェクト a と b が keys 以外で等しいか（フレーム条件用）",
    "all_distinct(xs)": "xs の要素がすべて異なるか",
    "is_sorted(xs, reverse=False)": "xs が整列済みか",
    "type_of(x)": "JSON 型名（'null','boolean','integer','number','string','array','object'）",
    "keys(d) / values(d)": "オブジェクトのキー／値のリスト",
    "floor(x) / ceil(x)": "切り捨て／切り上げ",
}

_STR_METHODS = frozenset(
    "startswith endswith upper lower strip lstrip rstrip split rsplit join find rfind count "
    "replace isdigit isalpha isalnum isspace isupper islower isdecimal isnumeric zfill index "
    "rindex removeprefix removesuffix title capitalize casefold partition rpartition".split()
)
_LIST_METHODS = frozenset({"count", "index"})
_DICT_METHODS = frozenset({"get", "keys", "values", "items"})
_SET_METHODS = frozenset(
    "issubset issuperset union intersection difference symmetric_difference isdisjoint".split()
)

_FORBIDDEN_FUNCS = frozenset(
    "eval exec compile open __import__ getattr setattr delattr globals locals vars input "
    "print exit quit help breakpoint memoryview type object super classmethod staticmethod".split()
)

# --------------------------------------------------------------------------
# parsing and static validation
# --------------------------------------------------------------------------

_ALLOWED_NODES: tuple[type, ...] = (
    ast.Expression, ast.Constant, ast.Name, ast.Load, ast.Store, ast.Attribute,
    ast.Subscript, ast.Slice, ast.List, ast.Tuple, ast.Set, ast.Dict,
    ast.BoolOp, ast.And, ast.Or, ast.BinOp, ast.Add, ast.Sub, ast.Mult, ast.Div,
    ast.FloorDiv, ast.Mod, ast.Pow, ast.UnaryOp, ast.Not, ast.USub, ast.UAdd,
    ast.Compare, ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.In,
    ast.NotIn, ast.Is, ast.IsNot, ast.IfExp, ast.Call, ast.keyword, ast.ListComp,
    ast.SetComp, ast.DictComp, ast.GeneratorExp, ast.comprehension,
)

_NODE_NAMES = {
    "Lambda": "lambda",
    "NamedExpr": "':=' (assignment expression)",
    "JoinedStr": "f-string",
    "FormattedValue": "f-string",
    "Starred": "'*' unpacking",
    "Await": "await",
    "Yield": "yield",
    "YieldFrom": "yield from",
    "BitAnd": "'&' (bitwise and) — use 'and'",
    "BitOr": "'|' (bitwise or) — use 'or'",
    "BitXor": "'^' (xor)",
    "Invert": "'~'",
    "LShift": "'<<'",
    "RShift": "'>>'",
    "MatMult": "'@'",
}

_SYNTAX_HINTS = [
    (re.compile(r"&&"), "use 'and' instead of '&&'"),
    (re.compile(r"\|\|"), "use 'or' instead of '||'"),
    (re.compile(r"===|!=="), "use '==' / '!=' instead of '===' / '!=='"),
    (re.compile(r"!(?!=)"), "use 'not x' instead of '!x'"),
    (re.compile(r"=>|==>|->"), "write implication as implies(a, b)"),
    (re.compile(r"\?.*:"), "use 'a if cond else b' instead of 'cond ? a : b'"),
    (re.compile(r"(?<![=!<>])=(?!=)"), "use '==' for comparison"),
]


def _syntax_hint(src: str) -> str | None:
    hints = [h for pat, h in _SYNTAX_HINTS if pat.search(src)]
    return "; ".join(hints) if hints else None


def _suggest(name: str, candidates: Iterable[str]) -> str | None:
    match = difflib.get_close_matches(name, list(candidates), n=1, cutoff=0.6)
    return f"did you mean '{match[0]}'?" if match else None


def _check(tree: ast.AST) -> None:
    for node in ast.walk(tree):
        if not isinstance(node, _ALLOWED_NODES):
            name = type(node).__name__
            desc = _NODE_NAMES.get(name, name)
            raise ExprError(
                f"{desc} is not allowed in MTSpec expressions",
                code="expr-disallowed",
                hint="expressions must be side-effect free Python expressions; "
                "see the reference for allowed constructs",
            )
        if isinstance(node, ast.Attribute) and node.attr.startswith("_"):
            raise ExprError(
                f"access to private attribute '{node.attr}' is not allowed",
                code="expr-disallowed",
            )
        if isinstance(node, ast.Dict) and any(k is None for k in node.keys):
            raise ExprError("'**' dict unpacking is not allowed", code="expr-disallowed")
        if isinstance(node, ast.comprehension) and node.is_async:
            raise ExprError("async comprehensions are not allowed", code="expr-disallowed")
        if isinstance(node, ast.Call):
            if any(k.arg is None for k in node.keywords):
                raise ExprError("'**' keyword unpacking is not allowed", code="expr-disallowed")
            func = node.func
            if isinstance(func, ast.Name):
                if func.id in _FORBIDDEN_FUNCS:
                    raise ExprError(f"function '{func.id}' is not allowed", code="expr-disallowed")
                if func.id not in FUNCTIONS:
                    raise ExprError(
                        f"unknown function '{func.id}'",
                        code="expr-unknown-function",
                        hint=_suggest(func.id, FUNCTIONS)
                        or "available: " + ", ".join(sorted(FUNCTIONS)),
                    )
            elif not isinstance(func, ast.Attribute):
                raise ExprError("only named functions and methods can be called", code="expr-disallowed")
        if isinstance(node, ast.Compare):
            for op, comp in zip(node.ops, node.comparators):
                if isinstance(op, (ast.Is, ast.IsNot)):
                    is_none = (isinstance(comp, ast.Constant) and comp.value is None) or (
                        isinstance(comp, ast.Name) and comp.id in ("null", "None")
                    )
                    if not is_none:
                        raise ExprError(
                            "'is' / 'is not' may only be used with None",
                            code="expr-disallowed",
                            hint="use '==' / '!=' to compare values",
                        )


@lru_cache(maxsize=4096)
def parse(src: str) -> ast.Expression:
    """Parse and validate an expression.  Raises :class:`ExprError`."""
    if not isinstance(src, str) or not src.strip():
        raise ExprError("expression must be a non-empty string")
    text = src.strip()
    try:
        tree = ast.parse(text, mode="eval")
    except SyntaxError as first:
        try:  # multi-line YAML block scalars: allow implicit line joining
            tree = ast.parse("(" + text + ")", mode="eval")
        except SyntaxError:
            raise ExprError(
                f"syntax error: {first.msg} (column {first.offset})",
                code="expr-syntax",
                hint=_syntax_hint(text),
            ) from None
    _check(tree)
    return tree


# --------------------------------------------------------------------------
# static analysis helpers (used by the linter and the generator)
# --------------------------------------------------------------------------

def _target_names(target: ast.AST) -> set[str]:
    return {n.id for n in ast.walk(target) if isinstance(n, ast.Name)}


def free_names(tree: ast.AST) -> set[str]:
    """Names referenced by an expression that are not bound by a comprehension."""
    out: set[str] = set()

    def visit(node: ast.AST, bound: frozenset[str]) -> None:
        if isinstance(node, ast.Name):
            if isinstance(node.ctx, ast.Load) and node.id not in bound:
                out.add(node.id)
            return
        if isinstance(node, (ast.ListComp, ast.SetComp, ast.GeneratorExp, ast.DictComp)):
            b = set(bound)
            for gen in node.generators:
                visit(gen.iter, frozenset(b))
                b |= _target_names(gen.target)
                for cond in gen.ifs:
                    visit(cond, frozenset(b))
            if isinstance(node, ast.DictComp):
                visit(node.key, frozenset(b))
                visit(node.value, frozenset(b))
            else:
                visit(node.elt, frozenset(b))
            return
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            for a in node.args:
                visit(a, bound)
            for k in node.keywords:
                visit(k.value, bound)
            return
        for child in ast.iter_child_nodes(node):
            visit(child, bound)

    visit(tree, frozenset())
    return out


def attribute_roots(tree: ast.AST) -> list[tuple[str, str]]:
    """``(root, key)`` pairs for ``root.key`` and ``root["key"]`` where root is a bare name."""
    pairs: list[tuple[str, str]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name):
            pairs.append((node.value.id, node.attr))
        elif (
            isinstance(node, ast.Subscript)
            and isinstance(node.value, ast.Name)
            and isinstance(node.slice, ast.Constant)
            and isinstance(node.slice.value, str)
        ):
            pairs.append((node.value.id, node.slice.value))
    return pairs


def literal_constants(tree: ast.AST) -> tuple[list[int | float], list[str]]:
    """Numeric and string literals appearing in an expression."""
    numbers: list[int | float] = []
    strings: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            v = node.value
            if isinstance(v, bool) or v is None:
                continue
            if isinstance(v, (int, float)):
                numbers.append(v)
            elif isinstance(v, str):
                strings.append(v)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            if isinstance(node.operand, ast.Constant) and isinstance(node.operand.value, (int, float)) \
                    and not isinstance(node.operand.value, bool):
                numbers.append(-node.operand.value)
    return numbers, strings


# --------------------------------------------------------------------------
# evaluation
# --------------------------------------------------------------------------

def _method(obj: Any, name: str) -> Callable[..., Any] | None:
    if isinstance(obj, dict) and name in _DICT_METHODS:
        if name == "get":
            return obj.get
        bound = getattr(obj, name)
        return lambda: list(bound())
    if isinstance(obj, str) and name in _STR_METHODS:
        return getattr(obj, name)
    if isinstance(obj, (list, tuple)) and name in _LIST_METHODS:
        return getattr(obj, name)
    if isinstance(obj, (set, frozenset)) and name in _SET_METHODS:
        return getattr(obj, name)
    return None


def _get_attr(obj: Any, name: str) -> Any:
    if isinstance(obj, dict):
        if name in obj:
            return obj[name]
        m = _method(obj, name)
        if m is not None:
            return m
        keys = [k for k in obj.keys() if isinstance(k, str)]
        hint = _suggest(name, keys)
        raise EvalError(
            f"object has no key '{name}'"
            + (f" ({hint})" if hint else f" (keys: {', '.join(keys[:10]) or 'none'})")
        )
    m = _method(obj, name)
    if m is not None:
        return m
    raise EvalError(f"cannot access '.{name}' on {type_of(obj)} value {fmt(obj)}")


_BINOPS: dict[type, tuple[str, Callable[[Any, Any], Any]]] = {
    ast.Add: ("+", lambda a, b: a + b),
    ast.Sub: ("-", lambda a, b: a - b),
    ast.Mult: ("*", lambda a, b: a * b),
    ast.Div: ("/", lambda a, b: a / b),
    ast.FloorDiv: ("//", lambda a, b: a // b),
    ast.Mod: ("%", lambda a, b: a % b),
    ast.Pow: ("**", lambda a, b: a ** b),
}

_CMPOPS: dict[type, Callable[[Any, Any], bool]] = {
    ast.Eq: lambda a, b: a == b,
    ast.NotEq: lambda a, b: a != b,
    ast.Lt: lambda a, b: a < b,
    ast.LtE: lambda a, b: a <= b,
    ast.Gt: lambda a, b: a > b,
    ast.GtE: lambda a, b: a >= b,
    ast.In: lambda a, b: a in b,
    ast.NotIn: lambda a, b: a not in b,
    ast.Is: lambda a, b: a is b,
    ast.IsNot: lambda a, b: a is not b,
}


class _Interpreter:
    def __init__(self, env: dict[str, Any], on_implies: Callable[[bool], None] | None):
        self.env = env
        self.on_implies = on_implies

    def ev(self, node: ast.AST, local: dict[str, Any]) -> Any:
        method = getattr(self, "_" + type(node).__name__, None)
        if method is None:  # pragma: no cover - guarded by _check
            raise EvalError(f"unsupported construct {type(node).__name__}")
        return method(node, local)

    # literals & names -------------------------------------------------------
    def _Constant(self, n: ast.Constant, local: dict) -> Any:
        return n.value

    def _Name(self, n: ast.Name, local: dict) -> Any:
        if n.id in local:
            return local[n.id]
        if n.id in self.env:
            return self.env[n.id]
        if n.id in ALIASES:
            return ALIASES[n.id]
        hint = _suggest(n.id, list(local) + list(self.env))
        raise EvalError(f"unknown name '{n.id}'" + (f" ({hint})" if hint else ""))

    def _List(self, n: ast.List, local: dict) -> list:
        return [self.ev(e, local) for e in n.elts]

    def _Tuple(self, n: ast.Tuple, local: dict) -> tuple:
        return tuple(self.ev(e, local) for e in n.elts)

    def _Set(self, n: ast.Set, local: dict) -> set:
        try:
            return {self.ev(e, local) for e in n.elts}
        except TypeError as e:
            raise EvalError(f"set element is not hashable: {e}") from None

    def _Dict(self, n: ast.Dict, local: dict) -> dict:
        return {self.ev(k, local): self.ev(v, local) for k, v in zip(n.keys, n.values)}  # type: ignore[arg-type]

    # access -----------------------------------------------------------------
    def _Attribute(self, n: ast.Attribute, local: dict) -> Any:
        return _get_attr(self.ev(n.value, local), n.attr)

    def _Subscript(self, n: ast.Subscript, local: dict) -> Any:
        obj = self.ev(n.value, local)
        idx = self.ev(n.slice, local)
        try:
            return obj[idx]
        except KeyError:
            keys = list(obj.keys())[:10] if isinstance(obj, dict) else []
            raise EvalError(f"key {fmt(idx)} not found (keys: {', '.join(map(str, keys)) or 'none'})") from None
        except IndexError:
            raise EvalError(f"index {fmt(idx)} out of range (length {len(obj)})") from None
        except TypeError:
            raise EvalError(f"cannot index {type_of(obj)} with {type_of(idx)} {fmt(idx)}") from None

    def _Slice(self, n: ast.Slice, local: dict) -> slice:
        parts = [self.ev(p, local) if p is not None else None for p in (n.lower, n.upper, n.step)]
        return slice(*parts)

    # operators ----------------------------------------------------------------
    def _BoolOp(self, n: ast.BoolOp, local: dict) -> Any:
        if isinstance(n.op, ast.And):
            value: Any = True
            for v in n.values:
                value = self.ev(v, local)
                if not value:
                    return value
            return value
        value = False
        for v in n.values:
            value = self.ev(v, local)
            if value:
                return value
        return value

    def _UnaryOp(self, n: ast.UnaryOp, local: dict) -> Any:
        v = self.ev(n.operand, local)
        try:
            if isinstance(n.op, ast.Not):
                return not v
            if isinstance(n.op, ast.USub):
                return -v
            return +v
        except TypeError:
            raise EvalError(f"bad operand type for unary operator: {type_of(v)}") from None

    def _BinOp(self, n: ast.BinOp, local: dict) -> Any:
        a = self.ev(n.left, local)
        b = self.ev(n.right, local)
        sym, fn = _BINOPS[type(n.op)]
        if isinstance(n.op, ast.Pow) and isinstance(b, (int, float)) and abs(b) > MAX_POW_EXPONENT:
            raise EvalError(f"exponent too large: {b}")
        if isinstance(n.op, ast.Mult):
            for seq, k in ((a, b), (b, a)):
                if isinstance(seq, (str, list, tuple)) and isinstance(k, int) and k > MAX_REPEAT:
                    raise EvalError(f"sequence repetition too large: {k}")
        try:
            return fn(a, b)
        except ZeroDivisionError:
            raise EvalError(f"division by zero in '{sym}'") from None
        except (TypeError, ValueError, OverflowError) as e:
            raise EvalError(
                f"cannot apply '{sym}' to {type_of(a)} {fmt(a)} and {type_of(b)} {fmt(b)} ({e})"
            ) from None

    def _Compare(self, n: ast.Compare, local: dict) -> bool:
        left = self.ev(n.left, local)
        for op, comp in zip(n.ops, n.comparators):
            right = self.ev(comp, local)
            try:
                ok = _CMPOPS[type(op)](left, right)
            except TypeError:
                raise EvalError(
                    f"cannot compare {type_of(left)} {fmt(left)} with {type_of(right)} {fmt(right)}"
                ) from None
            if not ok:
                return False
            left = right
        return True

    def _IfExp(self, n: ast.IfExp, local: dict) -> Any:
        return self.ev(n.body, local) if self.ev(n.test, local) else self.ev(n.orelse, local)

    # calls ------------------------------------------------------------------
    def _Call(self, n: ast.Call, local: dict) -> Any:
        if isinstance(n.func, ast.Name):
            name = n.func.id
            if name == "implies":
                if len(n.args) != 2 or n.keywords:
                    raise EvalError("implies(a, b) takes exactly two arguments")
                cond = self.ev(n.args[0], local)
                if not isinstance(cond, bool):
                    raise EvalError(f"implies(): condition must be boolean, got {type_of(cond)} {fmt(cond)}")
                if self.on_implies is not None:
                    self.on_implies(cond)
                if not cond:
                    return True
                return self.ev(n.args[1], local)
            fn = FUNCTIONS.get(name)
            if fn is None:  # pragma: no cover - guarded by _check
                raise EvalError(f"unknown function '{name}'")
        else:
            assert isinstance(n.func, ast.Attribute)
            name = n.func.attr
            obj = self.ev(n.func.value, local)
            if isinstance(obj, dict) and name in obj and name not in _DICT_METHODS:
                raise EvalError(f"'{name}' is a value, not a method")
            fn = _method(obj, name)
            if fn is None:
                raise EvalError(f"method '{name}' is not available on {type_of(obj)}")
        args = [self.ev(a, local) for a in n.args]
        kwargs = {k.arg: self.ev(k.value, local) for k in n.keywords}
        try:
            return fn(*args, **kwargs)
        except EvalError:
            raise
        except Exception as e:  # noqa: BLE001 - convert to evaluation error
            raise EvalError(f"{name}() failed: {type(e).__name__}: {e}") from None

    # comprehensions -----------------------------------------------------------
    def _iterate(self, generators: list[ast.comprehension], local: dict, emit: Callable[[dict], None]) -> None:
        if not generators:
            emit(local)
            return
        gen = generators[0]
        iterable = self.ev(gen.iter, local)
        if isinstance(iterable, dict):
            iterable = list(iterable.keys())
        try:
            items = list(iterable)
        except TypeError:
            raise EvalError(f"cannot iterate over {type_of(iterable)}") from None
        for item in items:
            scope = dict(local)
            self._bind(gen.target, item, scope)
            if all(self.ev(c, scope) for c in gen.ifs):
                self._iterate(generators[1:], scope, emit)

    def _bind(self, target: ast.AST, value: Any, scope: dict) -> None:
        if isinstance(target, ast.Name):
            scope[target.id] = value
            return
        if isinstance(target, (ast.Tuple, ast.List)):
            try:
                values = list(value)
            except TypeError:
                raise EvalError(f"cannot unpack {type_of(value)}") from None
            if len(values) != len(target.elts):
                raise EvalError(f"cannot unpack {len(values)} values into {len(target.elts)} names")
            for t, v in zip(target.elts, values):
                self._bind(t, v, scope)
            return
        raise EvalError("unsupported comprehension target")

    def _ListComp(self, n: ast.ListComp, local: dict) -> list:
        out: list = []
        self._iterate(n.generators, local, lambda s: out.append(self.ev(n.elt, s)))
        return out

    _GeneratorExp = _ListComp  # evaluated eagerly

    def _SetComp(self, n: ast.SetComp, local: dict) -> set:
        out: list = []
        self._iterate(n.generators, local, lambda s: out.append(self.ev(n.elt, s)))
        try:
            return set(out)
        except TypeError as e:
            raise EvalError(f"set element is not hashable: {e}") from None

    def _DictComp(self, n: ast.DictComp, local: dict) -> dict:
        out: dict = {}

        def emit(s: dict) -> None:
            out[self.ev(n.key, s)] = self.ev(n.value, s)

        self._iterate(n.generators, local, emit)
        return out


def evaluate(src: str, env: dict[str, Any], *, on_implies: Callable[[bool], None] | None = None) -> Any:
    """Evaluate an expression in ``env``.  Raises ExprError / EvalError."""
    tree = parse(src)
    try:
        return _Interpreter(env, on_implies).ev(tree.body, {})
    except RecursionError:
        raise EvalError("expression nesting too deep") from None


def evaluate_bool(src: str, env: dict[str, Any], *, on_implies: Callable[[bool], None] | None = None) -> bool:
    value = evaluate(src, env, on_implies=on_implies)
    if not isinstance(value, bool):
        raise EvalError(f"expression must evaluate to true/false, got {type_of(value)} {fmt(value)}")
    return value


# --------------------------------------------------------------------------
# explanations for failed boolean expressions
# --------------------------------------------------------------------------

def fmt(value: Any, limit: int = 160) -> str:
    try:
        text = json.dumps(value, ensure_ascii=False, sort_keys=True, default=_json_default)
    except (TypeError, ValueError):
        text = repr(value)
    return text if len(text) <= limit else text[: limit - 3] + "..."


def _json_default(o: Any) -> Any:
    if isinstance(o, (set, frozenset)):
        return sorted(o, key=repr)
    if isinstance(o, tuple):
        return list(o)
    return repr(o)


def explain(src: str, env: dict[str, Any]) -> list[str]:
    """Best-effort explanation of why a boolean expression evaluated to false."""
    lines: list[str] = []
    try:
        tree = parse(src)
        interp = _Interpreter(env, None)
        _explain_node(tree.body, {}, interp, lines, depth=0)
    except Exception as e:  # noqa: BLE001 - explanations must never crash
        lines.append(f"(explanation unavailable: {e})")
    return lines


def _explain_node(node: ast.AST, local: dict, interp: _Interpreter, lines: list[str], depth: int) -> None:
    if depth > 6:
        return
    src = ast.unparse(node)
    if isinstance(node, ast.BoolOp) and isinstance(node.op, ast.And):
        for v in node.values:
            if not interp.ev(v, local):
                lines.append(f"false: {ast.unparse(v)}")
                _explain_node(v, local, interp, lines, depth + 1)
                return
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
        name = node.func.id
        if name == "implies" and len(node.args) == 2:
            lines.append(f"condition holds: {ast.unparse(node.args[0])}")
            lines.append(f"but false: {ast.unparse(node.args[1])}")
            _explain_node(node.args[1], local, interp, lines, depth + 1)
            return
        if name == "all" and len(node.args) == 1 and isinstance(node.args[0], (ast.GeneratorExp, ast.ListComp)):
            comp = node.args[0]
            found: list[dict] = []

            def emit(scope: dict) -> None:
                if not found and not interp.ev(comp.elt, scope):
                    found.append(scope)

            interp._iterate(comp.generators, local, emit)
            if found:
                bound = {k: v for k, v in found[0].items() if k not in local}
                desc = ", ".join(f"{k}={fmt(v)}" for k, v in bound.items())
                lines.append(f"counterexample element: {desc}")
                _explain_node(comp.elt, found[0], interp, lines, depth + 1)
            return
    if isinstance(node, ast.Compare):
        operands = [node.left, *node.comparators]
        for i, op in enumerate(node.ops):
            a = interp.ev(operands[i], local)
            b = interp.ev(operands[i + 1], local)
            if not _CMPOPS[type(op)](a, b):
                for part, val in ((operands[i], a), (operands[i + 1], b)):
                    text = ast.unparse(part)
                    if not isinstance(part, ast.Constant):
                        lines.append(f"  {text} = {fmt(val)}")
                return
        return
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
        lines.append(f"true (but negated): {ast.unparse(node.operand)}")
        return
    if not isinstance(node, (ast.Constant, ast.Name)) and depth == 0:
        lines.append(f"  {src} = {fmt(interp.ev(node, local))}")
