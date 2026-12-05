"""Random value generation and shrinking from (a subset of) JSON Schema.

Generation is *boundary biased*: besides uniform values it favours schema
bounds, small values and the "interesting" constants mined from the spec
(numbers in contracts, constants and requirement text, +/-1).  Business rules
such as "free shipping from 5,000 yen" are therefore probed exactly at the
threshold, which uniform sampling would almost never do.
"""
from __future__ import annotations

import json
import math
import random
import re
import string
import uuid
from typing import Any, Iterator

from .util import is_valid

try:  # Python 3.11+
    import re._parser as _sre_parse  # type: ignore[import-not-found]
except ImportError:  # pragma: no cover - Python 3.10
    import sre_parse as _sre_parse  # type: ignore[no-redef]

SUPPORTED_KEYWORDS = frozenset(
    """type enum const minimum maximum exclusiveMinimum exclusiveMaximum multipleOf
    minLength maxLength pattern format items minItems maxItems uniqueItems properties
    required additionalProperties anyOf oneOf allOf examples default title description
    $comment""".split()
)
SUPPORTED_FORMATS = frozenset({"date", "date-time", "email", "uuid"})

DEFAULT_INT_SPAN = 1000
DEFAULT_MAX_ITEMS = 8
DEFAULT_MAX_LENGTH = 12

_ASCII = string.ascii_letters + string.digits
_EXTRA_CHARS = " -_./:@#" + "あいうアイウ漢字界" + "é"


class GenerationError(Exception):
    pass


def unsupported_keywords(schema: Any, _path: str = "") -> list[str]:
    """Keywords the generator ignores (values are then filtered by validation)."""
    found: list[str] = []
    if isinstance(schema, dict):
        for k, v in schema.items():
            if k not in SUPPORTED_KEYWORDS and not k.startswith("x-"):
                found.append(f"{_path}/{k}")
            if k in ("items", "additionalProperties") and isinstance(v, dict):
                found += unsupported_keywords(v, f"{_path}/{k}")
            elif k == "properties" and isinstance(v, dict):
                for pk, pv in v.items():
                    found += unsupported_keywords(pv, f"{_path}/properties/{pk}")
            elif k in ("anyOf", "oneOf", "allOf") and isinstance(v, list):
                for i, sub in enumerate(v):
                    found += unsupported_keywords(sub, f"{_path}/{k}/{i}")
            elif k == "format" and v not in SUPPORTED_FORMATS:
                found.append(f"{_path}/format({v})")
    return found


