"""Command line interface: ``mtspec validate | run | mutate | schema | prompt``."""
from __future__ import annotations

import argparse
import json
import sys
import time
from importlib import resources
from pathlib import Path

from . import __version__
from .adapters import TargetConfig, TargetError, build_factory
from .lint import Diagnostic, has_errors, lint_document, spec_schema
from .loader import LoadError, load
from .model import Spec
from .report import build_report, print_case, print_summary, report_ok, write_json, write_junit, write_markdown
from .runner import RunOptions, Runner

EXIT_OK, EXIT_FAILED, EXIT_INVALID = 0, 1, 2


def _load_and_lint(path: str) -> tuple[object | None, list[Diagnostic]]:
    try:
        doc = load(path)
    except LoadError as e:
        return None, [Diagnostic("error", "yaml", "/", e.message, None, e.line)]
    return doc, lint_document(doc)


def _print_diags(path: str, diags: list[Diagnostic], fmt: str, quiet_warnings: bool = False) -> None:
    shown = [d for d in diags if not (quiet_warnings and d.severity == "warning")]
    if fmt == "json":
        return
    for d in shown:
        print(d.format(path), file=sys.stderr if d.severity == "error" else sys.stdout)


# --------------------------------------------------------------------- validate

def cmd_validate(args: argparse.Namespace) -> int:
    all_ok = True
    payload = []
    for path in args.specs:
        _, diags = _load_and_lint(path)
        ok = not has_errors(diags, args.strict)
        all_ok &= ok
        if args.format == "json":
            payload.append({"file": path, "valid": ok,
                            "errors": sum(d.severity == "error" for d in diags),
                            "warnings": sum(d.severity == "warning" for d in diags),
                            "diagnostics": [d.to_dict() for d in diags]})
        else:
            _print_diags(path, diags, "text")
            n_err = sum(d.severity == "error" for d in diags)
            n_warn = sum(d.severity == "warning" for d in diags)
            print(f"{path}: {'OK' if ok else 'INVALID'} ({n_err} errors, {n_warn} warnings)")
    if args.format == "json":
        print(json.dumps(payload if len(payload) != 1 else payload[0], ensure_ascii=False, indent=2))
    return EXIT_OK if all_ok else EXIT_INVALID


# --------------------------------------------------------------------- run

def _target_config(args: argparse.Namespace, spec: Spec) -> tuple[TargetConfig, Path]:
    """Command-line target options override the spec's ``target`` section."""
    if args.module or args.factory or args.command:
        cfg = TargetConfig(
            adapter="process" if args.command else "python",
            module=args.module, factory=args.factory, command=args.command,
            timeout=args.timeout or 10.0,
        )
        return cfg, Path.cwd()
    if spec.target is None:
        raise TargetError("no target: add a 'target' section to the spec or pass --module/--factory/--command")
    cfg = TargetConfig.from_dict(spec.target)
    if args.timeout:
        cfg.timeout = args.timeout
    return cfg, spec.dir


def prepare(path: str, args: argparse.Namespace, *, quiet: bool = False) -> tuple[Spec | None, int]:
    doc, diags = _load_and_lint(path)
    if not quiet:
        _print_diags(path, diags, "text", quiet_warnings=getattr(args, "quiet", False))
    if doc is None or has_errors(diags, getattr(args, "strict", False)):
        print(f"{path}: specification is invalid; fix the errors above (see `mtspec validate`)", file=sys.stderr)
        return None, EXIT_INVALID
    for p in (str(Path.cwd()), str(Path(path).resolve().parent)):
        if p not in sys.path:
            sys.path.insert(0, p)
    return Spec(doc.data, path), EXIT_OK


def cmd_run(args: argparse.Namespace) -> int:
    spec, code = prepare(args.spec, args)
    if spec is None:
        return code
    try:
        cfg, base = _target_config(args, spec)
        factory = build_factory(cfg, base, {n: op.binding for n, op in spec.operations.items()})
    except TargetError as e:
        print(f"error: {e}", file=sys.stderr)
        return EXIT_INVALID
    options = RunOptions(seed=args.seed, runs_scale=args.runs_scale, only=args.only or None,
                         shrink=not args.no_shrink)
    runner = Runner(spec, factory, options)
    if not args.quiet:
        print(f"MTSpec {spec.id} - {spec.title}")
        print(f"  target: {factory.description}   seed: {runner.seed}\n")
        options.on_case = lambda r: print_case(r, sys.stdout, args.verbose, runner.seed)
    t0 = time.perf_counter()
    results = runner.run()
    report = build_report(spec, runner, results, factory.description, time.perf_counter() - t0)
    if not args.quiet:
        print_summary(report, sys.stdout, args.verbose)
    if args.json:
        write_json(report, args.json)
    if args.junit:
        write_junit(report, args.junit)
    if args.markdown:
        write_markdown(report, args.markdown)
    if not results:
        print("warning: no test case selected", file=sys.stderr)
    return EXIT_OK if report_ok(report) else EXIT_FAILED


# --------------------------------------------------------------------- mutate

