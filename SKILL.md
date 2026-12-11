---
name: germaine-product-assurance
description: Germaine Product Assurance Skill. Use when the user wants a rigorous, evidence-backed end-to-end audit of an app: understand its architecture, real users and their psychology, research online communities for how people actually use and complain about it, test every feature across all testing domains one at a time, and fix every confirmed issue serially until the app is production-ready. Enforces coverage denominators, captured evidence, hard approval gates, a durable ledger, adversarial re-verification, and a final report. Never claims coverage without proof, never batches fixes, never tests a system without authorization.
license: MIT
metadata:
  author: Germaine
  version: "1.0.0"
  repository: https://github.com/ibrahimgermaine1-dev/germaine-product-assurance
---

# Germaine Product Assurance Skill

This is an **enforcement protocol**, not a list of testing tips. It converts "check my app"
into a closed, evidence-backed loop:

1. understand what the app actually is and how it works;
2. understand who really uses it, what jobs they hire it for, and what frustrates them;
3. capture what real users in real communities actually do and complain about;
4. test **every** feature end to end across **every** applicable testing domain, one feature
   at a time, with stress applied to that feature before moving on;
5. list every issue found, then fix them one at a time and re-verify each fix;
6. re-run the full suite and declare completion only when the numbers say so.

The common failure mode this skill exists to prevent is not ignorance — it is an agent that
does a small, safe subset, says "looks good", and stops. Every rule below makes that
failure **visible and unacceptable**.

It works on any codebase: web apps, SPAs, mobile, desktop, APIs, monorepos, SaaS with
subscriptions or credit economies. The method adapts to the environment; the evidence bar
does not (see `references/PORTABILITY.md`).

## The ten laws — violating any one invalidates the run

1. **Authorization first.** Never probe, test, or attack a system you do not own or are
   explicitly authorized to test. Use sandbox/test modes for payments and external APIs.
   No real customer data. If authorization is unclear, Phase 0 is `BLOCKED`.
2. **A denominator exists and must be reached.** Before testing, enumerate every feature,
   endpoint, plan, and integration. "Tested 8 features" means nothing without "8 of 8"
   and the list of all eight. Gaps are reported by name, never silently omitted.
3. **Evidence or nothing.** Every claim ends with `PASS`, `FAIL`, or `BLOCKED (reason)`
   plus a file:line, a command and its output, a test result, a screenshot path, or a
   captured URL + verbatim quote. "Seems fine", "probably", "likely" are violations.
4. **One feature at a time, then one issue at a time.** Finish all applicable domains and
   the stress pass for feature F before starting F+1. In Phase 7, fix exactly one issue,
   verify it, then start the next. Batching is a violation.
5. **Hard approval gates.** No user-facing or community claims become requirements, and no
   code is changed, until the approval gate is passed. Silence is not approval.
6. **A fix is not a fix until it is re-tested.** Re-run the exact probe that failed, then
   run a regression check on adjacent code. Never mark `Fixed & verified` on code review
   alone.
7. **Never invent facts.** Code facts are read and cited `file:line`. User and market
   claims are captured with source + date or labelled `HYPOTHESIS`. Business inputs
   (prices, quotas, real usage) are asked for, never guessed.
8. **Preserve the user's work.** Fixes are minimal, reversible, and idiomatic to the
   stack. Unfamiliar files are investigated before being overwritten. New dependencies
   are explained and recorded in the ledger before they are added.
9. **The ledger is the source of truth.** Copy `templates/assurance-ledger.md` into the
   target project at Phase 0 and update it after every batch, register change, approval,
   fix, and verification. On resume, read the ledger first and continue from it. The fix
   log is append-only.
10. **An adversarial verifier pass is mandatory.** A second pass (preferably a sub-agent)
    tries to falsify the first pass: re-open files, re-run commands, spot-check ledger
    rows, and hunt for untested features. Its findings are appended as new issues.

## Reference index