class Generator:
    def __init__(self, rng: random.Random, numbers: list[int | float] | None = None,
                 strings: list[str] | None = None):
        self.rng = rng
        self.numbers = [n for n in (numbers or []) if isinstance(n, (int, float)) and not isinstance(n, bool)]
        self.strings = list(strings or [])

    # ------------------------------------------------------------------ public
    def generate(self, schema: dict, _depth: int = 0) -> Any:
        if not isinstance(schema, dict):
            raise GenerationError(f"invalid schema {schema!r}")
        for _ in range(100):
            value = self._gen(schema, _depth)
            if is_valid(schema, value):
                return value
        raise GenerationError(
            "could not generate a value satisfying the schema "
            f"{json.dumps(schema, ensure_ascii=False)[:200]}; simplify it or add 'enum'/'examples'"
        )

    # ---------------------------------------------------------------- dispatch
    def _gen(self, s: dict, depth: int) -> Any:
        rng = self.rng
        if "const" in s:
            return s["const"]
        if "enum" in s:
            return rng.choice(s["enum"])
        if s.get("examples") and rng.random() < 0.2:
            return rng.choice(s["examples"])
        if "allOf" in s:
            merged: dict = {k: v for k, v in s.items() if k != "allOf"}
            for sub in s["allOf"]:
                merged.update(sub)
            return self._gen(merged, depth)
        for key in ("anyOf", "oneOf"):
            if key in s:
                base = {k: v for k, v in s.items() if k != key}
                return self._gen({**base, **rng.choice(s[key])}, depth)
        t = s.get("type")
        if isinstance(t, list):
            t = rng.choice(t)
        if t is None:
            if "properties" in s or "required" in s:
                t = "object"
            elif "items" in s:
                t = "array"
            elif any(k in s for k in ("minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum", "multipleOf")):
                t = "integer"
            elif any(k in s for k in ("minLength", "maxLength", "pattern", "format")):
                t = "string"
            else:
                t = rng.choice(["null", "boolean", "integer", "string"])
        if depth > 6 and t in ("array", "object"):
            t = "null"
        return getattr(self, "_gen_" + t.replace("-", "_"))(s, depth)

    # ------------------------------------------------------------------ scalars
    def _gen_null(self, s: dict, depth: int) -> None:
        return None

    def _gen_boolean(self, s: dict, depth: int) -> bool:
        return self.rng.random() < 0.5

    def _int_bounds(self, s: dict) -> tuple[int, int]:
        lo = hi = None
        if "minimum" in s:
            lo = math.ceil(s["minimum"])
        if "exclusiveMinimum" in s:
            v = math.floor(s["exclusiveMinimum"]) + 1
            lo = v if lo is None else max(lo, v)
        if "maximum" in s:
            hi = math.floor(s["maximum"])
        if "exclusiveMaximum" in s:
            v = math.ceil(s["exclusiveMaximum"]) - 1
            hi = v if hi is None else min(hi, v)
        nums = [int(n) for n in self.numbers if abs(n) < 1e15]
        if lo is None and hi is None:
            span = max([DEFAULT_INT_SPAN] + [abs(n) * 2 + 10 for n in nums])
            lo, hi = -DEFAULT_INT_SPAN, span
        elif lo is None:
            assert hi is not None
            lo = hi - max([DEFAULT_INT_SPAN] + [abs(hi - n) * 2 + 10 for n in nums if n <= hi])
        elif hi is None:
            hi = lo + max([DEFAULT_INT_SPAN] + [abs(n - lo) * 2 + 10 for n in nums if n >= lo])
        if lo > hi:
            raise GenerationError(f"empty integer range [{lo}, {hi}]")
        return lo, hi

    def _gen_integer(self, s: dict, depth: int) -> int:
        rng = self.rng
        lo, hi = self._int_bounds(s)
        mult = s.get("multipleOf")
        candidates: list[int]
        r = rng.random()
        if r < 0.15:
            candidates = [lo, hi, lo + 1, hi - 1, 0, 1, -1]
        elif r < 0.40 and self.numbers:
            c = int(round(rng.choice(self.numbers)))
            candidates = [c - 1, c, c + 1]
        elif r < 0.55:
            candidates = list(range(-10, 11))
        else:
            candidates = [rng.randint(lo, hi)]
        candidates = [c for c in candidates if lo <= c <= hi] or [rng.randint(lo, hi)]
        value = rng.choice(candidates)
        if mult:
            m = int(mult)
            value = (value // m) * m
            if value < lo:
                value += m
        return value

    def _gen_number(self, s: dict, depth: int) -> float | int:
        rng = self.rng
        if rng.random() < 0.3:
            return self._gen_integer(s, depth)
        lo = s.get("minimum", s.get("exclusiveMinimum"))
        hi = s.get("maximum", s.get("exclusiveMaximum"))
        if lo is None and hi is None:
            lo, hi = -1000.0, 1000.0
        elif lo is None:
            lo = hi - 1000.0
        elif hi is None:
            hi = lo + 1000.0
        r = rng.random()
        if r < 0.15:
            value = rng.choice([lo, hi, 0.0, 0.5, -0.5])
        elif r < 0.30 and self.numbers:
            c = float(rng.choice(self.numbers))
            value = rng.choice([c, c - 0.01, c + 0.01])
        else:
            value = rng.uniform(lo, hi)
        return round(value, rng.choice([0, 1, 2, 6]))

    def _gen_string(self, s: dict, depth: int) -> str:
        rng = self.rng
        fmt = s.get("format")
        if fmt in SUPPORTED_FORMATS:
            return self._gen_format(fmt)
        if "pattern" in s:
            return self._gen_regex(s["pattern"], s)
        min_len = s.get("minLength", 0)
        max_len = s.get("maxLength", max(min_len, DEFAULT_MAX_LENGTH))
        r = rng.random()
        if r < 0.15 and self.strings:
            cand = rng.choice(self.strings)
            if min_len <= len(cand) <= max_len:
                return cand
        if r < 0.25:
            n = rng.choice([min_len, max_len])
        else:
            n = rng.randint(min_len, max(min_len, min(max_len, min_len + DEFAULT_MAX_LENGTH)))
        alphabet = _ASCII if rng.random() < 0.7 else _ASCII + _EXTRA_CHARS
        return "".join(rng.choice(alphabet) for _ in range(n))

    def _gen_format(self, fmt: str) -> str:
        rng = self.rng
        if fmt == "date":
            return f"{rng.randint(1970, 2099):04d}-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}"
        if fmt == "date-time":
            return (f"{rng.randint(1970, 2099):04d}-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}"
                    f"T{rng.randint(0, 23):02d}:{rng.randint(0, 59):02d}:{rng.randint(0, 59):02d}Z")
        if fmt == "email":
            user = "".join(rng.choice(string.ascii_lowercase) for _ in range(rng.randint(1, 8)))
            return f"{user}@example.com"
        return str(uuid.UUID(int=rng.getrandbits(128), version=4))

    # -------------------------------------------------------------- regex
    def _gen_regex(self, pattern: str, s: dict) -> str:
        try:
            parsed = _sre_parse.parse(pattern)
        except re.error as e:
            raise GenerationError(f"invalid pattern {pattern!r}: {e}") from None
        for _ in range(50):
            try:
                text = self._gen_sub(parsed)
            except GenerationError:
                break
            if re.search(pattern, text) and s.get("minLength", 0) <= len(text) <= s.get("maxLength", 10**9):
                return text
        raise GenerationError(f"cannot generate a string matching pattern {pattern!r}")

    def _gen_sub(self, items: Any) -> str:
        out = []
        for op, av in items:
            name = str(op)
            if name == "LITERAL":
                out.append(chr(av))
            elif name == "NOT_LITERAL":
                out.append(self._pick_char(exclude={chr(av)}))
            elif name == "ANY":
                out.append(self._pick_char())
            elif name == "IN":
                out.append(self._gen_class(av))
            elif name in ("MAX_REPEAT", "MIN_REPEAT", "POSSESSIVE_REPEAT"):
                lo, hi, sub = av
                hi = min(hi, lo + 5)
                out.append("".join(self._gen_sub(sub) for _ in range(self.rng.randint(lo, hi))))
            elif name == "SUBPATTERN":
                out.append(self._gen_sub(av[-1]))
            elif name == "ATOMIC_GROUP":
                out.append(self._gen_sub(av))
            elif name == "BRANCH":
                out.append(self._gen_sub(self.rng.choice(av[1])))
            elif name == "CATEGORY":
                out.append(self._gen_class([(op, av)]))
            elif name in ("AT", "ASSERT", "ASSERT_NOT"):
                continue
            else:
                raise GenerationError(f"unsupported regex construct {name}")
        return "".join(out)

    _CATEGORIES = {
        "CATEGORY_DIGIT": string.digits,
        "CATEGORY_WORD": string.ascii_letters + string.digits + "_",
        "CATEGORY_SPACE": " ",
    }

    def _gen_class(self, items: list) -> str:
        chars: set[str] = set()
        negate = False
        for op, av in items:
            name = str(op)
            if name == "NEGATE":
                negate = True
            elif name == "LITERAL":
                chars.add(chr(av))
            elif name == "RANGE":
                lo, hi = av
                chars.update(chr(c) for c in range(lo, min(hi, lo + 200) + 1))
            elif name == "CATEGORY":
                cat = str(av)
                if cat.startswith("CATEGORY_NOT_"):
                    base = self._CATEGORIES.get("CATEGORY_" + cat[len("CATEGORY_NOT_"):], "")
                    chars.update(c for c in _ASCII + " -_." if c not in base)
                else:
                    chars.update(self._CATEGORIES.get(cat, ""))
        if negate:
            return self._pick_char(exclude=chars)
        if not chars:
            raise GenerationError("empty character class")
        return self.rng.choice(sorted(chars))

    def _pick_char(self, exclude: set[str] | None = None) -> str:
        pool = [c for c in _ASCII + "-_." if c not in (exclude or set())]
        return self.rng.choice(pool)

    # --------------------------------------------------------------- containers
    def _gen_array(self, s: dict, depth: int) -> list:
        rng = self.rng
        min_items = s.get("minItems", 0)
        max_items = s.get("maxItems", max(min_items, DEFAULT_MAX_ITEMS))
        upper = min(max_items, min_items + DEFAULT_MAX_ITEMS)
        n = rng.choice([min_items, rng.randint(min_items, upper), rng.randint(min_items, upper)])
        item_schema = s.get("items", {})
        if not isinstance(item_schema, dict):
            item_schema = {}
        items: list = []
        seen: set[str] = set()
        attempts = 0
        while len(items) < n and attempts < n * 20 + 20:
            attempts += 1
            v = self.generate(item_schema, depth + 1) if item_schema else self._gen({}, depth + 1)
            if s.get("uniqueItems"):
                key = json.dumps(v, sort_keys=True)
                if key in seen:
                    continue
                seen.add(key)
            items.append(v)
        return items

    def _gen_object(self, s: dict, depth: int) -> dict:
        props = s.get("properties", {}) or {}
        required = set(s.get("required", []))
        out: dict = {}
        for name, sub in props.items():
            if name in required or self.rng.random() < 0.5:
                out[name] = self.generate(sub, depth + 1) if isinstance(sub, dict) else None
        for name in required - set(props):
            out[name] = self._gen({}, depth + 1)
        return out

    # ------------------------------------------------------------------ shrinking
    def shrink(self, schema: dict, value: Any) -> Iterator[Any]:
        """Yield simpler candidate values (validity is checked by the caller)."""
        if "const" in schema:
            return
        if "enum" in schema:
            enum = schema["enum"]
            for e in enum:
                if e == value:
                    return
                yield e
            return
        if isinstance(value, bool):
            if value:
                yield False
            return
        if isinstance(value, int):
            yield from self._shrink_int(schema, value)
            return
        if isinstance(value, float):
            target = 0.0
            if value != target:
                yield target
            if value != int(value):
                yield float(int(value))
                yield round(value, 1)
            yield value / 2
            return
        if isinstance(value, str):
            if value == "":
                return
            yield ""
            yield value[: len(value) // 2]
            for i in range(min(len(value), 16)):
                yield value[:i] + value[i + 1:]
            if any(c not in "a0" for c in value):
                yield "".join("0" if c.isdigit() else "a" if c.isalpha() else c for c in value)
            return
        if isinstance(value, list):
            if not value:
                return
            yield []
            yield value[: len(value) // 2]
            for i in range(min(len(value), 16)):
                yield value[:i] + value[i + 1:]
            item_schema = schema.get("items", {}) if isinstance(schema.get("items"), dict) else {}
            for i, item in enumerate(value[:8]):
                for cand in self.shrink(item_schema, item):
                    yield value[:i] + [cand] + value[i + 1:]
            return
        if isinstance(value, dict):
            required = set(schema.get("required", []))
            for k in list(value):
                if k not in required:
                    yield {kk: vv for kk, vv in value.items() if kk != k}
            props = schema.get("properties", {}) or {}
            for k, v in list(value.items()):
                for cand in self.shrink(props.get(k, {}), v):
                    yield {**value, k: cand}

    def _shrink_int(self, schema: dict, value: int) -> Iterator[int]:
        try:
            lo, hi = self._int_bounds(schema) if any(
                k in schema for k in ("minimum", "maximum", "exclusiveMinimum", "exclusiveMaximum")
            ) else (None, None)
        except GenerationError:
            lo, hi = None, None
        target = 0
        if lo is not None and target < lo:
            target = lo
        if hi is not None and target > hi:
            target = hi
        k = value - target
        while k != 0:  # target, then half-way points, finally value -/+ 1
            yield value - k
            k = k // 2 if k > 0 else -((-k) // 2)


def shrink_args(gen: Generator, schemas: dict[str, dict], args: dict[str, Any],
                still_fails, budget: int = 400) -> tuple[dict[str, Any], int]:
    """Greedy shrinking of an argument dict.  Returns (shrunk_args, attempts)."""
    attempts = 0
    current = dict(args)
    improved = True
    while improved and attempts < budget:
        improved = False
        for key in list(current):
            schema = schemas.get(key, {})
            for cand in gen.shrink(schema, current[key]):
                if attempts >= budget:
                    break
                if cand == current[key] or (schema and not is_valid(schema, cand)):
                    continue
                attempts += 1
                trial = {**current, key: cand}
                if still_fails(trial):
                    current = trial
                    improved = True
                    break
    return current, attempts
