# Germaine Product Assurance Skill

An open, agent-agnostic enforcement protocol for the question *"is this app actually
ready for real users?"* It goes beyond a security scan or a profitability model: it
understands the app, models its real users, captures what real communities complain about,
then tests **every feature** end to end across **16 domains**, one feature at a time, and
fixes every confirmed issue serially until the numbers say it is done.

> Machine name: `germaine-product-assurance`
> Human title: **Germaine Product Assurance Skill**
> Format: [Agent Skills](https://agentskills.io/specification) folder + `AGENTS.md` fallback
> License: MIT

## Why it is strict

Most agents respond to "audit my app" with a shallow pass and a confident summary. This
protocol makes that impossible to hide:

- a **feature denominator** is fixed before testing and cannot shrink silently;
- every verdict needs **evidence** (`file:line`, command output, HTTP exchange, screenshot,
  or a captured URL + verbatim quote);
- a durable **ledger** records every step and can be resumed;
- a **hard approval gate** separates discovery from repair;
- fixes are **one at a time**, each re-tested against the original failure;
- an **adversarial verifier pass** tries to falsify the first pass;
- completion is a **numeric gate**, not an adjective.

## The nine phases

| Phase | What it produces |
|---|---|
| 0 — Authorization & inventory | stack, file count, feature census (the denominator), authorization, scope budget |
| 1 — Deep comprehension | architecture model, data flows, state machines, feature catalogue |
| 2 — Users & psychology | evidence-backed segments, expectation ladder, mismatches — no invented personas |
| 3 — Community research | ≥50 captured items across ≥5 venues, verbatim quotes, complaint map |
| 4 — Test matrix | feature × domain cases T01–T16, negative and stress cases |
| 5 — Serial E2E execution | evidence per case, a stress pass per feature, candidate issues — no fixes |
| 6 — Issue register & approval | deduped, severity-ranked register, hard stop |
| 7 — Serial fix loop | one issue, re-run the failing probe, regression check, ledger row |
| 8 — Full re-test & verifier | all cases re-run, billing readiness gates, adversarial falsification |
| 9 — Completion & report | numeric gate, then an optional self-contained HTML report |

The 16 domains (full detail in `references/TEST_MATRIX.md`): functional, edge/invalid
input, inter-feature integration, auth/authz, data integrity, API contract, error/recovery,
responsiveness/visual, accessibility, performance/load, security probes, billing
correctness, credits/quotas/rate limits, i18n, plan/role gating, concurrency/idempotency.

## Relationship to the other Germaine skills

- `germaine-security-performance` — deeper line-by-line security/performance checklists.
  This skill inherits its register, ledger, serial-fix and stress-test pattern.
- `germaine-monetization-audit` — pricing, unit economics and profitability. This skill
  tests billing *correctness* (idempotency, credits, races, gating), not profitability.

They can be run together; this one is the orchestration layer for product assurance.

## Install

See `INSTALL.md` for the full per-agent matrix. Quick start:

```bash
./scripts/install.sh --scope project       # all supported agent skill paths
./scripts/install.sh --agent claude --scope global
```

```powershell
.\scripts\install.ps1 -Scope Project
.\scripts\install.ps1 -Agent claude -Scope Global
```

Agents without skill support can use `AGENTS.md` / `CLAUDE.md` /
`.github/copilot-instructions.md` / `.cursor/rules/` directly, or paste `SKILL.md` into the
chat and say which phase you are on.

## Repository layout

```
SKILL.md                       canonical protocol (<500 lines)
references/                    one protocol detail file per concern
templates/                     ledger, feature catalogue, community registry, test plan
scripts/validate.py            release validation (stdlib)
scripts/coverage.py            deterministic ledger coverage counter
scripts/install.sh|ps1         cross-agent installation
scripts/publish-catalog.py     static HTTP skill catalog generator
AGENTS.md, CLAUDE.md, ...      compatibility shims
```

## Contributing / release checks

Keep `SKILL.md` under 500 lines, keep file references one level deep, and bump
`metadata.version` when the protocol changes. Before committing:

```bash
python scripts/validate.py
python scripts/coverage.py --selftest
```

## Authorizing tests

This skill refuses to probe systems you do not own, requires sandbox/test mode for
payments, and forbids real customer data. It is a protocol for *your* app and *your*
authorized test environment.
