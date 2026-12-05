"""Static checks for MTSpec documents.

Level 1  structure   : JSON Schema validation (unknown keys, types, required fields)
Level 2  references  : IDs unique, ``covers`` / operations / parameters / types resolve
Level 3  expressions : syntax, allowed constructs, names in scope, keys of result/state
Level 4  data        : example arguments & expected results conform to data schemas
Level 5  consistency : examples do not contradict contracts (evaluated without the implementation)
Level 6  coverage    : every requirement is covered, every operation is exercised

Every diagnostic carries a JSON pointer, a stable code and (where possible) a
"did you mean" hint, so that an LLM can repair the spec automatically.
"""
from __future__ import annotations

import difflib
import json
from dataclasses import asdict, dataclass
from functools import lru_cache
from importlib import resources
from typing import Any, Iterable

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

from . import expr as X
from .generators import unsupported_keywords
from .loader import Document
from .model import RESERVED_NAMES, RefError, resolve_refs
from .util import validate_value


@dataclass
class Diagnostic:
    severity: str  # error | warning
    code: str
    path: str
    message: str
    hint: str | None = None
    line: int | None = None

    def to_dict(self) -> dict:
        return {k: v for k, v in asdict(self).items() if v is not None}

    def format(self, filename: str = "") -> str:
        loc = f"{filename}:{self.line}" if self.line else filename
        head = f"{loc}: " if loc else ""
        text = f"{head}{self.severity} [{self.code}] {self.path}: {self.message}"
        if self.hint:
            text += f"\n    hint: {self.hint}"
        return text


@lru_cache(maxsize=1)
def spec_schema() -> dict:
    text = resources.files("mtspec").joinpath("schema/mtspec-1.0.schema.json").read_text(encoding="utf-8")
    return json.loads(text)


def _ptr(path: Iterable[Any]) -> str:
    parts = [str(p).replace("~", "~0").replace("/", "~1") for p in path]
    return "/" + "/".join(parts) if parts else "/"


def _suggest(name: str, candidates: Iterable[str]) -> str | None:
    match = difflib.get_close_matches(str(name), [str(c) for c in candidates], n=1, cutoff=0.6)
    return f"did you mean '{match[0]}'?" if match else None


