# Testing domains T01–T16

Every feature in the Phase 0 catalogue is tested against every **applicable** domain below.
A domain is skipped only with `N/A (reason)` recorded in the ledger. Each case must end in
`Pass`, `Fail`, or `BLOCKED (reason)` with evidence. Descriptions are checks to perform,
not assumptions about the app.

Shared rules:
- Use sandbox/test data. No real customer records, no live payment credentials.
- One feature at a time. Run its domains in order, then its stress pass, then move on.
- For every `Fail`, construct the minimal reproducer before writing the issue.
- For every `Pass`, keep the command output, HTTP exchange, screenshot path, or recorded
  UI steps. A check without evidence is unchecked.

---

### T01 — Functional correctness

1. Primary happy path completes with the documented result and side effects.
2. Each documented sub-action of the feature works independently and in sequence.
3. Output matches the specification: content, format, order, totals, units.
4. Result is visible to the right actor and not to others.
5. Repeated identical calls produce identical outcomes (except where time/state matters).
6. Feature works from its real entry point, not only from a test harness or deep link.
7. All plan/role variants that should reach the feature behave as documented.
8. Accessibility of state after success (focus, announcement, updated view).
9. Undo/cancel/rollback works where the UI promises it.
10. Feature survives a page reload mid-flow where resumability is claimed.

Pass condition: every documented behaviour observed with evidence; no silent no-ops.

### T02 — Edge and invalid input

1. Empty, whitespace-only, null, and missing required fields.
2. Overlong strings, max-length boundaries, unicode/emoji, RTL text, zero-width chars.
3. Numeric boundaries: zero, negative, max, overflow, scientific notation, `NaN`/`Infinity`.
4. Malformed dates/timezones, DST boundaries, leap day, far past/future timestamps.
5. Duplicate submissions and duplicate identifiers.
6. Special characters in names, paths, filenames, and search queries.
7. File uploads: wrong type, empty file, oversized file, corrupt file, double extension.
8. URL/redirect parameters: external hosts, scheme tricks, encoded payloads.
9. Very large lists (empty, 1, 1000, 10000 items) in every view of the feature.
10. Inputs that are valid for one plan but invalid for another.

Pass condition: invalid input is rejected safely with a clear message, or handled
correctly; no crash, no corrupt state, no unhandled exception in logs.

### T03 — Integration and inter-feature

1. Feature's output is correctly consumed by the next feature in the real workflow.
2. State created here is visible where other features read it (caches included).
3. Changes made in another feature do not leave stale state here.
4. Notifications, emails, webhooks, and jobs triggered by the feature actually fire once.
5. Shared counters (credits, quotas, usage) stay consistent across both features.
6. Deleting/upgrading/exporting in one feature updates dependent features.
7. Two features that share a resource do not corrupt each other under normal use.
8. Feature behaves correctly after another feature's onboarding is skipped or failed.
9. Cross-surface consistency: web ↔ mobile ↔ API ↔ email show the same truth.
10. Ordering effects: A-then-B versus B-then-A produce the intended result.

Pass condition: no stale, orphaned, duplicated, or contradictory state across features.

### T04 — Authentication and authorization

1. Unauthenticated access to the feature is denied or behaves as documented.
2. A different user's resource is not accessible (direct id, API call, export, deep link).
3. Role/permission checks are server-side, not only hidden UI.
4. Session expiry mid-flow is handled without data loss or privilege carry-over.
5. Token/session invalidation takes effect immediately across surfaces.
6. Privilege change (role/plan) is reflected on the next request, not after re-login only.
7. Admin/impersonation flows are audited and cannot silently escalate.
8. Public/shared links expose exactly the documented fields.
9. Login with multiple accounts in one browser does not mix state.
10. Logout leaves no cached sensitive data in client storage.

Pass condition: every unauthorized attempt is denied by the server and evidenced.

### T05 — Data integrity and persistence

1. Written data is persisted and survives reload, restart, and redeploy of the test env.
2. Transactions are atomic: a failed step leaves no partial record.
3. Unique constraints and foreign keys hold under duplicate and concurrent attempts.
4. Timestamps are stored in a consistent timezone and displayed correctly.
5. Deletes are complete or soft-deleted as documented; no orphan children.
6. Exports/imports round-trip without loss or type coercion.
7. Updates do not clobber fields changed concurrently by another actor.
8. Pagination/sorting is stable across repeated reads.
9. Audit fields (created/updated by whom) are correct where present.
10. Sensitive data is stored with the documented protection (encryption/hashing/redaction).