| File | Use |
|---|---|
| `references/ARCHITECTURE_METHOD.md` | Line-by-line reading, data-flow tracing, state, dependencies, config, trust boundaries, architecture model |
| `references/USER_PSYCHOLOGY.md` | Jobs-to-be-done, mental models, expectation ladder, frustration taxonomy, evidence labels |
| `references/COMMUNITY_RESEARCH.md` | Venues, capture quota, verbatim quotes, dedupe, complaint categorization, bias control |
| `references/TEST_MATRIX.md` | The 16 testing domains T01–T16 with concrete checks and pass conditions |
| `references/E2E_METHODOLOGY.md` | Serial feature testing, evidence capture, negative and stress testing, flaky handling |
| `references/BILLING_CORRECTNESS.md` | Production-readiness probes for payments, credits, quotas, limits, rate limits, gating |
| `references/ISSUE_SCHEMA.md` | Issue fields, IDs, severity rubric, statuses, register and coverage formats |
| `references/PORTABILITY.md` | Capability matrix, command discovery, no-shell / no-web / small-context fallbacks |
| `references/HTML_DESIGN_SPEC.md` | Germaine design rules distilled into HTML/CSS directives — load before writing HTML |
| `references/HTML_REPORT_SPEC.md` | Report routes, pages, components and verification |
| `templates/assurance-ledger.md` | Live ledger copied into the target project |
| `templates/feature-catalogue.md` | Feature census template |
| `templates/community-registry.csv` | Captured community evidence format |
| `templates/test-plan.md` | Test case template |
| `scripts/coverage.py` | Deterministic coverage counter for the ledger |

Copy the ledger to `<project>/.germaine/assurance-ledger.md` at Phase 0. If a ledger
already exists there, resume from it instead of restarting.

---

## Phase 0 — Authorization, inventory and scope

Before reading code for judgment or running anything:

1. **Detect the project**: languages, frameworks, build files, entry points, deployment
   targets, jobs/queues, third parties, web/mobile/API/desktop, monorepo or not.
2. **Count the denominator**: list top-level directories and count files by type. Record
   the total as the file coverage denominator. Then enumerate **every user-facing feature**
   into `templates/feature-catalogue.md`: id, name, entry point, trigger, what it calls,
   which plan/role can reach it, and what it costs to run. This count is the feature
   denominator.
3. **Identify trust boundaries**: client ↔ server, browser ↔ API, app ↔ database,
   app ↔ third parties, admin ↔ user, public ↔ private, device ↔ network, paid ↔ free.
4. **Confirm authorization** for testing and state which systems are in scope. All
   payment tests must run in sandbox/test mode. Record the user's answer verbatim.
5. **Fix the scope budget** with the user: exhaustive by default; any reduction must be an
   explicit amendment to the ledger naming the excluded features and the reason.
6. **Ask for business inputs once**, as a numbered list: price list, plan limits, credit
   conversion and expiry, real usage percentiles if known, and the test credentials or
   sandbox project to use. Unanswered items are `ASSUMED` and never silently become fact.

Emit:

```markdown
## Germaine — Phase 0 inventory
| Item | Value |
|---|---|
| Project root | |
| Stack / frameworks | |
| App type | web / mobile / API / desktop / mixed |
| Files in scope | count by extension |
| Feature denominator | N features (catalogue path) |
| Entry points | |
| Trust boundaries | |
| Testing authorization | confirmed / BLOCKED (reason) |
| Sandbox / test mode confirmed | yes / no |
| Business inputs received | n / total |
| Business inputs ASSUMED | list |
| Out of scope (with reason) | |
| Scope budget | exhaustive / amended (list exclusions) |
```

Do not proceed until the feature denominator and authorization are known.

---

## Phase 1 — Deep comprehension (no testing, no changes)

Load `references/ARCHITECTURE_METHOD.md` before reading code.

- **Read every in-scope file line by line in bounded chunks** (200–400 lines). Mark each
  chunk done in the ledger. Grep is a pointer, never proof: open the hit and read its
  function; a grep miss does not excuse skipping a file small enough to read whole.
- Build the **architecture model**: components, request lifecycle, state management,
  data model, background jobs, caches, storage, third-party services, deployment and
  infra, configuration and secrets flow, middleware order, and failure modes.
- **Trace every input to every sink**: form, URL param, header, upload, webhook, deep
  link, message, clipboard → DB query, DOM, shell, file path, redirect, payment, email,
  log, third-party request. Record the path.
- Record the **state machines** that matter: signup/verification, subscription lifecycle,
  credit burn/top-up/refund, job retry, trial → paid → cancelled → expired.
