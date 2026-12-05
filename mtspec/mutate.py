"""Mutation analysis: how many injected bugs does the specification detect?

A specification is only as good as the bugs it can catch.  This module creates
*mutants* of a Python implementation (``<`` -> ``<=``, ``+`` -> ``-``,
``5000`` -> ``5001``, ``and`` -> ``or`` ...), runs the spec against each one and
reports the *mutation score* = killed / (killed + survived).  Surviving mutants
point at behaviour the spec does not pin down (or at equivalent mutants).
"""
from __future__ import annotations

import argparse
import ast
import copy
import importlib
import json
import signal
import sys
import time
import types
from contextlib import contextmanager
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterator

from .adapters import TargetConfig, TargetError, build_factory
from .model import Spec
from .runner import RunOptions, Runner

_CMP_SWAPS = {ast.Lt: ast.LtE, ast.LtE: ast.Lt, ast.Gt: ast.GtE, ast.GtE: ast.Gt, ast.Eq: ast.NotEq,
              ast.NotEq: ast.Eq, ast.In: ast.NotIn, ast.NotIn: ast.In}
_BIN_SWAPS = {ast.Add: ast.Sub, ast.Sub: ast.Add, ast.Mult: ast.FloorDiv, ast.FloorDiv: ast.Mult,
              ast.Div: ast.Mult, ast.Mod: ast.FloorDiv}
_BOOL_SWAPS = {ast.And: ast.Or, ast.Or: ast.And}


class MutantTimeout(BaseException):
    """Raised by the watchdog; BaseException so implementation code cannot swallow it."""


@dataclass
class Mutant:
    index: int
    line: int
    description: str
    status: str = "pending"  # killed | survived | timeout | invalid
    killed_by: str = ""


def _sites(tree: ast.AST) -> list[tuple[int, str, int]]:
    """(node_index_in_walk_order, operator, variant) triples describing possible mutations."""
    sites = []
    for i, node in enumerate(ast.walk(tree)):
        if isinstance(node, ast.Compare):
            for j, op in enumerate(node.ops):
                if type(op) in _CMP_SWAPS:
                    sites.append((i, "cmp", j))
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and type(node.op) in _BIN_SWAPS:
            sites.append((i, "bin", 0))
        elif isinstance(node, ast.BoolOp) and type(node.op) in _BOOL_SWAPS:
            sites.append((i, "bool", 0))
        elif isinstance(node, ast.Constant) and type(node.value) is int:
            sites.append((i, "const", 0))
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Not):
            sites.append((i, "not", 0))
        elif isinstance(node, ast.IfExp):
            sites.append((i, "ifexp", 0))
    return sites


class _Replace(ast.NodeTransformer):
    def __init__(self, target: ast.AST, replacement: ast.AST):
        self.target = target
        self.replacement = replacement

    def visit(self, node: ast.AST) -> ast.AST:
        if node is self.target:
            return self.replacement
        return self.generic_visit(node)


def _apply(tree: ast.Module, site: tuple[int, str, int]) -> tuple[ast.Module, int, str]:
    new = copy.deepcopy(tree)
    index, kind, variant = site
    node = list(ast.walk(new))[index]
    before = ast.unparse(node)
    line = getattr(node, "lineno", 0)
    if kind == "cmp":
        assert isinstance(node, ast.Compare)
        node.ops[variant] = _CMP_SWAPS[type(node.ops[variant])]()
        after = ast.unparse(node)
    elif kind == "bin":
        node.op = _BIN_SWAPS[type(node.op)]()  # type: ignore[union-attr]
        after = ast.unparse(node)
    elif kind == "bool":
        node.op = _BOOL_SWAPS[type(node.op)]()  # type: ignore[union-attr]
        after = ast.unparse(node)
    elif kind == "const":
        assert isinstance(node, ast.Constant)
        node.value = node.value + 1
        after = ast.unparse(node)
    elif kind == "not":
        assert isinstance(node, ast.UnaryOp)
        new = _Replace(node, node.operand).visit(new)
        after = ast.unparse(node.operand)
    else:  # ifexp: swap branches
        assert isinstance(node, ast.IfExp)
        node.body, node.orelse = node.orelse, node.body
        after = ast.unparse(node)
    ast.fix_missing_locations(new)
    return new, line, f"`{before}` -> `{after}`"


