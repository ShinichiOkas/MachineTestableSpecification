"""Bindings between a spec and the implementation under test.

Two adapters are provided:

``python``
    Imports a module (stateless operations = module functions) or a factory
    ``package.module:Name`` (stateful: a fresh object per test, operations are
    methods).  Arguments are passed as keyword arguments.

``process``
    Starts a command that speaks the *MTSpec JSON-lines protocol* on
    stdin/stdout, so implementations in any language can be tested::

        -> {"id": 1, "op": "reserve", "args": {"sku": "SKU-001", "qty": 3}}
        <- {"id": 1, "result": 7}
        <- {"id": 1, "error": {"type": "OutOfStockError", "message": "...", "types": ["InventoryError"]}}

    A fresh process is started per test for stateful specs.
"""
from __future__ import annotations

import importlib
import inspect
import json
import os
import queue
import shlex
import subprocess
import sys
import threading
from collections import deque
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from .util import to_jsonable


class TargetError(Exception):
    """The implementation could not be reached or violated the adapter protocol."""


@dataclass
class Outcome:
    ok: bool
    value: Any = None
    error_type: str | None = None
    error_types: tuple[str, ...] = ()
    error_message: str = ""
    conversion_error: str | None = None

    def raised(self, name: str) -> bool:
        return not self.ok and (name == self.error_type or name in self.error_types)

    def describe(self) -> str:
        if self.ok:
            from .expr import fmt

            return f"returned {fmt(self.value)}"
        msg = f": {self.error_message}" if self.error_message else ""
        return f"raised {self.error_type}{msg}"

    def to_json(self) -> dict:
        if self.ok:
            return {"result": self.value}
        return {"error": {"type": self.error_type, "message": self.error_message}}


class Target:
    description = "target"

    def call(self, op: str, args: dict[str, Any]) -> Outcome:  # pragma: no cover - interface
        raise NotImplementedError

    def close(self) -> None:
        pass


class TargetFactory:
    description = "target"

    def create(self) -> Target:  # pragma: no cover - interface
        raise NotImplementedError

    def close(self) -> None:
        pass


# ----------------------------------------------------------------------------
# python adapter
# ----------------------------------------------------------------------------

def _error_names(exc: BaseException) -> tuple[str, ...]:
    return tuple(c.__name__ for c in type(exc).__mro__ if c not in (object, BaseException))


class PythonTarget(Target):
    def __init__(self, resolver: Callable[[str], Any], bindings: dict[str, str], description: str):
        self._resolve = resolver
        self._bindings = bindings
        self.description = description

    def call(self, op: str, args: dict[str, Any]) -> Outcome:
        name = self._bindings.get(op, op)
        try:
            fn = self._resolve(name)
        except AttributeError:
            raise TargetError(f"{self.description} has no attribute '{name}' for operation '{op}'") from None
        if not callable(fn):
            raise TargetError(f"'{name}' in {self.description} is not callable")
        try:
            inspect.signature(fn).bind(**args)
        except TypeError as e:
            raise TargetError(f"cannot call {name}() with arguments {sorted(args)}: {e}") from None
        except ValueError:  # builtins without signature
            pass
        try:
            value = fn(**args)
        except Exception as e:  # noqa: BLE001 - errors are outcomes
            names = _error_names(e)
            return Outcome(ok=False, error_type=names[0], error_types=names, error_message=str(e))
        try:
            return Outcome(ok=True, value=to_jsonable(value))
        except TypeError as e:
            return Outcome(ok=True, value=None, conversion_error=str(e))


def _import(module: str) -> Any:
    try:
        return importlib.import_module(module)
    except ImportError as e:
        raise TargetError(f"cannot import module '{module}': {e}") from None


class PythonModuleFactory(TargetFactory):
    def __init__(self, module: str, bindings: dict[str, str]):
        self.module = module
        self.bindings = bindings
        self.description = f"python module {module}"

    def create(self) -> Target:
        mod = _import(self.module)
        return PythonTarget(lambda name: getattr(mod, name), self.bindings, self.description)


class PythonObjectFactory(TargetFactory):
    def __init__(self, ref: str, bindings: dict[str, str]):
        if ":" not in ref:
            raise TargetError(f"factory must look like 'package.module:Name', got '{ref}'")
        self.module, self.attr = ref.split(":", 1)
        self.bindings = bindings
        self.description = f"python factory {ref}"

    def create(self) -> Target:
        obj: Any = _import(self.module)
        for part in self.attr.split("."):
            try:
                obj = getattr(obj, part)
            except AttributeError:
                raise TargetError(f"module '{self.module}' has no attribute '{self.attr}'") from None
        try:
            instance = obj()
        except Exception as e:  # noqa: BLE001
            raise TargetError(f"factory {self.attr}() failed: {type(e).__name__}: {e}") from None
        return PythonTarget(lambda name: getattr(instance, name), self.bindings, self.description)


# ----------------------------------------------------------------------------
# process adapter (JSON lines)
# ----------------------------------------------------------------------------