Pass condition: state before and after matches exactly; no orphaned or partial records.

### T06 — API contract

1. Request and response shapes match the documented schema, including optional fields.
2. Status codes are correct for success, validation failure, auth failure, and not-found.
3. Error bodies are stable and do not leak internals, stack traces, or secrets.
4. Pagination, filtering, sorting, and include/expand parameters behave as documented.
5. Versioning/compatibility: old client calls still behave as documented or fail clearly.
6. Idempotency keys/behaviour are respected where the API claims support.
7. Content types, encodings, and character sets are correct.
8. Rate-limit and quota headers are present and accurate where documented.
9. Unknown/extra fields are handled consistently (reject or ignore, never crash).
10. Timestamps and money amounts use documented formats and precision.

Pass condition: captured request/response pairs match the contract with no surprises.

### T07 — Error and recovery

1. Each documented error state is reachable and produces the documented message.
2. User can recover without losing work: retry, back, edit, or cancel.
3. Network failure mid-request does not create a half-completed resource.
4. Third-party outage produces a clear state, not a blank screen or infinite spinner.
5. Error messages explain what happened and the next action, without blame or jargon.
6. Retries are bounded; no infinite loops or duplicate side effects.
7. Timeout handling is explicit and leaves the system in a known state.
8. Global error boundary/fallback UI appears instead of a blank page.
9. Error telemetry fires with enough context to debug, without sensitive payloads.
10. Recovery path returns the user to the correct prior context.

Pass condition: every error is observable, explainable, and recoverable with evidence.

### T08 — Responsiveness and visual

1. Layout at every declared breakpoint (mobile, tablet, desktop, wide) has no overflow.
2. Long content, long names, and empty states do not break layout.
3. Text is readable: contrast, minimum sizes, no clipping or truncation of meaning.
4. Interactive targets are reachable and correctly sized on touch.
5. Images, icons, and media load with correct aspect ratio and alt text.
6. Dark/light mode, if supported, is consistent across the feature.
7. Zoom to 200% and browser font-size override do not hide controls.
8. Landscape/portrait rotation preserves state.
9. Loading, empty, partial, and error states are all visually distinct.
10. No horizontal scroll caused by the feature at any tested width.

Pass condition: screenshot paths recorded for each breakpoint and each state.

### T09 — Accessibility

1. Keyboard-only navigation reaches and operates every control in logical order.
2. Focus is visible, trapped in dialogs, and returned to the trigger on close.
3. Screen-reader labels/names describe purpose and state for every control.
4. Form errors are announced and associated with their fields.
5. Headings form a logical outline; landmarks are present.
6. Color is not the only carrier of meaning.
7. Motion respects reduced-motion settings.
8. Time limits can be extended or disabled where present.
9. Captions/transcripts for any media.
10. Automated checker run (if available) with findings triaged, not ignored.

Pass condition: keyboard and screen-reader paths verified with recorded steps/output.

### T10 — Performance and load

1. Cold and warm load times for the feature meet any documented target.
2. Large dataset rendering (100 / 1 000 / 10 000 records) stays usable.
3. No unnecessary re-renders, refetches, or N+1 queries on the feature path.
4. Payload sizes are reasonable; large assets are compressed and cached.
5. Under concurrent users (simulated), latency and error rate stay acceptable.
6. Background work does not block the interactive path.
7. Memory does not grow unbounded during repeated use.
8. Slow network (throttled) degrades gracefully with progress feedback.
9. Database queries on the feature path use indexes where expected.
10. Performance comparisons are before/after numbers, never adjectives.

Pass condition: measured numbers recorded with the command/tool and environment.

### T11 — Security probes (authorized targets only)

1. Injection inputs in every field and parameter (SQL, NoSQL, template, command, path).
2. XSS payloads in every rendered field and in stored data later rendered elsewhere.
3. CSRF on every state-changing request; origin/referer and token checks.
4. Upload bypass: disallowed types, polyglots, path traversal in filenames.
5. Open redirect and unsafe URL parameters.
6. Sensitive data in logs, error messages, URLs, or client storage.
7. Secrets and keys absent from client bundles and public repos.
8. Dependency vulnerabilities relevant to the feature's packages.
9. Mass-assignment / unexpected fields accepted by handlers.
10. SSRF via user-supplied URLs/fetch endpoints where relevant.

