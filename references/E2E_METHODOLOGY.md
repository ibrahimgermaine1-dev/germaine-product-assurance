# End-to-end execution methodology

This file governs Phase 5. Its purpose is to make serial, evidence-backed testing the
path of least resistance.

## 1. The serial loop (per feature)

For each feature `F` in catalogue order, run exactly this sequence and emit the progress
block before starting `F+1`:

```
announce F
  -> confirm sandbox + authorization
  -> T01 happy path
  -> T02 edge/invalid
  -> T03 integration/inter-feature
  -> T04 auth/authz
  -> T05 data integrity
  -> T06 API contract
  -> T07 error/recovery
  -> T08 responsive/visual
  -> T09 accessibility
  -> T10 performance/load
  -> T11 security probes
  -> T12 billing correctness        (or N/A with reason)
  -> T13 credits/quotas/rate limits (or N/A with reason)
  -> T14 i18n                       (or N/A with reason)
  -> T15 plan/role gating           (or N/A with reason)
  -> T16 concurrency/idempotency
  -> STRESS PASS for F alone
  -> write candidate issues (no fixes)
  -> mark ledger + emit progress table
```

Never interleave two features to "save time". A feature is not done until its stress pass
and ledger row are complete.

## 2. Evidence capture — what counts

| Evidence type | Valid example | Not valid |
|---|---|---|
| Command output | command string + full stdout/stderr + exit code | "I ran the tests, they passed" |
| HTTP exchange | method, URL, status, relevant headers, request/response body (redacted) | "the endpoint works" |
| UI step record | numbered actions + observed result + screenshot path | "I clicked around" |
| Screenshot | path to a saved file at a named breakpoint/state | "looks fine on mobile" |
| Static proof | `file:line` showing the branch/config | "the code probably does this" |
| Captured quote | verbatim text + URL + retrieval date | "users usually complain about…" |

Redact secrets, tokens, customer identifiers, and real user data in all evidence you
persist. The original value is never reproduced in the ledger, register, or report.

## 3. Negative and stress testing

A feature without a negative test is untested. For each feature construct:

- the **failing input** that should be rejected;
- the **forbidden actor** that should be denied;
- the **broken dependency** that should degrade gracefully;
- the **boundary value** at and just past the documented limit;
- the **repeat** that should be idempotent;
- the **interruption** mid-flow (reload, network drop, cancel, refresh token expiry);
- the **burst** of concurrent or rapid requests sized to the feature's real risk.

Record expected vs actual for each. A probe that cannot be run is `BLOCKED (reason)`, not
a pass. A probe that reveals a bug becomes a candidate issue *after* the feature's pass is
complete — do not fix it mid-feature.

## 4. Determinism and flaky results

- Repeat any flaky case 3 times and record all three outcomes; classify as `FAIL (flaky)`
  if behaviour is inconsistent, never as `Pass`.
- Prefer fixed clocks, seeded data, and deterministic test fixtures over live randomness.
- If a third party is required and unavailable, mark the dependent cases `BLOCKED` and
  state which static evidence was used instead.
- Never lower a verdict to make the table green.

## 5. Environment safety

- Confirm the target is a sandbox/test environment before any mutating action.
- Payments: test mode / test cards / sandbox project only.
- Emails/SMS/webhooks: use captured test sinks or local receivers; never real customers.
- Data: synthetic or anonymized fixtures only.
- Destructive actions (delete, reset, revoke): perform only on test data, and confirm what
  is being deleted before doing it.
- If the user asks for live production testing, restate the risk and get explicit,
  recorded authorization — or refuse and use a sandbox.

## 6. Capability fallbacks

- **No shell**: use the app's own UI and visible outputs as evidence; record UI steps.
- **No browser automation**: manual steps with screenshots, or `static only` with explicit
  limitation — never claim dynamic proof.
- **No network**: test local behaviour; mark external cases `BLOCKED (no network)`.
- **Small context**: finish one feature, persist the ledger, continue in the next turn.
  Do not compress away evidence to save tokens.
- **No file writes**: emit ledger updates in fenced blocks with filenames for the user to
  save, and continue from the last emitted state.

See `references/PORTABILITY.md` for the full capability matrix.

## 7. Exit condition for Phase 5

Every feature in the Phase 0 denominator has a ledger row stating
`Tested (evidence)`, `Tested (partial — gaps listed)`, or `BLOCKED (reason)`. The sum of
cases equals the Phase 4 plan plus any added during testing, with every `N/A` carrying a
reason. Candidate issues are written but none are fixed.