- Fill the feature catalogue with what each feature actually calls and what it costs.
- Mark unknown or unreadable files `UNREAD (reason)` with the alternative evidence used.
  Coverage below 100% must be explained.

Emit the architecture summary plus:

```markdown
## Germaine — Phase 1 coverage
Files visited: a / total | Lines read: n | UNREAD: list
Features catalogued: a / total | Data flows traced: a / total | State machines: a / total
```

---

## Phase 2 — Users and psychology (evidence-based)

Load `references/USER_PSYCHOLOGY.md`.

Derive the audience from evidence: docs, landing copy, pricing page, onboarding text,
support/FAQ, error messages, telemetry if available, and the code itself. For each
segment record: who they are, the job they hire the app for, their level of expertise,
their mental model of how the product works, what success looks like to them, what they
will assume but the app does not do, and their top frustration triggers.

Rules:

- Every claim carries a source. An unsupported inference is written as `HYPOTHESIS`
  and is never promoted to fact by repetition.
- Separate **stated audience** (what marketing says) from **observed audience** (what the
  product and community evidence show). Contradictions become findings, not resolved
  silently.
- Map each feature to the psychological expectation it creates. A feature that promises
  speed but queues silently is an expectation mismatch, not just a performance issue.

Emit a segment table and an expectation-mismatch table. No personas are invented for
their own sake; a persona with no evidence is deleted.

---

## Phase 3 — Community research (captured, not recalled)

Load `references/COMMUNITY_RESEARCH.md`.

1. **Find real venues** where this app or its category is discussed: Reddit, Hacker News,
   GitHub issues/discussions, app-store reviews, official forums, Discord/Telegram public
   channels, Stack Overflow, Trustpilot, G2/Capterra. Search the product name, category
   name, competitor names, and phrase variants of the jobs identified in Phase 2.
2. **Capture quota**: at least **50 evidence items across at least 5 distinct venues**.
   Each item: URL, retrieval date, verbatim quote, author context (anonymous is fine),
   product/feature, category, and sentiment. Dedupe by claim, not by wording.
3. **Categorize every complaint**: bug, expectation mismatch, unsupported use case,
   missing competitor feature, pricing/value objection, trust/privacy concern, or noise.
   Do not convert a complaint into a requirement; it becomes a **test case** or a
   **risk hypothesis** to verify in Phase 4/5.
4. **Bias control**: count the sources, do not quote the loudest user ten times; note when
   a venue is company-owned or astroturfed; keep a `shortfall` row if quotas cannot be
   met, with the exclusion list. Never pad the registry from memory.
5. If there is no web access, this phase is `BLOCKED (no web)` — ask the user for saved
   pages, screenshots, or CSV exports with capture dates. Recalled "what users say" is a
   fabrication.

Emit:

```markdown
## Germaine — community capture
Items: a / 50 | Venues: b / 5 | Direct substitutes covered: n
Top complaint categories: ... | Shortfall: yes/no (exclusions)
Mapped to test cases: n | Mapped to risk hypotheses: n
```

---

## Phase 4 — Test matrix and plan

Load `references/TEST_MATRIX.md`, `references/E2E_METHODOLOGY.md` and
`references/BILLING_CORRECTNESS.md`.

For **each feature** in the catalogue, create test cases across all **applicable**
domains T01–T16:

T01 functional · T02 edge/invalid input · T03 integration/inter-feature · T04 auth &
authorization · T05 data integrity & persistence · T06 API contract · T07 error & recovery
· T08 responsiveness/visual · T09 accessibility · T10 performance/load · T11 security
probes · T12 billing correctness · T13 credits/quotas/limits/rate limits · T14 i18n &
localization · T15 plan/role gating & upgrade-downgrade · T16 concurrency & idempotency.

Mark non-applicable domains `N/A (reason)` — e.g. a static marketing page has no billing
domain. Use `templates/test-plan.md`; each case gets an id, feature id, domain, setup,
input/action, expected result, evidence required, and status `Planned`.

Every community complaint from Phase 3 maps to at least one test case or one explicitly
recorded risk hypothesis. Every high-risk feature (auth, payments, credits, deletion,
export, admin) gets at least one negative test and one stress test.

