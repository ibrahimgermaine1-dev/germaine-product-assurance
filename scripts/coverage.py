#!/usr/bin/env python3
"""Deterministic coverage counter for the Germaine assurance ledger.

Reads .germaine/assurance-ledger.md (or --ledger PATH) and recomputes the headline
numbers from the tables. Prose never overrides these counts. Standard library only.

Usage:
    python scripts/coverage.py --selftest
    python scripts/coverage.py [--ledger PATH] [--format markdown|json]
"""

import argparse
import json
import re
import sys
from pathlib import Path


def cells(line):
    """Return the cells of a markdown table row."""
    if not line.strip().startswith("|"):
        return []
    return [c.strip() for c in line.strip().strip("|").split("|")]


def section(text, title):
    """Return the lines of a '## title' section, excluding its heading."""
    lines = text.splitlines()
    out = []
    inside = False
    for line in lines:
        if line.startswith("## "):
            if inside:
                break
            inside = line[3:].strip().lower() == title.lower()
            continue
        if inside:
            out.append(line)
    return out


def count_rows(text, title, predicate, index, bucket):
    for line in section(text, title):
        c = cells(line)
        if not c or not predicate(c):
            continue
        key = c[index] if index < len(c) else ""
        key = key or "(blank)"
        bucket[key] = bucket.get(key, 0) + 1
    return bucket


def tally(keys, bucket):
    return {k: bucket.get(k, 0) for k in keys}


def analyze(text):
    features = count_rows(
        text, "Feature census (the denominator)",
        lambda c: bool(re.fullmatch(r"F\d+", c[0])), 6, {},
    )
    cases = count_rows(
        text, "Test cases",
        lambda c: c[0].startswith("QA-T"), 6, {},
    )
    issues = count_rows(
        text, "Issue register",
        lambda c: bool(re.match(r"^(QA|BIL)(-[A-Z]+)*-\d+$", c[0])), 8, {},
    )
    severities = count_rows(
        text, "Issue register",
        lambda c: bool(re.match(r"^(QA|BIL)(-[A-Z]+)*-\d+$", c[0])), 1, {},
    )
    files = count_rows(
        text, "File coverage",
        lambda c: bool(re.fullmatch(r"\d+", c[0])), 4, {},
    )
    gates = count_rows(
        text, "Billing production-readiness gates",
        lambda c: bool(re.match(r"^B0\d\b", c[0])), 1, {},
    )

    feat_total = sum(features.values())
    feat_tested = sum(n for k, n in features.items() if k.startswith("Tested"))
    feat_blocked = features.get("BLOCKED", 0) + features.get("Blocked", 0)

    case_total = sum(cases.values())
    case_pass = cases.get("Pass", 0)
    case_fail = cases.get("Fail", 0) + sum(n for k, n in cases.items() if k.startswith("Fail"))
    case_blocked = cases.get("BLOCKED", 0) + cases.get("Blocked", 0)
    case_planned = cases.get("Planned", 0)

    open_statuses = ("Open", "Approved", "In progress", "Disputed")
    open_issues = sum(n for k, n in issues.items() if k in open_statuses)
    verified = issues.get("Fixed & verified", 0)
    deferred = issues.get("Open (deferred)", 0) + issues.get("Deferred", 0)
    critical = severities.get("Critical", 0)
    high = severities.get("High", 0)

    file_total = sum(files.values())
    file_visited = sum(n for k, n in files.items() if k.lower() in ("yes", "y", "true", "done", "visited"))

    gate_total = sum(gates.values())
    gate_pass = gates.get("Pass", 0)

    reasons = []
    if feat_total == 0:
        reasons.append("feature census is empty")
    elif feat_tested != feat_total:
        reasons.append(f"features tested {feat_tested}/{feat_total}")
    if case_total == 0:
        reasons.append("test plan is empty")
    if case_planned:
        reasons.append(f"{case_planned} cases still Planned")
    if case_fail:
        reasons.append(f"{case_fail} cases Failed")
    if case_blocked:
        reasons.append(f"{case_blocked} cases BLOCKED")
    if open_issues:
        reasons.append(f"{open_issues} open issues")
    if critical or high:
        reasons.append(f"{critical} Critical / {high} High findings recorded")
    if file_total and file_visited != file_total:
        reasons.append(f"files visited {file_visited}/{file_total}")
    if gate_total and gate_pass != gate_total:
        reasons.append(f"billing gates passed {gate_pass}/{gate_total}")

    return {
        "features": {"total": feat_total, "tested": feat_tested, "blocked": feat_blocked,
                     "statuses": features},
        "cases": {"total": case_total, "pass": case_pass, "fail": case_fail,
                  "blocked": case_blocked, "planned": case_planned, "statuses": cases},
        "issues": {"total": sum(issues.values()), "open": open_issues,
                   "verified": verified, "deferred": deferred,
                   "critical": critical, "high": high, "statuses": issues},
        "files": {"total": file_total, "visited": file_visited, "statuses": files},
        "billing_gates": {"total": gate_total, "pass": gate_pass, "statuses": gates},
        "result": "PASS" if not reasons else "FAIL",
        "reasons": reasons,
    }


