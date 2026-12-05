"""Run reports: requirement traceability, console output, JSON, JUnit XML, Markdown."""
from __future__ import annotations

import datetime as _dt
import json
import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any, TextIO

from .model import Spec
from .runner import CaseResult, Runner

STATUS_ORDER = ("passed", "failed", "error", "skipped")


def build_report(spec: Spec, runner: Runner, results: list[CaseResult], target: str, duration: float) -> dict:
    stats = runner.stats.data
    contracts: list[dict] = []
    contract_reqs: dict[str, list[str]] = {}
    failed_contracts = {r.details.get("contract") for r in results if r.status == "failed"}
    for kind, op, c in spec.contracts():
        s = stats.get(c["id"], {"evaluated": 0, "violated": 0, "implies_total": 0, "implies_true": 0})
        entry = {
            "id": c["id"], "kind": kind, "operation": op, "expr": c["expr"], "covers": c.get("covers", []),
            "evaluated": s["evaluated"], "violated": s["violated"],
            "status": "failed" if c["id"] in failed_contracts else ("checked" if s["evaluated"] else "unchecked"),
        }
        if kind == "pre" and "otherwise" in c:
            entry["otherwise"] = c["otherwise"]["raises"]
        if s["implies_total"]:
            entry["implies_antecedent_true"] = s["implies_true"]
            entry["implies_total"] = s["implies_total"]
        contracts.append(entry)
        contract_reqs[c["id"]] = c.get("covers", [])

    warnings = list(runner.warnings)
    for c in contracts:
        if c.get("implies_total") and not c.get("implies_antecedent_true"):
            warnings.append(f"{c['id']}: vacuous - the condition of implies() was never true in "
                            f"{c['implies_total']} evaluations; strengthen generation or add examples")
        if c["kind"] != "pre" and c["evaluated"] == 0 and c["status"] != "failed":
            warnings.append(f"{c['id']}: never evaluated by this run")
        if c.get("otherwise") and c["evaluated"] and not c["violated"]:
            warnings.append(f"{c['id']}: error path (raises {c['otherwise']}) was never exercised; "
                            "add an example or widen the generated inputs")

    requirements = []
    for req in spec.requirements:
        rid = req["id"]
        tests = [r for r in results if rid in r.covers]
        cons = [c for c in contracts if rid in c["covers"]]
        failing = [r.id for r in tests if r.status in ("failed", "error")] + \
                  [c["id"] for c in cons if c["status"] == "failed"]
        verified_by = [r.id for r in tests if r.status == "passed"] + \
                      [c["id"] for c in cons if c["status"] == "checked"]
        if failing:
            status = "failed"
        elif verified_by:
            status = "verified"
        elif tests or cons:
            status = "not-run"
        else:
            status = "uncovered"
        requirements.append({
            "id": rid, "text": req["text"], "priority": req.get("priority"), "status": status,
            "tests": [r.id for r in tests], "contracts": [c["id"] for c in cons], "failing": failing,
        })

    counts = {s: sum(1 for r in results if r.status == s) for s in STATUS_ORDER}
    req_counts = {s: sum(1 for r in requirements if r["status"] == s)
                  for s in ("verified", "failed", "not-run", "uncovered")}
    return {
        "mtspec_report": "1.0",
        "spec": {"id": spec.id, "title": spec.title, "version": spec.data.get("version"),
                 "path": str(spec.path) if spec.path else None},
        "target": target,
        "seed": runner.seed,
        "finished": _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds"),
        "duration": round(duration, 3),
        "summary": {"cases": len(results), **counts, "requirements": {"total": len(requirements), **req_counts}},
        "cases": [r.to_dict() for r in results],
        "requirements": requirements,
        "contracts": contracts,
        "warnings": warnings,
    }


def report_ok(report: dict) -> bool:
    s = report["summary"]
    return s["failed"] == 0 and s["error"] == 0


# ---------------------------------------------------------------- console

class Style:
    def __init__(self, stream: TextIO, color: bool | None = None):
        if color is None:
            color = stream.isatty() and os.environ.get("NO_COLOR") is None
        self.color = color

    def __call__(self, text: str, code: str) -> str:
        return f"\033[{code}m{text}\033[0m" if self.color else text


_LABELS = {"passed": ("PASS", "32"), "failed": ("FAIL", "31;1"), "error": ("ERROR", "35;1"),
           "skipped": ("SKIP", "33")}


def print_case(res: CaseResult, stream: TextIO = sys.stdout, verbose: bool = False,
               global_seed: int | None = None) -> None:
    style = Style(stream)
    label, code = _LABELS[res.status]
    title = f" {res.title}" if res.title else ""
    covers = f" [{', '.join(res.covers)}]" if res.covers else ""
    extra = f"  ({res.message})" if res.status == "passed" and res.message and verbose else ""
    stream.write(f"  {style(f'{label:5}', code)} {res.kind:8} {res.id}{title}{style(covers, '2')}{extra}\n")
    if res.status in ("failed", "error") and res.message:
        for line in res.message.splitlines():
            stream.write(f"        {line}\n")
        if res.details.get("seed") is not None and global_seed is not None:
            stream.write(style(f"        (reproduce: --seed {global_seed} --only {res.id})\n", "2"))
    stream.flush()


