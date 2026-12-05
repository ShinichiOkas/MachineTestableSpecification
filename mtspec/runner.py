"""Execution of an MTSpec specification against an implementation.

Every call made by any test goes through :meth:`Session.step`, which enforces
the *contracts* of the operation, so contracts act as an oracle everywhere:

1. preconditions are evaluated on the arguments and the state before the call;
   - violated pre with ``otherwise.raises``  -> the call must raise that error
   - violated pre without ``otherwise``      -> out of contract (generated calls are discarded)
2. on a normal return: the output schema and all postconditions must hold;
3. for stateful specs: invariants must hold after every call, and with
   ``atomic_errors`` a failed call must leave the state unchanged.

Examples add their own expectations on top; properties and sequences add
generated inputs, shrinking and replayable counterexamples.
"""
from __future__ import annotations

import random
import time
import traceback
import zlib
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Any, Callable

from . import expr as X
from .adapters import Outcome, Target, TargetError, TargetFactory
from .generators import GenerationError, Generator, shrink_args
from .model import Spec
from .util import call_repr, json_equal, partial_match, validate_value

DEFAULT_PROPERTY_RUNS = 100
DEFAULT_SEQUENCE_RUNS = 50
DEFAULT_SEQUENCE_LENGTH = 20
MAX_DISCARD_FACTOR = 20


class Discard(Exception):
    """Generated input is outside the contract; try another one."""


class Failure(Exception):
    """The implementation does not conform to the specification."""

    def __init__(self, kind: str, message: str, contract: str | None = None, details: dict | None = None):
        super().__init__(message)
        self.kind = kind
        self.message = message
        self.contract = contract
        self.details = details or {}

    @property
    def signature(self) -> tuple[str, str | None]:
        return (self.kind, self.contract)


class SpecProblem(Exception):
    """The specification itself is inconsistent or cannot be evaluated."""

    def __init__(self, kind: str, message: str, contract: str | None = None):
        super().__init__(message)
        self.kind = kind
        self.message = message
        self.contract = contract


@dataclass
class CaseResult:
    id: str
    kind: str
    title: str
    covers: list[str]
    status: str  # passed | failed | error | skipped
    message: str = ""
    details: dict = field(default_factory=dict)
    duration: float = 0.0

    def to_dict(self) -> dict:
        return {
            "id": self.id, "kind": self.kind, "title": self.title, "covers": self.covers,
            "status": self.status, "message": self.message, "details": self.details,
            "duration": round(self.duration, 4),
        }


@dataclass
class RunOptions:
    seed: int | None = None
    runs_scale: float = 1.0
    only: list[str] | None = None
    shrink: bool = True
    on_case: Callable[[CaseResult], None] | None = None


class ContractStats:
    def __init__(self) -> None:
        self.data: dict[str, dict[str, int]] = defaultdict(
            lambda: {"evaluated": 0, "violated": 0, "implies_total": 0, "implies_true": 0}
        )
        self.enabled = True

    def record(self, cid: str, ok: bool) -> None:
        if self.enabled:
            s = self.data[cid]
            s["evaluated"] += 1
            if not ok:
                s["violated"] += 1

    def implies_hook(self, cid: str) -> Callable[[bool], None] | None:
        if not self.enabled:
            return None
        s = self.data[cid]

        def hook(cond: bool) -> None:
            s["implies_total"] += 1
            if cond:
                s["implies_true"] += 1

        return hook


@dataclass
class CallRecord:
    op: str
    args: dict
    outcome: Outcome
    before: Any
    after: Any
    violated: list[str]

    def to_json(self) -> dict:
        d: dict[str, Any] = {"call": self.op, "with": self.args, **self.outcome.to_json()}
        if self.after is not None:
            d["state_after"] = self.after
        return d