class ProcessTarget(Target):
    def __init__(self, argv: list[str], cwd: Path, env: dict[str, str], timeout: float,
                 bindings: dict[str, str], description: str):
        self.description = description
        self._bindings = bindings
        self._timeout = timeout
        self._seq = 0
        self._stderr: deque[str] = deque(maxlen=40)
        self._lines: queue.Queue[str | None] = queue.Queue()
        try:
            self._proc = subprocess.Popen(
                argv, cwd=str(cwd), env={**os.environ, **env},
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                text=True, encoding="utf-8", bufsize=1,
            )
        except OSError as e:
            raise TargetError(f"cannot start {argv!r}: {e}") from None
        threading.Thread(target=self._pump_stdout, daemon=True).start()
        threading.Thread(target=self._pump_stderr, daemon=True).start()

    def _pump_stdout(self) -> None:
        assert self._proc.stdout is not None
        for line in self._proc.stdout:
            self._lines.put(line)
        self._lines.put(None)

    def _pump_stderr(self) -> None:
        assert self._proc.stderr is not None
        for line in self._proc.stderr:
            self._stderr.append(line.rstrip("\n"))

    def _stderr_tail(self) -> str:
        tail = "\n".join(list(self._stderr)[-10:])
        return f"\n--- stderr (tail) ---\n{tail}" if tail else ""

    def call(self, op: str, args: dict[str, Any]) -> Outcome:
        self._seq += 1
        request = {"id": self._seq, "op": self._bindings.get(op, op), "args": args}
        try:
            assert self._proc.stdin is not None
            self._proc.stdin.write(json.dumps(request, ensure_ascii=False) + "\n")
            self._proc.stdin.flush()
        except (BrokenPipeError, OSError, ValueError):
            raise TargetError(f"process is not accepting input (exit code {self._proc.poll()})"
                              + self._stderr_tail()) from None
        while True:
            try:
                line = self._lines.get(timeout=self._timeout)
            except queue.Empty:
                raise TargetError(f"no response to {op} within {self._timeout}s" + self._stderr_tail()) from None
            if line is None:
                self._proc.wait(timeout=5)
                raise TargetError(f"process exited (code {self._proc.returncode}) while handling '{op}'"
                                  + self._stderr_tail())
            if line.strip():
                break
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            raise TargetError(f"invalid JSON on stdout (log to stderr instead): {line.strip()[:200]}") from None
        if not isinstance(msg, dict) or msg.get("id") != self._seq:
            raise TargetError(f"unexpected response (expected id {self._seq}): {line.strip()[:200]}")
        if "error" in msg:
            err = msg["error"] if isinstance(msg["error"], dict) else {"type": str(msg["error"])}
            etype = str(err.get("type") or "Error")
            types = tuple(str(t) for t in err.get("types", []) if t)
            return Outcome(ok=False, error_type=etype, error_types=(etype,) + types,
                           error_message=str(err.get("message", "")))
        if "result" not in msg:
            raise TargetError(f"response has neither 'result' nor 'error': {line.strip()[:200]}")
        return Outcome(ok=True, value=msg["result"])

    def close(self) -> None:
        try:
            if self._proc.stdin:
                self._proc.stdin.close()
            self._proc.wait(timeout=3)
        except Exception:  # noqa: BLE001
            self._proc.kill()
            self._proc.wait()


class ProcessFactory(TargetFactory):
    def __init__(self, command: str | list[str], cwd: Path, env: dict[str, str] | None,
                 timeout: float, bindings: dict[str, str]):
        self.argv = shlex.split(command) if isinstance(command, str) else list(command)
        if self.argv and self.argv[0] in ("python", "python3"):
            self.argv[0] = sys.executable
        self.cwd = cwd
        self.env = env or {}
        self.timeout = timeout
        self.bindings = bindings
        self.description = "process " + " ".join(shlex.quote(a) for a in self.argv)

    def create(self) -> Target:
        return ProcessTarget(self.argv, self.cwd, self.env, self.timeout, self.bindings, self.description)


# ----------------------------------------------------------------------------
# construction
# ----------------------------------------------------------------------------

@dataclass
class TargetConfig:
    adapter: str
    module: str | None = None
    factory: str | None = None
    command: str | list[str] | None = None
    cwd: str | None = None
    path: list[str] = field(default_factory=list)
    timeout: float = 10.0
    env: dict[str, str] = field(default_factory=dict)

    @classmethod
    def from_dict(cls, d: dict) -> "TargetConfig":
        return cls(
            adapter=d.get("adapter", "python"),
            module=d.get("module"),
            factory=d.get("factory"),
            command=d.get("command"),
            cwd=d.get("cwd"),
            path=list(d.get("path") or []),
            timeout=float(d.get("timeout", 10.0)),
            env=dict(d.get("env") or {}),
        )


def build_factory(cfg: TargetConfig, base_dir: Path, bindings: dict[str, str]) -> TargetFactory:
    if cfg.adapter == "python":
        for p in reversed([str((base_dir / x).resolve()) for x in cfg.path]):
            if p not in sys.path:
                sys.path.insert(0, p)
        if cfg.factory:
            return PythonObjectFactory(cfg.factory, bindings)
        if cfg.module:
            return PythonModuleFactory(cfg.module, bindings)
        raise TargetError("python target needs 'module' or 'factory'")
    if cfg.adapter == "process":
        if not cfg.command:
            raise TargetError("process target needs 'command'")
        cwd = (base_dir / cfg.cwd).resolve() if cfg.cwd else base_dir.resolve()
        return ProcessFactory(cfg.command, cwd, cfg.env, cfg.timeout, bindings)
    raise TargetError(f"unknown adapter '{cfg.adapter}'")