def cmd_mutate(args: argparse.Namespace) -> int:
    from .mutate import run_mutation

    spec, code = prepare(args.spec, args, quiet=True)
    if spec is None:
        return code
    return run_mutation(spec, args)


# --------------------------------------------------------------------- schema / prompt

def cmd_schema(args: argparse.Namespace) -> int:
    print(json.dumps(spec_schema(), ensure_ascii=False, indent=2))
    return EXIT_OK


def cmd_prompt(args: argparse.Namespace) -> int:
    pkg = resources.files("mtspec")
    template = pkg.joinpath("data/prompt_template.md").read_text(encoding="utf-8")
    example = Path(args.example).read_text(encoding="utf-8") if args.example else \
        pkg.joinpath("data/prompt_example.yaml").read_text(encoding="utf-8")
    if args.requirements == "-":
        requirements = sys.stdin.read()
    elif args.requirements:
        requirements = Path(args.requirements).read_text(encoding="utf-8")
    else:
        requirements = "（ここに自然言語の要求・仕様メモを貼り付ける）"
    schema = json.dumps(spec_schema(), ensure_ascii=False, indent=1) if args.with_schema else \
        "（`mtspec schema` の出力を構造化出力のスキーマとして指定する）"
    text = (template.replace("{{REQUIREMENTS}}", requirements.strip())
            .replace("{{EXAMPLE}}", example.strip())
            .replace("{{SCHEMA}}", schema))
    print(text)
    return EXIT_OK


# --------------------------------------------------------------------- main

def _add_target_args(p: argparse.ArgumentParser) -> None:
    g = p.add_argument_group("target (overrides the spec's 'target' section)")
    x = g.add_mutually_exclusive_group()
    x.add_argument("--module", help="python module implementing the operations as functions")
    x.add_argument("--factory", help="python 'package.module:Class' creating a fresh object per test")
    x.add_argument("--command", help="command speaking the JSON-lines protocol (any language)")
    g.add_argument("--timeout", type=float, help="seconds to wait for each process response")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mtspec",
        description="MTSpec: machine-testable specifications - validate specs and test implementations against them.",
    )
    parser.add_argument("--version", action="version", version=f"mtspec {__version__}")
    sub = parser.add_subparsers(dest="command_name", required=True)

    p = sub.add_parser("validate", help="check specs statically (schema, references, expressions, consistency)")
    p.add_argument("specs", nargs="+")
    p.add_argument("--format", choices=["text", "json"], default="text",
                   help="json output is designed to be fed back to an LLM for automatic repair")
    p.add_argument("--strict", action="store_true", help="treat warnings as errors")
    p.set_defaults(func=cmd_validate)

    p = sub.add_parser("run", help="run the spec tests against an implementation")
    p.add_argument("spec")
    _add_target_args(p)
    p.add_argument("--seed", type=int, help="global random seed (printed on every run)")
    p.add_argument("--runs-scale", type=float, default=1.0, help="multiply property/sequence runs (e.g. 0.1 or 10)")
    p.add_argument("--only", nargs="+", metavar="ID", help="run only these test IDs or requirement IDs")
    p.add_argument("--no-shrink", action="store_true", help="do not minimise counterexamples")
    p.add_argument("--strict", action="store_true", help="treat lint warnings as errors")
    p.add_argument("--json", metavar="FILE", help="write a JSON report")
    p.add_argument("--junit", metavar="FILE", help="write a JUnit XML report (CI)")
    p.add_argument("--markdown", metavar="FILE", help="write a Markdown report with the traceability matrix")
    p.add_argument("-v", "--verbose", action="store_true")
    p.add_argument("-q", "--quiet", action="store_true")
    p.set_defaults(func=cmd_run)

    p = sub.add_parser("mutate", help="measure how many injected bugs (mutants) the spec detects (python targets)")
    p.add_argument("spec")
    _add_target_args(p)
    p.add_argument("--seed", type=int, default=1)
    p.add_argument("--runs-scale", type=float, default=0.5)
    p.add_argument("--only", nargs="+", metavar="ID", help="use only these test IDs / requirement IDs")
    p.add_argument("--max-mutants", type=int, default=200)
    p.add_argument("--timeout-per-mutant", type=float, default=30.0)
    p.add_argument("--json", metavar="FILE")
    p.add_argument("--min-score", type=float, default=0.0, help="fail (exit 1) if the mutation score is lower")
    p.add_argument("-v", "--verbose", action="store_true")
    p.set_defaults(func=cmd_mutate)

    p = sub.add_parser("schema", help="print the JSON Schema of the MTSpec format")
    p.set_defaults(func=cmd_schema)

    p = sub.add_parser("prompt", help="print an LLM prompt for writing an MTSpec from natural-language requirements")
    p.add_argument("--requirements", "-r", metavar="FILE", help="requirements text file ('-' for stdin)")
    p.add_argument("--example", metavar="SPEC", help="few-shot example spec (default: built-in)")
    p.add_argument("--with-schema", action="store_true", help="embed the JSON Schema in the prompt")
    p.set_defaults(func=cmd_prompt)
    return parser


def main(argv: list[str] | None = None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
            sys.stderr.reconfigure(encoding="utf-8")
        except (ValueError, OSError):
            pass
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