class Session:
    """One fresh instance of the target (per test for stateful specs)."""

    def __init__(self, runner: "Runner", target: Target, owned: bool):
        self.runner = runner
        self.spec = runner.spec
        self.target = target
        self.owned = owned
        self.trace: list[CallRecord] = []

    def __enter__(self) -> "Session":
        return self

    def __exit__(self, *exc: Any) -> None:
        if self.owned:
            self.target.close()

    # ------------------------------------------------------------ helpers
    def check(self, cid: str, src: str, env: dict) -> bool:
        stats = self.runner.stats
        try:
            ok = X.evaluate_bool(src, env, on_implies=stats.implies_hook(cid))
        except (X.EvalError, X.ExprError) as e:
            raise SpecProblem("eval-error", f"{cid}: cannot evaluate `{src}`: {e}", cid) from None
        stats.record(cid, ok)
        return ok

    def observe(self) -> Any:
        spec = self.spec
        assert spec.observe is not None
        out = self.target.call(spec.observe, {})
        if not out.ok:
            raise Failure("observe-failed", f"observe operation '{spec.observe}' {out.describe()}", "STATE")
        if out.conversion_error:
            raise Failure("schema-violation", f"state snapshot is not JSON: {out.conversion_error}", "STATE")
        errors = validate_value(spec.operations[spec.observe].output, out.value)
        if errors:
            raise Failure("state-schema-violation",
                          f"state snapshot violates the state schema: {'; '.join(errors)}", "STATE",
                          {"state": out.value})
        return out.value

    def _violation(self, kind: str, cid: str, src: str, env: dict, headline: str, rec_details: dict) -> Failure:
        shown = " ".join(src.split())
        lines = [f"{cid} violated {headline}", f"  expr: {shown}"] + [f"  {ln}" for ln in X.explain(src, env)]
        return Failure(kind, "\n".join(lines), cid, rec_details)

    # ------------------------------------------------------------ the step
    def step(self, op_name: str, args: dict, *, generated: bool, expect: dict | None = None,
             label: str = "") -> CallRecord:
        spec = self.spec
        op = spec.operations[op_name]
        before = self.observe() if spec.stateful else None
        env = spec.base_env(args, before)
        violated = [p for p in op.pre if not self.check(p["id"], p["expr"], env)]
        undefined = [p["id"] for p in violated if "otherwise" not in p]
        required_errors = [p["otherwise"]["raises"] for p in violated if "otherwise" in p]
        ids = ", ".join(p["id"] for p in violated)
        where = label or call_repr(op_name, args)

        if generated and undefined:
            raise Discard()
        if not generated:
            if expect is not None and "raises" in expect:
                if required_errors and not undefined and expect["raises"] not in required_errors:
                    raise SpecProblem("inconsistent-example",
                                      f"{where}: expects {expect['raises']} but {ids} require "
                                      f"{' or '.join(required_errors)}")
            elif violated:
                raise SpecProblem("inconsistent-example",
                                  f"{where}: expects a normal return but violates precondition(s) {ids}")

        outcome = self.target.call(op_name, args)
        after = self.observe() if spec.stateful else None
        rec = CallRecord(op_name, args, outcome, before, after, [p["id"] for p in violated])
        self.trace.append(rec)
        details = {"call": op_name, "with": args, **outcome.to_json()}
        if spec.stateful:
            details["state_before"] = before
            details["state_after"] = after
        call_text = call_repr(op_name, args)

        if required_errors and not undefined:
            # defensive behaviour demanded by the contract
            if outcome.ok:
                raise Failure("missing-error",
                              f"{call_text} {outcome.describe()}, but precondition {violated[0]['id']} "
                              f"`{violated[0]['expr']}` is violated so it must raise {' or '.join(required_errors)}",
                              violated[0]["id"], details)
            if not any(outcome.raised(e) for e in required_errors):
                raise Failure("wrong-error",
                              f"{call_text} {outcome.describe()}, but {ids} require {' or '.join(required_errors)}",
                              violated[0]["id"], details)
        elif not violated:
            if not outcome.ok:
                if not (expect is not None and "raises" in expect):
                    raise Failure("unexpected-error",
                                  f"{call_text} {outcome.describe()} although all preconditions hold",
                                  None, details)
            else:
                if outcome.conversion_error:
                    raise Failure("schema-violation", f"{call_text} returned a non-JSON value: "
                                  f"{outcome.conversion_error}", "OUTPUT", details)
                errors = validate_value(op.output, outcome.value)
                if errors:
                    raise Failure("schema-violation",
                                  f"{call_text} returned {X.fmt(outcome.value)} which violates the output "
                                  f"schema: {'; '.join(errors)}", "OUTPUT", details)
                post_env = spec.base_env(args, after, result=outcome.value)
                if spec.stateful:
                    post_env["old"] = before
                for p in op.post:
                    if not self.check(p["id"], p["expr"], post_env):
                        raise self._violation("postcondition", p["id"], p["expr"], post_env,
                                              f"after {call_text}", details)

        if spec.stateful:
            if not outcome.ok and spec.atomic_errors and not json_equal(before, after):
                raise Failure("state-changed-on-error",
                              f"{call_text} {outcome.describe()} but changed the state "
                              f"(atomic_errors: true)\n  before: {X.fmt(before)}\n  after:  {X.fmt(after)}",
                              "ATOMIC", details)
            inv_env = dict(spec.constants)
            inv_env["state"] = after
            for inv in spec.invariants:
                if not self.check(inv["id"], inv["expr"], inv_env):
                    raise self._violation("invariant", inv["id"], inv["expr"], inv_env,
                                          f"after {call_text}", details)

        if expect is not None:
            self.check_expectation(expect, rec, details, label or call_text)
        return rec

    def check_expectation(self, then: dict, rec: CallRecord, details: dict, where: str) -> None:
        out = rec.outcome
        if "raises" in then:
            name = then["raises"]
            if out.ok:
                raise Failure("missing-error", f"{where}: expected {name}, but {out.describe()}", None, details)
            if not out.raised(name):
                raise Failure("wrong-error", f"{where}: expected {name}, but {out.describe()}", None, details)
            sub = then.get("message_contains")
            if sub is not None and sub not in out.error_message:
                raise Failure("wrong-error", f"{where}: error message {X.fmt(out.error_message)} does not "
                              f"contain {X.fmt(sub)}", None, details)
        elif not out.ok:
            raise Failure("unexpected-error", f"{where}: {out.describe()}", None, details)
        if "result" in then and not json_equal(then["result"], out.value):
            raise Failure("result-mismatch",
                          f"{where}: result mismatch\n  expected: {X.fmt(then['result'], 400)}\n"
                          f"  actual:   {X.fmt(out.value, 400)}", None, details)
        if "state" in then:
            problems = partial_match(then["state"], rec.after)
            if problems:
                raise Failure("state-mismatch", f"{where}: state mismatch\n  " + "\n  ".join(problems[:10]),
                              None, details)
        if then.get("satisfies"):
            env = self.spec.base_env(rec.args, rec.after)
            if out.ok:
                env["result"] = out.value
            if self.spec.stateful:
                env["old"] = rec.before
            for i, src in enumerate(then["satisfies"]):
                if not self.check(f"{where}.satisfies[{i}]", src, env):
                    raise self._violation("expectation", f"satisfies[{i}]", src, env, f"in {where}", details)


