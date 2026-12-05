"""Shared helpers: JSON normalisation, comparison and JSON Schema validation."""
from __future__ import annotations

import dataclasses
import datetime as _dt
import decimal
import enum
import json
import math
from functools import lru_cache
from typing import Any

from jsonschema import Draft202012Validator

from .expr import fmt


def to_jsonable(value: Any, _depth: int = 0) -> Any:
    """Convert an implementation's return value into plain JSON data.

    Raises TypeError for values that have no JSON representation.
    The result never aliases the input, so snapshots stay independent.
    """
    if _depth > 100:
        raise TypeError("value nested too deeply (cycle?)")
    if value is None or isinstance(value, (bool, str)):
        return value
    if isinstance(value, int):
        return int(value)
    if isinstance(value, float):
        if not math.isfinite(value):
            raise TypeError(f"non-finite number {value!r} is not valid JSON")
        return value
    if isinstance(value, enum.Enum):
        return to_jsonable(value.value, _depth + 1)
    if isinstance(value, decimal.Decimal):
        return int(value) if value == value.to_integral_value() else float(value)
    if isinstance(value, (_dt.datetime, _dt.date, _dt.time)):
        return value.isoformat()
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            if isinstance(k, enum.Enum):
                k = k.value
            if not isinstance(k, (str, int)) or isinstance(k, bool):
                raise TypeError(f"object key {k!r} is not a string")
            out[str(k)] = to_jsonable(v, _depth + 1)
        return out
    if isinstance(value, (list, tuple)):
        return [to_jsonable(v, _depth + 1) for v in value]
    if isinstance(value, (set, frozenset)):
        items = [to_jsonable(v, _depth + 1) for v in value]
        return sorted(items, key=lambda x: json.dumps(x, sort_keys=True))
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return {f.name: to_jsonable(getattr(value, f.name), _depth + 1) for f in dataclasses.fields(value)}
    for attr in ("model_dump", "to_dict", "_asdict"):
        fn = getattr(value, attr, None)
        if callable(fn):
            return to_jsonable(fn(), _depth + 1)
    raise TypeError(f"value of type {type(value).__name__} is not JSON-serialisable")


def json_equal(a: Any, b: Any) -> bool:
    """Deep equality with JSON semantics (bool is not a number; 1 == 1.0)."""
    if isinstance(a, bool) or isinstance(b, bool):
        return isinstance(a, bool) and isinstance(b, bool) and a == b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return a == b
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(json_equal(a[k], b[k]) for k in a)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return len(a) == len(b) and all(json_equal(x, y) for x, y in zip(a, b))
    return type(a) is type(b) and a == b


def partial_match(expected: Any, actual: Any, path: str = "") -> list[str]:
    """Objects in ``expected`` match subsets of ``actual``; everything else must be equal."""
    if isinstance(expected, dict):
        if not isinstance(actual, dict):
            return [f"{path or '/'}: expected object, got {fmt(actual)}"]
        problems: list[str] = []
        for k, v in expected.items():
            if k not in actual:
                problems.append(f"{path}/{k}: missing (expected {fmt(v)})")
            else:
                problems.extend(partial_match(v, actual[k], f"{path}/{k}"))
        return problems
    if not json_equal(expected, actual):
        return [f"{path or '/'}: expected {fmt(expected)}, got {fmt(actual)}"]
    return []


@lru_cache(maxsize=2048)
def _validator(schema_json: str) -> Draft202012Validator:
    return Draft202012Validator(json.loads(schema_json))


def validator_for(schema: dict) -> Draft202012Validator:
    return _validator(json.dumps(schema, sort_keys=True))


def validate_value(schema: dict | None, value: Any) -> list[str]:
    """Return human-readable validation errors of ``value`` against a data schema."""
    if schema is None:
        return []
    errors = sorted(validator_for(schema).iter_errors(value), key=lambda e: list(e.absolute_path))
    out = []
    for e in errors[:5]:
        where = "/" + "/".join(str(p) for p in e.absolute_path) if e.absolute_path else ""
        msg = e.message if len(e.message) <= 200 else e.message[:197] + "..."
        out.append(f"{where}: {msg}" if where else msg)
    return out


def is_valid(schema: dict, value: Any) -> bool:
    return validator_for(schema).is_valid(value)


def call_repr(op: str, args: dict) -> str:
    inner = ", ".join(f"{k}={fmt(v, 60)}" for k, v in args.items())
    return f"{op}({inner})"