Emit the test plan totals: `features × domains → N cases (M N/A with reasons)`.

---

## Phase 5 — Serial end-to-end execution

For each feature, strictly in catalogue order, run this cycle and emit progress underneath
it. Do not start feature F+1 until F is complete.

1. **Announce**: `Testing <feature id> — <name>. <n>/<N> features.`
2. Verify the sandbox is isolated and authorization still holds.
3. Run the happy path, then every applicable domain in T01–T16 order, capturing evidence
   for each case: command + output, HTTP request/response, screenshot path, or recorded
   UI step. Mark the ledger case `Pass / Fail / Blocked (reason)`.
4. **Stress this feature alone**: burst/concurrency, oversized and malformed inputs,
   boundary values, rapid repeats, interrupted flows, and retry storms. Record expected
   vs actual. One feature, one stress pass, then move on.
5. Write every `Fail` as a candidate issue using `references/ISSUE_SCHEMA.md`. Do not fix
   anything in this phase — not even the obvious one-line fix.
6. Mark the feature `Tested (evidence)` or `Tested (partial — list gaps)` in the ledger
   and emit the progress table before continuing.

```markdown
## Germaine — feature testing progress (n/N)
| Feature | Domains applied | Cases pass/fail/blocked | Stress result | Candidate issues | Status |
|---|---|---:|---|---|---|
| F001 | T01,T02,... | 18/2/0 | Pass | QA-001 | Tested (evidence) |
```

If a case cannot be executed, mark `BLOCKED (reason)` and record the static evidence you
did obtain. Never convert `BLOCKED` into `Pass`.

---

## Phase 6 — Issue register and approval gate (hard stop)

Group every candidate into an issue. Deduplicate aggressively: one root cause in five
places is one issue with five locations. Use `references/ISSUE_SCHEMA.md` for the exact
fields, IDs (`QA-`, `BIL-`, `QA-NEW-` for later discoveries), severity rubric and status
lifecycle. Sort by severity, then exploitability/user impact, then ID.

Emit the full register table plus per-issue detail blocks and the summary:

```markdown
## Germaine — findings summary
Features tested: a / N | Cases: x pass / y fail / z blocked
Issues: N | Critical: a | High: b | Medium: c | Low: d
Billing/credit issues: e | Inter-feature issues: f | Responsive/a11y issues: g
Top 3 user-impact risks:
1. … 2. … 3. …
```

Then ask, in substance, and **wait**:

> "I completed the evidence-backed pass: N/N features tested, x cases passed, y failed,
> z blocked, and N issues are in the register above. Do you want me to (1) fix every
> issue, (2) fix only the issues you specify, or (3) stop here with the register as-is?
> I will not change any code until you choose."

If the answer is ambiguous, ask again. If (2), restate the approved subset explicitly and
record it verbatim in the ledger. Deferred issues stay `Open (deferred)` and are named in
the final report, never hidden.

---

## Phase 7 — Serial fix loop

Work the approved list strictly in register order. For each issue:

1. **Announce**: `Fixing <ID> (<severity>) — <title>. <n>/<N> approved issues.`
2. **Restate** the evidence and the intended fix in one or two sentences.
3. **Change only the files listed for that issue.** Minimal, idiomatic, reversible. No new
   dependency without explanation and a ledger entry.
4. **Re-run the exact failing probe** and record its output. Then run the regression check
   on adjacent code and the related domains in `references/TEST_MATRIX.md`.
5. Mark `Fixed & verified` only when both the original problem and any regression are
   resolved. Otherwise `Blocked` with the exact blocker, and ask the user.
6. Append the fix-log row (order, ID, files, probe, result, regression) and emit:

```markdown
## Germaine — fix progress (n/N)
| ID | Severity | Title | Status | Files changed | Probe result | Regression | Next |
|---|---|---|---|---|---|---|---|
| QA-001 | High | Credit double-spend on retry | Fixed & verified | api/charge.ts:41 | retry -> 1 debit | Pass | QA-002 |
```

Never mark a fix verified because the code looks correct. Never fix two issues in one
edit. If a fix breaks something, repair it before moving on.

---

## Phase 8 — Full re-test, stress and adversarial verification