class Runner:
    def __init__(self, spec: Spec, factory: TargetFactory, options: RunOptions | None = None):
        self.spec = spec
        self.factory = factory
        self.opt = options or RunOptions()
        self.seed = self.opt.seed if self.opt.seed is not None else random.SystemRandom().randrange(1, 2**31)
        self.stats = ContractStats()
        self.warnings: list[str] = []
        self._shared: Target | None = None
        numbers, strings = spec.hints()
        self.hint_numbers = numbers
        self.hint_strings = strings

    # ------------------------------------------------------------- plumbing
    def session(self) -> Session:
        if self.spec.stateful:
            return Session(self, self.factory.create(), owned=True)
        if self._shared is None:
            self._shared = self.factory.create()
        return Session(self, self._shared, owned=False)

    def case_seed(self, item: dict) -> int:
        if "seed" in item:
            return int(item["seed"])
        return zlib.crc32(f"{self.seed}:{item['id']}".encode())

    def scaled(self, n: int) -> int:
        return max(1, int(round(n * self.opt.runs_scale)))

    def generator(self, seed: int) -> Generator:
        return Generator(random.Random(seed), self.hint_numbers, self.hint_strings)

    def selected(self, item: dict) -> bool:
        only = self.opt.only
        return not only or item["id"] in only or any(c in only for c in item.get("covers", []))

    def run(self) -> list[CaseResult]:
        results: list[CaseResult] = []
        plan = [("example", e, self.run_example) for e in self.spec.examples] + \
               [("property", p, self.run_property) for p in self.spec.properties] + \
               [("sequence", s, self.run_sequence) for s in self.spec.sequences]
        try:
            for kind, item, fn in plan:
                if not self.selected(item):
                    continue
                res = self.run_case(kind, item, fn)
                results.append(res)
                if self.opt.on_case:
                    self.opt.on_case(res)
        finally:
            if self._shared is not None:
                self._shared.close()
                self._shared = None
        return results

    def run_case(self, kind: str, item: dict, fn: Callable[[dict], tuple[str, str, dict]]) -> CaseResult:
        t0 = time.perf_counter()
        res = CaseResult(item["id"], kind, item.get("title", ""), list(item.get("covers", [])), "passed")
        try:
            res.status, res.message, res.details = fn(item)
        except Failure as f:
            res.status, res.message = "failed", f.message
            res.details = {"failure": f.kind, "contract": f.contract, **f.details}
        except SpecProblem as p:
            res.status, res.message = "error", f"specification problem: {p.message}"
            res.details = {"problem": p.kind, "contract": p.contract}
        except TargetError as e:
            res.status, res.message = "error", f"target error: {e}"
        except GenerationError as e:
            res.status, res.message = "error", f"generation error: {e}"
        except Exception as e:  # noqa: BLE001
            res.status, res.message = "error", f"internal error: {type(e).__name__}: {e}"
            res.details = {"traceback": traceback.format_exc()}
        res.duration = time.perf_counter() - t0
        return res

    def run_given(self, sess: Session, steps: list[dict] | None) -> None:
        for i, st in enumerate(steps or []):
            sess.step(st["call"], st.get("with") or {}, generated=False, expect=st.get("then"),
                      label=f"given[{i}] {call_repr(st['call'], st.get('with') or {})}")

    # ------------------------------------------------------------- examples
    def run_example(self, ex: dict) -> tuple[str, str, dict]:
        with self.session() as sess:
            try:
                self.run_given(sess, ex.get("given"))
                when = ex["when"]
                sess.step(when["call"], when.get("with") or {}, generated=False, expect=ex["then"],
                          label=f"when {call_repr(when['call'], when.get('with') or {})}")
            except Failure as f:
                f.details["trace"] = [r.to_json() for r in sess.trace]
                raise
        return "passed", "", {}

    # ------------------------------------------------------------- properties
    def run_property(self, prop: dict) -> tuple[str, str, dict]:
        spec = self.spec
        op = spec.operations[prop["call"]]
        forall = {p: spec.resolve(s) for p, s in (prop.get("forall") or {}).items()}
        schemas = {p: forall.get(p, op.input[p]) for p in op.input}
        runs = self.scaled(prop.get("runs", DEFAULT_PROPERTY_RUNS))
        seed = self.case_seed(prop)
        gen = self.generator(seed)
        counters = Counter()

        def trial(args: dict) -> Failure | str | None:
            with self.session() as sess:
                try:
                    self.run_given(sess, prop.get("given"))
                    state = sess.observe() if spec.stateful else None
                    env = spec.base_env(args, state)
                    for j, src in enumerate(prop.get("assume") or []):
                        if not sess.check(f"{prop['id']}.assume[{j}]", src, env):
                            return "discard"
                    rec = sess.step(prop["call"], args, generated=True)
                    if not rec.outcome.ok:
                        return "error-path"
                    post_env = spec.base_env(args, rec.after, result=rec.outcome.value)
                    if spec.stateful:
                        post_env["old"] = rec.before
                    for j, src in enumerate(prop.get("expect") or []):
                        if not sess.check(f"{prop['id']}.expect[{j}]", src, post_env):
                            raise sess._violation("property", f"{prop['id']}.expect[{j}]", src, post_env,
                                                  f"for {call_repr(prop['call'], args)}",
                                                  {"call": prop["call"], "with": args, "result": rec.outcome.value})
                    return None
                except Discard:
                    return "discard"
                except Failure as f:
                    return f

        attempts = 0
        while counters["passed"] + counters["error-path"] < runs:
            attempts += 1
            if counters["discard"] > runs * MAX_DISCARD_FACTOR:
                break
            args = {p: gen.generate(s) for p, s in schemas.items()}
            outcome = trial(args)
            if isinstance(outcome, Failure):
                return self._property_failure(prop, gen, schemas, args, outcome, trial, seed, counters)
            counters[outcome or "passed"] += 1
        details = {"seed": seed, "runs": runs, "passed": counters["passed"],
                   "error_paths": counters["error-path"], "discarded": counters["discard"]}
        executed = counters["passed"] + counters["error-path"]
        if executed == 0:
            raise SpecProblem("all-discarded", f"all {counters['discard']} generated inputs were rejected by "
                              "assume/preconditions; narrow 'forall' instead")
        if executed < runs:
            self.warnings.append(f"{prop['id']}: only {executed}/{runs} cases executed (too many discards)")
        msg = f"{executed} cases"
        if counters["error-path"]:
            msg += f" ({counters['error-path']} on error paths)"
        if counters["discard"]:
            msg += f", {counters['discard']} discarded"
        return "passed", msg, details

    def _property_failure(self, prop: dict, gen: Generator, schemas: dict, args: dict, failure: Failure,
                          trial: Callable, seed: int, counters: Counter) -> tuple[str, str, dict]:
        shrunk, attempts = args, 0
        if self.opt.shrink:
            sig = failure.signature
            self.stats.enabled = False
            try:
                def still_fails(a: dict) -> bool:
                    r = trial(a)
                    return isinstance(r, Failure) and r.signature == sig

                shrunk, attempts = shrink_args(gen, schemas, args, still_fails)
            finally:
                self.stats.enabled = True
            if shrunk != args:
                final = trial(shrunk)
                if isinstance(final, Failure):
                    failure = final
        self.stats.data[failure.contract or prop["id"]]  # make sure it is listed
        details = {
            "failure": failure.kind, "contract": failure.contract, "seed": seed,
            "counterexample": shrunk, "original_counterexample": args, "shrink_attempts": attempts,
            "passed_before_failure": counters["passed"] + counters["error-path"], **failure.details,
        }
        msg = f"counterexample: {call_repr(prop['call'], shrunk)}\n{failure.message}"
        return "failed", msg, details

    # ------------------------------------------------------------- sequences
    def run_sequence(self, seq: dict) -> tuple[str, str, dict]:
        spec = self.spec
        ops = seq.get("operations") or spec.action_operations
        overrides = {p: spec.resolve(s) for p, s in (seq.get("params") or {}).items()}
        schemas = {op: {p: overrides.get(p, s) for p, s in spec.operations[op].input.items()} for op in ops}
        runs = self.scaled(seq.get("runs", DEFAULT_SEQUENCE_RUNS))
        length = seq.get("length", DEFAULT_SEQUENCE_LENGTH)
        seed = self.case_seed(seq)
        gen = self.generator(seed)
        rng = gen.rng
        attempted: Counter = Counter()
        succeeded: Counter = Counter()
        rejected: Counter = Counter()
        total_steps = 0

        for run in range(runs):
            steps: list[tuple[str, dict]] = []
            with self.session() as sess:
                try:
                    self.run_given(sess, seq.get("given"))
                    for _ in range(length):
                        for _attempt in range(20):
                            op = rng.choice(ops)
                            args = {p: gen.generate(s) for p, s in schemas[op].items()}
                            try:
                                steps.append((op, args))
                                rec = sess.step(op, args, generated=True)
                            except Discard:
                                steps.pop()
                                continue
                            attempted[op] += 1
                            total_steps += 1
                            (succeeded if rec.outcome.ok else rejected)[op] += 1
                            break
                except Failure as f:
                    return self._sequence_failure(seq, steps, f, schemas, gen, seed, run)
        for op in ops:
            if succeeded[op] == 0:
                self.warnings.append(
                    f"{seq['id']}: operation '{op}' never completed normally "
                    f"({attempted[op]} attempts) - adjust 'params' or 'given' so it is exercised")
        details = {"seed": seed, "runs": runs, "length": length, "steps": total_steps,
                   "completed": dict(succeeded), "rejected": dict(rejected)}
        return "passed", f"{runs} sequences, {total_steps} steps", details

    def _replay(self, seq: dict, steps: list[tuple[str, dict]]) -> Failure | str | None:
        with self.session() as sess:
            try:
                self.run_given(sess, seq.get("given"))
                for op, args in steps:
                    sess.step(op, args, generated=True)
            except Discard:
                return "invalid"
            except Failure as f:
                return f
        return None

    def _sequence_failure(self, seq: dict, steps: list[tuple[str, dict]], failure: Failure,
                          schemas: dict, gen: Generator, seed: int, run: int) -> tuple[str, str, dict]:
        original_len = len(steps)
        if self.opt.shrink:
            sig = failure.signature
            self.stats.enabled = False
            try:
                steps = self._shrink_steps(seq, steps, sig)
                steps = self._shrink_step_args(seq, steps, sig, schemas, gen)
            finally:
                self.stats.enabled = True
            final = self._replay(seq, steps)
            if isinstance(final, Failure):
                failure = final
        lines = [f"{i + 1}. {call_repr(op, args)}" for i, (op, args) in enumerate(steps)]
        msg = (f"failing sequence ({len(steps)} steps, shrunk from {original_len}):\n  "
               + "\n  ".join(lines) + "\n" + failure.message)
        details = {"failure": failure.kind, "contract": failure.contract, "seed": seed, "run": run + 1,
                   "counterexample": [{"call": op, "with": args} for op, args in steps], **failure.details}
        return "failed", msg, details

    def _shrink_steps(self, seq: dict, steps: list, sig: tuple, budget: int = 300) -> list:
        """Delta-debugging style removal of steps while the same failure persists."""
        n = 2
        tries = 0
        while len(steps) >= 2 and tries < budget:
            chunk = max(1, len(steps) // n)
            reduced = False
            for start in range(0, len(steps), chunk):
                cand = steps[:start] + steps[start + chunk:]
                if not cand:
                    continue
                tries += 1
                r = self._replay(seq, cand)
                if isinstance(r, Failure) and r.signature == sig:
                    steps = cand
                    n = max(n - 1, 2)
                    reduced = True
                    break
            if not reduced:
                if chunk == 1:
                    break
                n = min(len(steps), n * 2)
        return steps

    def _shrink_step_args(self, seq: dict, steps: list, sig: tuple, schemas: dict, gen: Generator,
                          budget: int = 300) -> list:
        used = 0
        for i in range(len(steps)):
            op, args = steps[i]
            if not args or used >= budget:
                continue

            def still_fails(a: dict, i: int = i, op: str = op) -> bool:
                cand = steps[:i] + [(op, a)] + steps[i + 1:]
                r = self._replay(seq, cand)
                return isinstance(r, Failure) and r.signature == sig

            new_args, n = shrink_args(gen, schemas.get(op, {}), args, still_fails, budget=budget - used)
            used += n
            steps = steps[:i] + [(op, new_args)] + steps[i + 1:]
        return steps