@contextmanager
def _watchdog(seconds: float) -> Iterator[None]:
    if not hasattr(signal, "setitimer") or seconds <= 0:
        yield
        return

    def handler(signum: int, frame: object) -> None:
        raise MutantTimeout()

    old = signal.signal(signal.SIGALRM, handler)
    signal.setitimer(signal.ITIMER_REAL, seconds)
    try:
        yield
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def _run_spec(spec: Spec, cfg: TargetConfig, base: Path, args: argparse.Namespace) -> tuple[bool, str]:
    factory = build_factory(cfg, base, {n: op.binding for n, op in spec.operations.items()})
    runner = Runner(spec, factory, RunOptions(seed=args.seed, runs_scale=args.runs_scale, shrink=False,
                                              only=getattr(args, "only", None)))
    results = runner.run()
    bad = [r for r in results if r.status != "passed"]
    return (not bad), (bad[0].id if bad else "")


def run_mutation(spec: Spec, args: argparse.Namespace) -> int:
    from .cli import _target_config

    try:
        cfg, base = _target_config(args, spec)
        if cfg.adapter != "python":
            raise TargetError("mutation analysis supports python targets only")
        build_factory(cfg, base, {})  # sets up sys.path
    except TargetError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    module_name = cfg.module or (cfg.factory or "").split(":")[0]
    try:
        original = importlib.import_module(module_name)
    except ImportError as e:
        print(f"error: cannot import {module_name}: {e}", file=sys.stderr)
        return 2
    source_file = getattr(original, "__file__", None)
    if not source_file or not source_file.endswith(".py"):
        print(f"error: no python source for {module_name}", file=sys.stderr)
        return 2
    source = Path(source_file).read_text(encoding="utf-8")
    tree = ast.parse(source, filename=source_file)

    print(f"Mutation analysis of {module_name} against spec {spec.id}")
    ok, failing = _run_spec(spec, cfg, base, args)
    if not ok:
        print(f"error: the spec does not pass on the original implementation ({failing}); "
              "fix that first", file=sys.stderr)
        return 2

    # skip code that only formats messages (f-strings): mutating it yields equivalent mutants
    skipped = {id(sub) for n in ast.walk(tree) if isinstance(n, ast.JoinedStr) for sub in ast.walk(n)}
    walk = list(ast.walk(tree))
    sites = [s for s in _sites(tree) if id(walk[s[0]]) not in skipped][: args.max_mutants]

    mutants: list[Mutant] = []
    t0 = time.perf_counter()
    parent_name, _, child = module_name.rpartition(".")
    parent = sys.modules.get(parent_name) if parent_name else None
    try:
        for n, site in enumerate(sites, 1):
            mutated, line, desc = _apply(tree, site)
            m = Mutant(n, line, desc)
            module = types.ModuleType(module_name)
            module.__file__ = source_file
            module.__package__ = original.__package__
            try:
                code = compile(mutated, source_file, "exec")
                sys.modules[module_name] = module
                if parent is not None:
                    setattr(parent, child, module)
                with _watchdog(args.timeout_per_mutant):
                    exec(code, module.__dict__)  # noqa: S102 - executing a mutant of the user's own code
                    passed, killer = _run_spec(spec, cfg, base, args)
                m.status, m.killed_by = ("survived", "") if passed else ("killed", killer)
            except MutantTimeout:
                m.status, m.killed_by = "timeout", "watchdog"
            except Exception as e:  # noqa: BLE001 - e.g. the mutant fails at import time
                m.status, m.killed_by = "killed", f"crash: {type(e).__name__}"
            mutants.append(m)
            if args.verbose or m.status == "survived":
                print(f"  {m.status.upper():8} #{m.index:<3} line {m.line:<4} {m.description}"
                      + (f"  (by {m.killed_by})" if m.killed_by and args.verbose else ""))
    finally:
        sys.modules[module_name] = original
        if parent is not None:
            setattr(parent, child, original)

    killed = sum(m.status in ("killed", "timeout") for m in mutants)
    survived = sum(m.status == "survived" for m in mutants)
    score = killed / (killed + survived) if killed + survived else 1.0
    print(f"\nmutants: {len(mutants)}  killed: {killed}  survived: {survived}  "
          f"score: {score:.1%}  ({time.perf_counter() - t0:.1f}s)")
    if survived:
        print("Survived mutants show behaviour the spec does not constrain "
              "(add examples/contracts) - or equivalent mutants.")
    if args.json:
        Path(args.json).write_text(json.dumps({
            "module": module_name, "spec": spec.id, "score": score, "killed": killed, "survived": survived,
            "mutants": [asdict(m) for m in mutants],
        }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if score >= args.min_score else 1
