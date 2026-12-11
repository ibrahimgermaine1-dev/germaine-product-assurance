# Issue schema, register and coverage

## Issue format — use exactly this for every finding

```markdown
### QA-001 — Credit can be spent twice on concurrent requests
- **Category:** Credits & limits
- **Severity:** Critical
- **Domains:** T13, T16, T12
- **Checks:** B05-3, B05-2
- **Feature:** F014 (one-click generation)
- **Locations:** `api/credits.ts:42`, `api/generate.ts:88`
- **Evidence:**
  `POST /api/generate` x2 concurrently, balance 1 -> -1; two jobs created.
  (Command/output recorded in ledger step 14; no real user data used.)
- **Impact:** A user can consume more compute than paid for; ledger reconciliation fails.
- **Failure scenario:** Open two tabs, submit a generation in both within the same second.
- **Expected:** Exactly one debit and one job; second request gets a clear 429/402.
- **Recommended fix:** Atomic conditional debit in a transaction with a unique job key.
- **Effort:** M
- **Origin:** E2E / community C012 / architecture data-flow
- **Status:** Open
- **Fix record:** (filled in Phase 7 — files, probe output, regression, order)
```

Rules:
- ID prefixes: `QA-` for functional/QA findings, `BIL-` for billing/credits/limits,
  `QA-NEW-` / `BIL-NEW-` for discoveries in Phase 8 or the verifier pass.
- One issue = one root cause. Multiple locations are listed under one issue. If one change
  fixes several domains, keep one issue and list all domains with before/after evidence.
- Never write a live secret, token, password, private key, or PII in evidence. Show the
  pattern and mark it `<redacted>`. `file:line` is enough to locate it.
- `Effort`: S (one file/trivial), M (a few files/config+code), L (architecture, migration,
  or third-party coordination).
- `Origin` must be one of: `E2E`, `community`, `architecture`, `verifier`, `user`.
- Every `Fail` from any domain becomes an issue or is explicitly recorded as noise with a
  reason. No finding disappears between phases.

## Severity rubric

| Severity | Use when |
|---|---|
| Critical | Money can be taken or granted incorrectly; data loss; authentication bypass; privilege escalation; destructive bug on a primary flow. |
| High | Primary feature broken for a common user; security exposure; persistent corruption; billing state wrong for a segment; no server-side gating. |
| Medium | Secondary feature broken; confusing error with no recovery; responsive/a11y barrier; inconsistent cross-feature state; rate limit too lax. |
| Low | Cosmetic, wording, minor layout, non-blocking polish with evidence. |

When in doubt, raise severity and explain why. A money bug is never Low.

## Status lifecycle

`Open` → `Approved` → `In progress` → `Fixed & verified` (terminal)

Also allowed: `Blocked (reason)` needs user input or access; `Open (deferred)` was excluded
by the user; `Disputed` when the user rejects the finding — keep the evidence and the
user's reason, do not delete the row.

`Fixed & verified` requires: changed files listed, the original failing probe re-run with
output, and a regression check recorded. Anything less stays `In progress`.

## Register summary table (end of Phase 6)

```markdown
| ID | Severity | Title | Domains | Feature | Locations | Effort | Status |
|---|---|---|---|---|---|---|---|
| QA-001 | Critical | Credit double-spend | T13,T16 | F014 | api/credits.ts:42 | M | Open |
| BIL-001 | High | Webhook replay re-grants plan | T12 | F021 | billing/hook.ts:19 | M | Open |
```

## Coverage matrix (end of Phase 1, Phase 5 and Phase 8)

```markdown
| Domain | Applicable | Pass | Fail | N/A (reason) | Blocked |
|---|---:|---:|---:|---:|---:|
| T01 Functional | | | | | |
| T02 Edge input | | | | | |
| T03 Inter-feature | | | | | |
| T04 Auth/authz | | | | | |
| T05 Data integrity | | | | | |
| T06 API contract | | | | | |
| T07 Error/recovery | | | | | |
| T08 Responsive | | | | | |
| T09 Accessibility | | | | | |
| T10 Performance | | | | | |
| T11 Security | | | | | |
| T12 Billing | | | | | |
| T13 Credits/limits | | | | | |
| T14 i18n | | | | | |
| T15 Plan gating | | | | | |
| T16 Concurrency | | | | | |
```

## Ledger rules

Copy `templates/assurance-ledger.md` to `<project>/.germaine/assurance-ledger.md` at Phase 0
and update it after every batch, register change, approval, fix, and verification.

- The fix log is append-only. Never rewrite history to hide a failure.
- Each fix-log row: order, id, status, files changed, probe run, result, regression check.
- Record approval verbatim in substance: who chose what, at which step of the session.
- On resume: read the ledger first, verify current files match the recorded state, then
  continue from the first non-verified issue. Do not restart from Phase 0.
- `scripts/coverage.py` reads the ledger and recomputes the headline numbers. If the
  script's counts disagree with prose, the script wins and the ledger is corrected.