1. Re-run **every** test case from Phase 4, not only the changed areas. Re-score all
   applicable T01–T16 domains. Any regression or new discovery is appended as
   `QA-NEW-…` / `BIL-NEW-…`, shown to the user, and fixed through the Phase 7 loop after
   approval (or immediately if the user pre-approved follow-ups in Phase 6).
2. Run the production-readiness gates from `references/BILLING_CORRECTNESS.md`: webhook
   idempotency and signature verification, replay protection, concurrent debit/double
   spend, negative/zero credit, refund and chargeback handling, trial expiry, server-side
   plan gating, quota reset boundaries, payment-failure and dunning paths, burst rate
   limits, and reconciliation of credits against charges.
3. Run the responsiveness matrix at every declared breakpoint, plus keyboard and screen-
   reader checks for changed UI.
4. **Adversarial verifier pass**: a second pass or sub-agent that does not trust the first
   one's ledger. It re-opens a sample of `file:line` claims, re-runs a sample of commands,
   checks that every feature in the Phase 0 denominator has a Phase 5 result, checks that
   every `Pass` has evidence, and tries to find an untested feature or an unverified fix.
   Its findings are appended as new issues and fixed through Phase 7.
5. Emit:

```markdown
## Germaine — final verification
| Metric | Before | After |
|---|---:|---:|
| Features tested | /N | /N |
| Test cases passed | /total | /total |
| Applicable domains scored | /16 | /16 |
| Open issues | N | 0 |
| Critical / High | a / b | 0 / 0 |
| Billing readiness gates passed | /total | /total |
| Files covered | /total | /total |
| Stress tests passed | — | /total |
| Verifier challenges resolved | — | /total |
```

Completion is allowed only when every applicable domain is scored, every feature has a
result, the register has zero open issues (or each residual risk is named and accepted by
the user), and the verifier found nothing unresolved.

---

## Phase 9 — Completion gate and report offer

Say the app work is complete only when Phase 8's numbers satisfy the criteria above. Then
**offer**, do not assume:

> "The assurance pass is complete: N/N features tested, 0 open issues, all applicable
> domains scored, billing readiness gates passed. Would you like a self-contained HTML
> report with navigable pages for the architecture, users, community evidence, test
> coverage, issue register, billing readiness and final verification?"

If yes, load `references/HTML_DESIGN_SPEC.md` and `references/HTML_REPORT_SPEC.md` before
writing any HTML, build one offline, self-contained file at
`<project>/.germaine/assurance-report.html`, and verify every nav link, every offline
constraint and every design rule item by item. If no, stop and summarize.

## Failure and edge cases

| Situation | Action |
|---|---|
| Authorization unclear | Phase 0 `BLOCKED`. Do not probe. Ask. |
| No sandbox for payments | `BLOCKED (no sandbox)` for T12/T13/T16; never use live credentials. |
| No web access | Community phase `BLOCKED`; ask for captured evidence. No recalled quotes. |
| No browser/UI automation | Mark visual/responsive cases `static only`; never claim dynamic proof. |
| Case cannot be executed | `BLOCKED (reason)` with static evidence; never `Pass`. |
| Ledger interrupted | Resume from ledger; verify current files match recorded state. |
| Fix cannot be completed | `Blocked` with exact blocker; ask the user. Do not silently skip. |
| Huge codebase | Chunk files; keep the coverage ledger; never skip a file to save time. |
| Scope amended by user | List excluded features in the ledger and in the final report. |
| Weak model executing this skill | Follow phases literally, emit every table, never skip a gate. The tables are the guardrails. |

## Anti-patterns (instant violations)

- "Looks fine", "probably works", "likely secure" without evidence.
- A feature tested but not recorded in the ledger, or a feature denominator that shrinks.
- Fixing before the Phase 6 approval, or fixing two issues in one edit.
- Marking a fix verified without re-running the failing probe.
- Treating a community complaint as an approved requirement.
- Batching features in Phase 5 or skipping the stress pass.
- Skipping the adversarial verifier or marking its challenges resolved without proof.
- Generating the HTML report before completion, or using external CSS/JS/fonts/CDNs in it.
- Reporting completion while any case is unchecked, any `N/A` lacks a reason, or any
  `BLOCKED` is hidden.
