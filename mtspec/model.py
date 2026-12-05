"""In-memory model of a (schema-valid) MTSpec document."""
from __future__ import annotations

import difflib
import re
from pathlib import Path
from typing import Any, Iterator

from . import expr as X

RESERVED_NAMES = frozenset({"result", "state", "old", "args", "true", "false", "null"})
REF_PREFIX = "#/types/"
_LITERAL_KEYS = frozenset({"const", "enum", "examples", "default"})


class RefError(Exception):
    pass


def resolve_refs(schema: Any, types: dict[str, Any], _stack: tuple[str, ...] = ()) -> Any:
    """Inline ``{"$ref": "#/types/Name"}`` references (non-recursive types only)."""
    if isinstance(schema, dict):
        if "$ref" in schema:
            ref = schema["$ref"]
            if not isinstance(ref, str) or not ref.startswith(REF_PREFIX):
                raise RefError(f"unsupported $ref {ref!r}; use '{REF_PREFIX}<Name>'")
            name = ref[len(REF_PREFIX):]
            if name not in types:
                match = difflib.get_close_matches(name, list(types), n=1)
                raise RefError(
                    f"unknown type '{name}' in $ref" + (f" (did you mean '{match[0]}'?)" if match else "")
                )
            if name in _stack:
                raise RefError("recursive type reference: " + " -> ".join(_stack + (name,)))
            base = resolve_refs(types[name], types, _stack + (name,))
            rest = {k: resolve_refs(v, types, _stack) for k, v in schema.items() if k != "$ref"}
            return {**base, **rest} if rest else base
        return {
            k: (v if k in _LITERAL_KEYS else resolve_refs(v, types, _stack)) for k, v in schema.items()
        }
    if isinstance(schema, list):
        return [resolve_refs(x, types, _stack) for x in schema]
    return schema


class Operation:
    def __init__(self, name: str, raw: dict, spec: "Spec"):
        self.name = name
        self.raw = raw
        self.summary = raw.get("summary", "")
        self.input: dict[str, dict] = {
            p: spec.resolve(s) for p, s in (raw.get("input") or {}).items()
        }
        self.output: dict | None = spec.resolve(raw["output"]) if "output" in raw else None
        self.pre: list[dict] = list(raw.get("pre") or [])
        self.post: list[dict] = list(raw.get("post") or [])
        self.raises: list[str] | None = raw.get("raises")
        self.binding: str = raw.get("binding", name)


class Spec:
    """A loaded specification.  Construct only from schema-valid, lint-clean data."""

    def __init__(self, data: dict, path: str | Path | None = None):
        self.data = data
        self.path = Path(path) if path else None
        self.dir = self.path.parent if self.path else Path.cwd()
        self.id: str = data["id"]
        self.title: str = data["title"]
        self.types: dict[str, Any] = data.get("types") or {}
        self.constants: dict[str, Any] = data.get("constants") or {}
        self.requirements: list[dict] = data["requirements"]
        self.target: dict | None = data.get("target")
        self.operations: dict[str, Operation] = {
            name: Operation(name, raw, self) for name, raw in data["operations"].items()
        }
        state = data.get("state")
        self.stateful: bool = state is not None
        self.observe: str | None = state["observe"] if state else None
        self.invariants: list[dict] = list((state or {}).get("invariants") or [])
        self.atomic_errors: bool = bool((state or {}).get("atomic_errors", False))
        self.examples: list[dict] = list(data.get("examples") or [])
        self.properties: list[dict] = list(data.get("properties") or [])
        self.sequences: list[dict] = list(data.get("sequences") or [])
        self._hints: tuple[list, list] | None = None

    def resolve(self, schema: Any) -> Any:
        return resolve_refs(schema, self.types) if schema is not None else None

    @property
    def action_operations(self) -> list[str]:
        """Operations other than the observe operation."""
        return [n for n in self.operations if n != self.observe]

    def contracts(self) -> Iterator[tuple[str, str | None, dict]]:
        """Yield ``(kind, operation, item)`` for every pre/post condition and invariant."""
        for op in self.operations.values():
            for p in op.pre:
                yield "pre", op.name, p
            for p in op.post:
                yield "post", op.name, p
        for inv in self.invariants:
            yield "invariant", None, inv

    def expressions(self) -> Iterator[str]:
        for _, _, c in self.contracts():
            yield c["expr"]
        for ex in self.examples:
            yield from (ex.get("then") or {}).get("satisfies", [])
            for st in ex.get("given") or []:
                yield from (st.get("then") or {}).get("satisfies", [])
        for pr in self.properties:
            yield from pr.get("assume", [])
            yield from pr.get("expect", [])

    def hints(self) -> tuple[list[int | float], list[str]]:
        """Interesting values mined from the spec (boundary-value seeds for generators)."""
        if self._hints is not None:
            return self._hints
        numbers: set[int | float] = set()
        strings: set[str] = set()

        def walk_value(v: Any) -> None:
            if isinstance(v, bool) or v is None:
                return
            if isinstance(v, (int, float)):
                numbers.add(v)
            elif isinstance(v, str):
                strings.add(v)
            elif isinstance(v, dict):
                for x in v.values():
                    walk_value(x)
                for k in v:
                    if isinstance(k, str):
                        strings.add(k)
            elif isinstance(v, list):
                for x in v:
                    walk_value(x)

        walk_value(self.constants)
        for src in self.expressions():
            try:
                tree = X.parse(src)
            except X.ExprError:
                continue
            nums, strs = X.literal_constants(tree)
            numbers.update(nums)
            strings.update(strs)
        for req in self.requirements:
            for m in re.finditer(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+)(?![\d,])", req.get("text", "")):
                try:
                    numbers.add(int(m.group(1).replace(",", "")))
                except ValueError:
                    pass
        self._hints = (sorted(numbers), sorted(strings))
        return self._hints

    def base_env(self, args: dict[str, Any], state: Any = None, **extra: Any) -> dict[str, Any]:
        env: dict[str, Any] = dict(self.constants)
        env.update(args)
        env["args"] = args
        if self.stateful:
            env["state"] = state
        env.update(extra)
        return env