class Linter:
    def __init__(self, doc: Document):
        self.doc = doc
        self.data = doc.data
        self.diags: list[Diagnostic] = []

    # ------------------------------------------------------------- reporting
    def add(self, severity: str, code: str, path: tuple, message: str, hint: str | None = None) -> None:
        self.diags.append(Diagnostic(severity, code, _ptr(path), message, hint, self.doc.line_of(path)))

    def error(self, code: str, path: tuple, message: str, hint: str | None = None) -> None:
        self.add("error", code, path, message, hint)

    def warning(self, code: str, path: tuple, message: str, hint: str | None = None) -> None:
        self.add("warning", code, path, message, hint)

    # ------------------------------------------------------------------- run
    def run(self) -> list[Diagnostic]:
        if not isinstance(self.data, dict):
            self.error("schema", (), "the document must be a mapping (YAML object)")
            return self.diags
        self.check_schema()
        if any(d.severity == "error" for d in self.diags):
            return self.diags  # fix structure first; semantic checks assume a valid shape
        self.prepare()
        self.check_ids()
        self.check_types_and_constants()
        self.check_operations()
        self.check_state()
        self.check_examples()
        self.check_properties()
        self.check_sequences()
        self.check_coverage()
        return self.diags

    # ------------------------------------------------------------- level 1
    def check_schema(self) -> None:
        schema = spec_schema()
        validator = Draft202012Validator(schema)
        for err in sorted(validator.iter_errors(self.data), key=lambda e: [str(p) for p in e.absolute_path]):
            path = tuple(err.absolute_path)
            hint = None
            message = err.message
            if err.validator == "additionalProperties" and isinstance(err.instance, dict):
                allowed = set((err.schema.get("properties") or {}).keys())
                extras = [k for k in err.instance if k not in allowed and not str(k).startswith("x-")]
                for extra in extras:
                    self.error("schema-unknown-key", path + (extra,), f"unknown key '{extra}'",
                               _suggest(extra, allowed) or f"allowed keys: {', '.join(sorted(allowed))}")
                continue
            if err.validator == "required":
                hint = "add the missing field"
            if err.validator == "pattern" and err.schema.get("pattern") == "^[A-Za-z_][A-Za-z0-9_]*$":
                hint = "names must be identifiers (letters, digits, underscore)"
            if len(message) > 300:
                message = message[:297] + "..."
            self.error("schema", path, message, hint)

    # ----------------------------------------------------------------- setup
    def prepare(self) -> None:
        d = self.data
        self.types: dict = d.get("types") or {}
        self.constants: dict = d.get("constants") or {}
        self.ops: dict = d["operations"]
        self.state: dict | None = d.get("state")
        self.stateful = self.state is not None
        self.observe = self.state["observe"] if self.state else None
        self.req_ids = [r["id"] for r in d["requirements"]]
        self.resolved: dict[tuple, Any] = {}
        self.exercised_ops: set[str] = set()
        self.bad_exprs: set[str] = set()

    def resolve(self, schema: Any, path: tuple) -> Any:
        """Resolve refs; report problems once.  Returns None when unusable."""
        if path in self.resolved:
            return self.resolved[path]
        try:
            out = resolve_refs(schema, self.types)
        except RefError as e:
            self.error("unresolved-ref", path, str(e))
            out = None
        if out is not None:
            try:
                Draft202012Validator.check_schema(out)
            except SchemaError as e:
                self.error("bad-data-schema", path, f"invalid JSON Schema: {e.message}")
                out = None
        self.resolved[path] = out
        return out

    def param_schema(self, op: str, param: str) -> Any:
        raw = self.ops[op].get("input", {}).get(param)
        return self.resolve(raw, ("operations", op, "input", param)) if raw is not None else None

    def output_schema(self, op: str) -> Any:
        raw = self.ops[op].get("output")
        return self.resolve(raw, ("operations", op, "output")) if raw is not None else None

    def params(self, op: str) -> list[str]:
        return list((self.ops[op].get("input") or {}).keys())

    # ------------------------------------------------------------- level 2
    def check_ids(self) -> None:
        seen: dict[str, tuple] = {}

        def visit(item_id: str, path: tuple) -> None:
            if item_id in seen:
                self.error("duplicate-id", path + ("id",), f"duplicate id '{item_id}'",
                           f"first defined at {_ptr(seen[item_id])}")
            else:
                seen[item_id] = path

        d = self.data
        for i, r in enumerate(d["requirements"]):
            visit(r["id"], ("requirements", i))
        for name, op in self.ops.items():
            for kind in ("pre", "post"):
                for i, c in enumerate(op.get(kind) or []):
                    visit(c["id"], ("operations", name, kind, i))
        for i, c in enumerate((self.state or {}).get("invariants") or []):
            visit(c["id"], ("state", "invariants", i))
        for section in ("examples", "properties", "sequences"):
            for i, item in enumerate(d.get(section) or []):
                visit(item["id"], (section, i))

    def check_covers(self, covers: list[str] | None, path: tuple) -> None:
        for i, rid in enumerate(covers or []):
            if rid not in self.req_ids:
                self.error("unknown-requirement", path + ("covers", i), f"unknown requirement '{rid}'",
                           _suggest(rid, self.req_ids))

    def check_types_and_constants(self) -> None:
        for name, schema in self.types.items():
            self.resolve(schema, ("types", name))
        for name in self.constants:
            if name in RESERVED_NAMES or name in X.FUNCTIONS:
                self.error("reserved-name", ("constants", name), f"constant name '{name}' is reserved")

    # ------------------------------------------------------------- level 3
    def check_expr(self, src: str, path: tuple, scope: set[str], *, context: str,
                   op: str | None = None) -> Any:
        n_errors = sum(d.severity == "error" for d in self.diags)
        try:
            tree = self._check_expr(src, path, scope, context=context, op=op)
        finally:
            if sum(d.severity == "error" for d in self.diags) > n_errors:
                self.bad_exprs.add(src)
        return tree

    def _check_expr(self, src: str, path: tuple, scope: set[str], *, context: str,
                    op: str | None = None) -> Any:
        try:
            tree = X.parse(src)
        except X.ExprError as e:
            self.error(e.code, path, f"{e.message} in `{src.strip()}`", e.hint)
            return None
        names = X.free_names(tree)
        for name in sorted(names - scope - set(X.ALIASES)):
            hint = None
            if name in ("result",):
                hint = "'result' is only available after a normal return (post, expect, satisfies)"
            elif name in ("state", "old"):
                hint = ("this spec has no 'state' section" if not self.stateful
                        else f"'{name}' is not available in {context}")
            else:
                hint = _suggest(name, scope)
            self.error("unknown-name", path, f"unknown name '{name}' in {context} `{src}`", hint)
        # keys of result / state / old against their schemas
        for root, key in X.attribute_roots(tree):
            schema = None
            if root == "result" and op is not None and "result" in scope:
                schema = self.output_schema(op)
            elif root in ("state", "old") and root in scope and self.observe in self.ops:
                schema = self.output_schema(self.observe)
            if not isinstance(schema, dict) or not isinstance(schema.get("properties"), dict):
                continue
            props = schema["properties"]
            if key in props or key in ("get", "keys", "values", "items"):
                continue
            closed = schema.get("additionalProperties") is False
            (self.error if closed else self.warning)(
                "unknown-key", path,
                f"'{root}.{key}' is not declared in the {'output' if root == 'result' else 'state'} schema",
                _suggest(key, props) or f"declared keys: {', '.join(props)}")
        return tree

    def base_scope(self, op: str | None) -> set[str]:
        scope = set(self.constants) | {"args"}
        if op is not None and op in self.ops:
            scope |= set(self.params(op))
        if self.stateful:
            scope.add("state")
        return scope

    def check_operations(self) -> None:
        for name, op in self.ops.items():
            base = ("operations", name)
            for p, schema in (op.get("input") or {}).items():
                if p in RESERVED_NAMES or p in self.constants:
                    self.error("reserved-name", base + ("input", p),
                               f"parameter name '{p}' clashes with a reserved name or constant")
                resolved = self.param_schema(name, p)
                if resolved is not None:
                    for kw in unsupported_keywords(resolved):
                        self.warning("generator-unsupported", base + ("input", p),
                                     f"generator ignores '{kw}'; generated values are filtered by validation")
            self.output_schema(name)
            declared = op.get("raises")
            for i, pre in enumerate(op.get("pre") or []):
                ppath = base + ("pre", i)
                self.check_covers(pre.get("covers"), ppath)
                self.check_expr(pre["expr"], ppath + ("expr",), self.base_scope(name),
                                context="precondition", op=name)
                raises = (pre.get("otherwise") or {}).get("raises")
                if raises and declared is not None and raises not in declared:
                    self.error("undeclared-error", ppath + ("otherwise", "raises"),
                               f"error '{raises}' is not listed in operations.{name}.raises",
                               _suggest(raises, declared) or f"add '{raises}' to raises")
            post_scope = self.base_scope(name) | {"result"} | ({"old"} if self.stateful else set())
            for i, post in enumerate(op.get("post") or []):
                ppath = base + ("post", i)
                self.check_covers(post.get("covers"), ppath)
                self.check_expr(post["expr"], ppath + ("expr",), post_scope, context="postcondition", op=name)

    def check_state(self) -> None:
        if not self.state:
            return
        obs = self.observe
        if obs not in self.ops:
            self.error("unknown-operation", ("state", "observe"), f"observe operation '{obs}' is not defined",
                       _suggest(obs, self.ops))
        else:
            if self.params(obs):
                self.error("observe-has-params", ("state", "observe"),
                           f"observe operation '{obs}' must not take parameters")
            if "output" not in self.ops[obs]:
                self.warning("observe-no-schema", ("operations", obs),
                             "declare 'output' for the observe operation (the state schema) "
                             "so snapshots and state.<key> references can be checked")
        scope = set(self.constants) | {"state"}
        for i, inv in enumerate(self.state.get("invariants") or []):
            path = ("state", "invariants", i)
            self.check_covers(inv.get("covers"), path)
            self.check_expr(inv["expr"], path + ("expr",), scope, context="invariant")

    # ------------------------------------------------------------- level 4
    def check_call(self, op: str, args: dict | None, path: tuple, *, check_values: bool = True) -> bool:
        if op not in self.ops:
            self.error("unknown-operation", path + ("call",), f"unknown operation '{op}'", _suggest(op, self.ops))
            return False
        self.exercised_ops.add(op)
        args = args or {}
        params = self.params(op)
        for k in args:
            if k not in params:
                self.error("unknown-parameter", path + ("with", k), f"'{op}' has no parameter '{k}'",
                           _suggest(k, params) or f"parameters: {', '.join(params) or 'none'}")
        for p in params:
            if p not in args:
                self.error("missing-parameter", path + ("with",), f"missing argument '{p}' for '{op}'")
        valid = all(p in args for p in params) and all(k in params for k in args)
        if check_values:
            for k, v in args.items():
                if k in params:
                    schema = self.param_schema(op, k)
                    for msg in validate_value(schema, v) if schema is not None else []:
                        valid = False
                        self.error("invalid-argument", path + ("with", k),
                                   f"argument {k}={X.fmt(v)} does not match the parameter schema: {msg}",
                                   "input schemas describe the type domain; express rejected values with pre/otherwise")
        return valid

    def check_expectation(self, op: str, then: dict, path: tuple) -> None:
        if "result" in then and "raises" in then:
            self.error("conflicting-expectation", path, "use either 'result' or 'raises', not both")
        if "message_contains" in then and "raises" not in then:
            self.error("conflicting-expectation", path + ("message_contains",), "'message_contains' requires 'raises'")
        if "state" in then and not self.stateful:
            self.error("no-state", path + ("state",), "'state' expectation requires a 'state' section")
        declared = self.ops[op].get("raises")
        if "raises" in then and declared is not None and then["raises"] not in declared:
            self.error("undeclared-error", path + ("raises",),
                       f"error '{then['raises']}' is not listed in operations.{op}.raises",
                       _suggest(then["raises"], declared))
        if "result" in then:
            schema = self.output_schema(op)
            if schema is not None:
                for msg in validate_value(schema, then["result"]):
                    self.error("invalid-expected-result", path + ("result",),
                               f"expected result does not match the output schema of '{op}': {msg}")
        scope = self.base_scope(op) | ({"old"} if self.stateful else set())
        if "raises" not in then:
            scope.add("result")
        for i, src in enumerate(then.get("satisfies") or []):
            self.check_expr(src, path + ("satisfies", i), scope, context="expectation", op=op)

    def check_steps(self, steps: list[dict] | None, path: tuple) -> None:
        for i, st in enumerate(steps or []):
            spath = path + (i,)
            if self.check_call(st["call"], st.get("with"), spath) and "then" in st:
                self.check_expectation(st["call"], st["then"], spath + ("then",))

    def check_examples(self) -> None:
        for i, ex in enumerate(self.data.get("examples") or []):
            path = ("examples", i)
            self.check_covers(ex["covers"], path)
            if ex.get("given") and not self.stateful:
                self.warning("given-without-state", path + ("given",),
                             "'given' steps have no effect on a stateless spec")
            self.check_steps(ex.get("given"), path + ("given",))
            when = ex["when"]
            if when["call"] not in self.ops:
                self.check_call(when["call"], when.get("with"), path + ("when",))
                continue
            args_ok = self.check_call(when["call"], when.get("with"), path + ("when",))
            self.check_expectation(when["call"], ex["then"], path + ("then",))
            if args_ok and not ex.get("given"):
                self.check_consistency(ex, path)

    # ------------------------------------------------------------- level 5
    def check_consistency(self, ex: dict, path: tuple) -> None:
        """Evaluate contracts on the example's data without running the implementation."""
        op_name = ex["when"]["call"]
        op = self.ops[op_name]
        args = ex["when"].get("with") or {}
        then = ex["then"]
        if any(p not in args for p in self.params(op_name)):
            return
        env = dict(self.constants)
        env.update(args)
        env["args"] = args

        def evaluable(src: str, extra: set[str]) -> bool:
            if src in self.bad_exprs:
                return False
            try:
                names = X.free_names(X.parse(src))
            except X.ExprError:
                return False
            return names <= set(env) | extra | set(X.ALIASES)

        violated: list[dict] = []
        for pre in op.get("pre") or []:
            if not evaluable(pre["expr"], set()):
                continue
            try:
                ok = X.evaluate_bool(pre["expr"], env)
            except (X.EvalError, X.ExprError):
                continue
            if not ok:
                violated.append(pre)
        expected_errors = [p["otherwise"]["raises"] for p in violated if "otherwise" in p]
        undefined = [p for p in violated if "otherwise" not in p]
        ids = ", ".join(p["id"] for p in violated)
        if "raises" in then:
            if expected_errors and not undefined and then["raises"] not in expected_errors:
                self.error("inconsistent-example", path + ("then", "raises"),
                           f"example expects {then['raises']} but violated precondition(s) {ids} "
                           f"require {' or '.join(expected_errors)}")
            return
        if violated:
            self.error("inconsistent-example", path + ("when", "with"),
                       f"example expects a normal return but its arguments violate precondition(s) {ids}",
                       "fix the arguments, or expect the error given by the precondition's 'otherwise'")
            return
        if "result" not in then:
            return
        env["result"] = then["result"]
        for j, post in enumerate(op.get("post") or []):
            if not evaluable(post["expr"], {"result"}):
                continue
            try:
                ok = X.evaluate_bool(post["expr"], env)
            except X.EvalError as e:
                self.warning("consistency-unchecked", path + ("then", "result"),
                             f"cannot evaluate {post['id']} on this example: {e}")
                continue
            if not ok:
                detail = "; ".join(line.strip() for line in X.explain(post["expr"], env))
                self.error("inconsistent-example", path + ("then", "result"),
                           f"expected result contradicts postcondition {post['id']} `{post['expr']}`"
                           + (f" ({detail})" if detail else ""),
                           "either the example or the postcondition is wrong")
        for j, src in enumerate(then.get("satisfies") or []):
            if evaluable(src, {"result"}):
                try:
                    if not X.evaluate_bool(src, env):
                        self.error("inconsistent-example", path + ("then", "satisfies", j),
                                   f"expected result does not satisfy `{src}`")
                except X.EvalError:
                    pass

    # ------------------------------------------------------------- properties
    def check_properties(self) -> None:
        for i, pr in enumerate(self.data.get("properties") or []):
            path = ("properties", i)
            self.check_covers(pr["covers"], path)
            self.check_steps(pr.get("given"), path + ("given",))
            op = pr["call"]
            if op not in self.ops:
                self.error("unknown-operation", path + ("call",), f"unknown operation '{op}'", _suggest(op, self.ops))
                continue
            self.exercised_ops.add(op)
            params = self.params(op)
            for p, schema in (pr.get("forall") or {}).items():
                if p not in params:
                    self.error("unknown-parameter", path + ("forall", p), f"'{op}' has no parameter '{p}'",
                               _suggest(p, params))
                    continue
                resolved = self.resolve(schema, path + ("forall", p))
                if resolved is not None:
                    for kw in unsupported_keywords(resolved):
                        self.warning("generator-unsupported", path + ("forall", p),
                                     f"generator ignores '{kw}'")
            scope = self.base_scope(op)
            for j, src in enumerate(pr.get("assume") or []):
                self.check_expr(src, path + ("assume", j), scope, context="assumption", op=op)
            scope_after = scope | {"result"} | ({"old"} if self.stateful else set())
            for j, src in enumerate(pr.get("expect") or []):
                self.check_expr(src, path + ("expect", j), scope_after, context="property", op=op)
            if not pr.get("expect") and not self.ops[op].get("post") and not self.ops[op].get("output") \
                    and not (self.state or {}).get("invariants"):
                self.warning("vacuous-property", path,
                             "property has no 'expect' and the operation has no postconditions, output schema "
                             "or invariants: it only checks that no unexpected error is raised")

    def check_sequences(self) -> None:
        for i, sq in enumerate(self.data.get("sequences") or []):
            path = ("sequences", i)
            self.check_covers(sq["covers"], path)
            if not self.stateful:
                self.error("no-state", path, "sequences require a 'state' section (stateful system)")
                continue
            self.check_steps(sq.get("given"), path + ("given",))
            ops = sq.get("operations") or [o for o in self.ops if o != self.observe]
            all_params: set[str] = set()
            for j, op in enumerate(ops):
                if op not in self.ops:
                    self.error("unknown-operation", path + ("operations", j), f"unknown operation '{op}'",
                               _suggest(op, self.ops))
                    continue
                self.exercised_ops.add(op)
                all_params |= set(self.params(op))
            for p, schema in (sq.get("params") or {}).items():
                if p not in all_params:
                    self.error("unknown-parameter", path + ("params", p),
                               f"no operation in this sequence has a parameter '{p}'", _suggest(p, all_params))
                    continue
                self.resolve(schema, path + ("params", p))

    # ------------------------------------------------------------- level 6
    def check_coverage(self) -> None:
        # contracts count as coverage only when their operation is exercised by some test
        contract_reqs: set[str] = set()
        for name, op in self.ops.items():
            if name not in self.exercised_ops:
                continue
            for kind in ("pre", "post"):
                for c in op.get(kind) or []:
                    contract_reqs.update(c.get("covers") or [])
        if self.exercised_ops:
            for inv in (self.state or {}).get("invariants") or []:
                contract_reqs.update(inv.get("covers") or [])
        tested_reqs: set[str] = set()
        for section in ("examples", "properties", "sequences"):
            for item in self.data.get(section) or []:
                tested_reqs.update(item.get("covers") or [])
        for i, r in enumerate(self.data["requirements"]):
            rid = r["id"]
            if rid not in tested_reqs and rid not in contract_reqs:
                self.warning("uncovered-requirement", ("requirements", i),
                             f"requirement '{rid}' is not covered by any example, property, sequence "
                             "or exercised contract")
        for name in self.ops:
            if name == self.observe or name in self.exercised_ops:
                continue
            self.warning("untested-operation", ("operations", name),
                         f"operation '{name}' is not exercised by any example, property or sequence")


def lint_document(doc: Document) -> list[Diagnostic]:
    return Linter(doc).run()


def has_errors(diags: list[Diagnostic], strict: bool = False) -> bool:
    return any(d.severity == "error" or (strict and d.severity == "warning") for d in diags)