def markdown(data):
    f, c, i, fs, b = (data["features"], data["cases"], data["issues"],
                      data["files"], data["billing_gates"])
    lines = [
        "## Germaine — deterministic coverage",
        "| Metric | Count |",
        "|---|---:|",
        f"| Features tested | {f['tested']} / {f['total']} |",
        f"| Test cases Pass | {c['pass']} / {c['total']} |",
        f"| Test cases Fail / BLOCKED / Planned | {c['fail']} / {c['blocked']} / {c['planned']} |",
        f"| Open issues | {i['open']} / {i['total']} |",
        f"| Fixed & verified | {i['verified']} |",
        f"| Critical / High | {i['critical']} / {i['high']} |",
        f"| Files visited | {fs['visited']} / {fs['total']} |",
        f"| Billing gates passed | {b['pass']} / {b['total']} |",
        "",
    ]
    if data["reasons"]:
        lines.append("Blocking reasons:")
        lines.extend(f"- {r}" for r in data["reasons"])
    else:
        lines.append("No blocking reasons found.")
    lines.append("")
    lines.append(f"COVERAGE RESULT: {data['result']}")
    return "\n".join(lines)


def selftest():
    sample = """## Feature census (the denominator)
| ID | Feature | Entry point | Plan/role | State machine | Cost driver | Test status | Evidence |
|---|---|---|---|---|---|---|---|
| F001 | A | /a | free | none | 0 | Tested (evidence) | x |
| F002 | B | /b | paid | none | 0 | Planned | |
## Test cases
| Case | Feature | Domain | Setup | Input / action | Expected | Result | Evidence |
|---|---|---|---|---|---|---|---|
| QA-T001 | F001 | T01 | s | i | e | Pass | x |
## Issue register
| ID | Severity | Title | Domains | Feature | Locations | Effort | Origin | Status | Approved? |
|---|---|---|---|---|---|---|---|---|---|
| QA-001 | High | t | T01 | F001 | a:1 | S | E2E | Open | yes |
## File coverage
| # | File | Lines | Batch | Visited | State | Notes |
|---:|---|---:|---|---|---|---|
| 1 | a.py | 10 | 1 | yes | done | |
## Billing production-readiness gates
| Gate | Status | Evidence | Issue IDs |
|---|---|---|---|
| B01 Pricing display | Pass | x | |
"""
    data = analyze(sample)
    ok = (
        data["features"]["total"] == 2
        and data["features"]["tested"] == 1
        and data["cases"]["pass"] == 1
        and data["issues"]["open"] == 1
        and data["files"]["visited"] == 1
        and data["billing_gates"]["pass"] == 1
        and data["result"] == "FAIL"
    )
    print("SELFTEST PASSED" if ok else "SELFTEST FAILED")
    return 0 if ok else 1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ledger", default=".germaine/assurance-ledger.md")
    parser.add_argument("--format", choices=["markdown", "json"], default="markdown")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args()

    if args.selftest:
        return selftest()

    path = Path(args.ledger)
    if not path.is_file():
        print(f"BLOCKED: ledger not found: {path}")
        return 2
    data = analyze(path.read_text(encoding="utf-8"))
    if args.format == "json":
        print(json.dumps(data, indent=2))
    else:
        print(markdown(data))
    return 0 if data["result"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