Pass condition: every probe blocked or safely handled with evidence; redact any real secret.

### T12 — Billing correctness

Load `references/BILLING_CORRECTNESS.md` for the full probe list. At minimum:

1. Correct amount, currency, tax, and line items shown before purchase.
2. Price and entitlement come from the server, not the client or DOM.
3. Webhook signature verified; replayed and forged events rejected.
4. Duplicate webhook delivery does not double-credit, double-charge, or double-notify.
5. Payment failure leaves no entitlement and no orphaned invoice.
6. Refund/cancellation revokes entitlement across every surface.
7. Trial → paid, upgrade, downgrade, and cancellation transitions are correct.
8. Invoice/receipt is generated and accessible to the right user only.
9. Test-mode confirmation recorded; no live credentials used.
10. Money arithmetic uses integer minor units or a decimal type, not binary floats.

Pass condition: every payment path exercised in sandbox with request/response evidence.

### T13 — Credits, quotas, limits and rate limits

1. Credit balance cannot go negative under any sequence of operations.
2. Concurrent requests cannot spend the same credit twice.
3. Reserve/commit/release semantics hold when a job fails or is cancelled.
4. Credit expiry, top-up, and refund follow the documented rules.
5. Quota resets at the documented boundary and timezone; no double reset or missed reset.
6. Usage counters reconcile with charges and with what the user sees.
7. Rate limits trigger at the documented threshold with correct `Retry-After`.
8. Burst behaviour is bounded; no unbounded queue or memory growth.
9. Limit errors are clear and tell the user when/what can change.
10. Enforcement is server-side; client display is not the enforcement point.

Pass condition: invariant probes pass and the ledger records expected vs actual counters.

### T14 — Internationalization and localization

1. UI strings come from locale resources; no hardcoded user-facing text where i18n exists.
2. Date, time, number, and currency formats respect the selected locale.
3. RTL layout works where RTL is supported.
4. Pluralization and placeholders are correct for at least one non-English locale.
5. Fallback locale behaves as documented for missing keys.
6. Language switch applies without losing state where claimed.
7. Error messages are localized as well as success messages.
8. Encodings handle non-Latin scripts end to end (input, storage, display, export).

Pass condition: at least one non-default locale exercised with evidence.

### T15 — Plan, role and gating

1. Every entitlement bullet on every plan page maps to a server-side enforcement point.
2. Free/trial/paid users see the documented difference in capability, not just styling.
3. Upgrade takes effect immediately; downgrade revokes at the documented time.
4. Gated features show a clear reason and an actionable upgrade path.
5. No paid feature is reachable by manipulating client state, IDs, or API params.
6. Seat/user limits are enforced server-side.
7. Billing status (past_due, cancelled) affects access as documented.
8. Feature flags do not accidentally bypass plan gates.
9. Admin overrides are logged and bounded.
10. Plan evidence matches what the user actually pays (no phantom benefits).

Pass condition: each plan bullet verified from both allowed and denied perspectives.

### T16 — Concurrency and idempotency

1. Two simultaneous submits of the same action produce one result.
2. Simultaneous edits by two actors resolve deterministically (last-write or conflict).
3. Simultaneous credit spends do not overspend.
4. Retrying a request with the same idempotency key returns the original result.
5. Queued jobs are not duplicated when workers restart.
6. Webhook storms do not create duplicate records or notifications.
7. Lock/lease expiry is handled without leaving stuck state.
8. Read-modify-write on shared counters uses atomic operations.
9. Race between upgrade and spend produces a defined, fair outcome.
10. No deadlocks or timeouts under the tested concurrency level.

Pass condition: counts and final state are exactly once, with command evidence.

---

## Domain applicability guidance

| App type | Usually N/A | Always required |
|---|---|---|
| Static marketing site | T12, T13, T15, T16 | T01, T02, T08, T09, T10, T11 |
| Internal API only | T08, T09 | T01–T07, T10, T11, T16 |
| SaaS with credits | — | all, especially T12, T13, T15, T16 |
| Mobile app | T08 desktop breakpoints adapted | T01–T07, T09, T11–T16 |

`N/A` must always state why. "Boring app" is not a reason.