def print_summary(report: dict, stream: TextIO = sys.stdout, verbose: bool = False) -> None:
    style = Style(stream)
    s = report["summary"]
    stream.write("\nRequirements traceability:\n")
    marks = {"verified": ("OK", "32"), "failed": ("NG", "31;1"), "not-run": ("--", "33"),
             "uncovered": ("??", "33;1")}
    for req in report["requirements"]:
        mark, code = marks[req["status"]]
        by = req["failing"] if req["status"] == "failed" else (req["tests"] + req["contracts"])
        text = req["text"] if len(req["text"]) <= 60 else req["text"][:57] + "..."
        stream.write(f"  {style(mark, code)} {req['id']:<14} {text}\n")
        if verbose or req["status"] == "failed":
            stream.write(style(f"       {req['status']}: {', '.join(by) or '-'}\n", "2"))
    if report["warnings"]:
        stream.write("\nWarnings:\n")
        for w in report["warnings"]:
            stream.write(f"  - {w}\n")
    r = s["requirements"]
    parts = [f"{s['passed']} passed", f"{s['failed']} failed", f"{s['error']} errors"]
    line = (f"\n{', '.join(parts)} in {report['duration']:.2f}s | requirements: {r['verified']}/{r['total']} "
            f"verified, {r['failed']} failed, {r['uncovered']} uncovered | seed {report['seed']}\n")
    stream.write(style(line, "32;1" if report_ok(report) else "31;1"))


# ---------------------------------------------------------------- files

def write_json(report: dict, path: str | Path) -> None:
    Path(path).write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_junit(report: dict, path: str | Path) -> None:
    s = report["summary"]
    suite = ET.Element("testsuite", {
        "name": report["spec"]["id"], "tests": str(s["cases"]), "failures": str(s["failed"]),
        "errors": str(s["error"]), "skipped": str(s["skipped"]), "time": str(report["duration"]),
        "timestamp": report["finished"],
    })
    props = ET.SubElement(suite, "properties")
    ET.SubElement(props, "property", {"name": "seed", "value": str(report["seed"])})
    ET.SubElement(props, "property", {"name": "target", "value": report["target"]})
    for c in report["cases"]:
        name = f"{c['id']} {c['title']}".strip()
        tc = ET.SubElement(suite, "testcase", {
            "classname": f"{report['spec']['id']}.{c['kind']}", "name": name, "time": str(c["duration"]),
        })
        if c["status"] in ("failed", "error"):
            tag = "failure" if c["status"] == "failed" else "error"
            el = ET.SubElement(tc, tag, {"message": c["message"].splitlines()[0] if c["message"] else c["status"]})
            el.text = c["message"] + "\n\n" + json.dumps(c["details"], ensure_ascii=False, indent=2)
        elif c["status"] == "skipped":
            ET.SubElement(tc, "skipped")
        if c["covers"]:
            ET.SubElement(tc, "system-out").text = "covers: " + ", ".join(c["covers"])
    ET.indent(suite)
    ET.ElementTree(suite).write(path, encoding="utf-8", xml_declaration=True)


def _md_escape(text: Any) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def write_markdown(report: dict, path: str | Path) -> None:
    s = report["summary"]
    r = s["requirements"]
    lines = [
        f"# 仕様テスト結果: {report['spec']['title']} (`{report['spec']['id']}`)",
        "",
        f"- 対象: `{report['target']}`",
        f"- 実行日時: {report['finished']} / 所要 {report['duration']:.2f}s / seed `{report['seed']}`",
        f"- テストケース: {s['cases']} 件（成功 {s['passed']}・失敗 {s['failed']}・エラー {s['error']}）",
        f"- 要求: {r['total']} 件（検証済 {r['verified']}・不合格 {r['failed']}・未実行 {r['not-run']}・未カバー {r['uncovered']}）",
        "",
        "## 要求トレーサビリティ",
        "",
        "| 要求ID | 要求 | 判定 | テスト | 契約 |",
        "|---|---|---|---|---|",
    ]
    status_ja = {"verified": "✅ 検証済", "failed": "❌ 不合格", "not-run": "⚠️ 未実行", "uncovered": "⚠️ 未カバー"}
    for req in report["requirements"]:
        lines.append(f"| {req['id']} | {_md_escape(req['text'])} | {status_ja[req['status']]} | "
                     f"{', '.join(req['tests']) or '-'} | {', '.join(req['contracts']) or '-'} |")
    lines += ["", "## テストケース", "", "| ID | 種別 | 内容 | 判定 | 備考 |", "|---|---|---|---|---|"]
    status_case = {"passed": "✅", "failed": "❌", "error": "💥", "skipped": "⏭"}
    for c in report["cases"]:
        note = c["message"].splitlines()[0] if c["message"] else ""
        lines.append(f"| {c['id']} | {c['kind']} | {_md_escape(c['title'])} | {status_case[c['status']]} | "
                     f"{_md_escape(note)} |")
    failures = [c for c in report["cases"] if c["status"] in ("failed", "error")]
    if failures:
        lines += ["", "## 失敗の詳細", ""]
        for c in failures:
            lines += [f"### {c['id']} {c['title']}", "", "```text", c["message"], "```", ""]
            if c["details"].get("counterexample") is not None:
                lines += ["反例:", "", "```json",
                          json.dumps(c["details"]["counterexample"], ensure_ascii=False, indent=2), "```", ""]
    lines += ["", "## 契約（事前・事後条件／不変条件）", "", "| ID | 種別 | 操作 | 評価回数 | 判定 |",
              "|---|---|---|---|---|"]
    for c in report["contracts"]:
        lines.append(f"| {c['id']} | {c['kind']} | {c['operation'] or '-'} | {c['evaluated']} | {c['status']} |")
    if report["warnings"]:
        lines += ["", "## 警告", ""] + [f"- {_md_escape(w)}" for w in report["warnings"]]
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")
