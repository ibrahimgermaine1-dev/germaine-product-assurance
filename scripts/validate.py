#!/usr/bin/env python3
"""Pre-release validation for the Germaine Product Assurance Skill.

Standard library only. Exits non-zero if any check fails.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors = []
warnings = []
passed = 0


def check(name, condition, detail=""):
    global passed
    if condition:
        passed += 1
        print(f"PASS  {name}")
    else:
        errors.append(f"{name}: {detail}" if detail else name)
        print(f"FAIL  {name} {detail}")


def warn(name, detail):
    warnings.append(f"{name}: {detail}")
    print(f"WARN  {name} — {detail}")


skill = ROOT / "SKILL.md"
check("SKILL.md exists", skill.is_file())
if not skill.is_file():
    print("\nRESULT: FAIL")
    sys.exit(1)

text = skill.read_text(encoding="utf-8")
lines = text.splitlines()
check("frontmatter opens on line 1", lines[0].strip() == "---", repr(lines[0]))
if "---" not in lines[1:]:
    print("FAIL  frontmatter never closes")
    sys.exit(1)
end = lines.index("---", 1)
fm_lines = lines[1:end]
body = "\n".join(lines[end + 1:])

fm = {}
current = None
for line in fm_lines:
    m = re.match(r"^([a-zA-Z][\w-]*):\s*(.*)$", line)
    if m:
        current = m.group(1)
        fm[current] = m.group(2).strip().strip('"')
    elif line.startswith("  ") and current:
        fm.setdefault(current, {})
        sub = re.match(r"^\s+([a-zA-Z][\w-]*):\s*(.*)$", line)
        if sub:
            if not isinstance(fm[current], dict):
                fm[current] = {}
            fm[current][sub.group(1)] = sub.group(2).strip().strip('"')

name = fm.get("name", "")
desc = fm.get("description", "")
check("name present", bool(name))
check("name is lowercase kebab-case", bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)), name)
check("name <= 64 chars", len(name) <= 64, str(len(name)))
check("name matches folder", name == ROOT.name, f"name={name!r} folder={ROOT.name!r}")
check("description present", bool(desc))
check("description <= 1024 chars", len(desc) <= 1024, str(len(desc)))
check("description mentions when to use", any(k in desc.lower() for k in ("use when", "use this skill")), desc[:80])
check("license declared", bool(fm.get("license")), str(fm.get("license")))
version = (fm.get("metadata") or {}).get("version") if isinstance(fm.get("metadata"), dict) else None
check("metadata.version declared", bool(version), str(version))

if len(lines) > 500:
    warn("SKILL.md length", f"{len(lines)} lines (spec recommends <500)")
else:
    check("SKILL.md <= 500 lines", True, str(len(lines)))

# Relative file references used by the protocol must exist.
refs = set(re.findall(r"`((?:references|templates|scripts)/[^`]+)`", body))
for ref in sorted(refs):
    check(f"reference exists: {ref}", (ROOT / ref).is_file())
check("at least 5 reference files cited", len(refs) >= 5, str(len(refs)))

# No machine-specific paths in the portable protocol.
abs_paths = re.findall(r"[A-Za-z]:\\|/(?:Users|home|opt|var)/", body)
check("no absolute host paths in SKILL.md", not abs_paths, str(abs_paths[:3]))
external = re.findall(r"https?://[^\s)`>]+", body)
check("no external URLs in SKILL.md body", not external, str(external[:3]))

# Testing domain checklist completeness.
matrix = (ROOT / "references/TEST_MATRIX.md").read_text(encoding="utf-8")
domain_ids = {int(n) for n in re.findall(r"^### T(\d{2})", matrix, re.M)}
check("domains T01-T16 complete", domain_ids == set(range(1, 17)), str(sorted(set(range(1, 17)) - domain_ids)))

# Required distribution files.
required = [
    "README.md", "INSTALL.md", "CHANGELOG.md", "LICENSE", "AGENTS.md", "CLAUDE.md",
    ".github/copilot-instructions.md", ".cursor/rules/germaine-product-assurance.mdc",
    "scripts/install.sh", "scripts/install.ps1", "scripts/publish-catalog.py",
    "scripts/coverage.py", "catalog/index.json.example",
    "references/ARCHITECTURE_METHOD.md", "references/USER_PSYCHOLOGY.md",
    "references/COMMUNITY_RESEARCH.md", "references/TEST_MATRIX.md",
    "references/E2E_METHODOLOGY.md", "references/BILLING_CORRECTNESS.md",
    "references/ISSUE_SCHEMA.md", "references/PORTABILITY.md",
    "references/HTML_DESIGN_SPEC.md", "references/HTML_REPORT_SPEC.md",
    "templates/assurance-ledger.md", "templates/feature-catalogue.md",
    "templates/community-registry.csv", "templates/test-plan.md",
]
for rel in required:
    p = ROOT / rel
    check(f"file exists: {rel}", p.is_file() and p.stat().st_size > 20)

# Catalog example must be valid JSON.
try:
    json.loads((ROOT / "catalog/index.json.example").read_text(encoding="utf-8"))
    check("catalog example is valid JSON", True)
except Exception as exc:  # noqa: BLE001
    check("catalog example is valid JSON", False, str(exc))

print(f"\nPassed: {passed} | Warnings: {len(warnings)} | Errors: {len(errors)}")
if errors:
    print("RESULT: FAIL")
    for e in errors:
        print(f"  - {e}")
    sys.exit(1)
print("RESULT: PASSED — safe to release")
