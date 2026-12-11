# Billing, credits and limits — production-readiness probes

This file governs the T12/T13/T15/T16 portions of Phase 5 and the Phase 8 gates. It tests
**correctness**, not profitability (profitability belongs to the monetization skill).
Every probe runs in sandbox/test mode with recorded request/response evidence.

## Invariants (must hold under every sequence)

1. Money is represented in integer minor units or a decimal type — never binary floats.
2. A credit balance never goes below zero.
3. A unit of value is consumed at most once, even under retry, replay, or concurrency.
4. Entitlement is derived server-side from a verified billing state, never from client
   claims, DOM values, URL params, or cached UI.
5. Every state transition is observable, auditable, and reversible only through a
   documented path.
6. What the user sees (balance, price, plan, quota) matches the server's source of truth.

## Probe list

### B01 — Pricing and checkout display
- Correct amount, currency, tax, discounts, and line items before confirmation.
- Price shown to the user equals the amount the server intends to charge.
- Trial terms, renewal date, and cancellation terms are stated before purchase.
- Checkout cannot be manipulated by editing client state, hidden fields, or API params.

### B02 — Webhook integrity and idempotency
- Signature verification with the provider's documented algorithm; forged events rejected.
- Replayed event (same id) is acknowledged but does not re-apply side effects.
- Duplicate delivery out of order does not corrupt state.
- Unknown event types are handled safely and logged, not crashed on.
- Events for another tenant/user are not applied to the local account.
- Clock skew in event timestamps cannot grant or revoke early.

### B03 — Payment outcomes
- Successful payment grants exactly the documented entitlement.
- Declined payment grants nothing and leaves no orphaned invoice or pending entitlement.
- 3DS/async confirmation pending state is handled and resolves correctly.
- Dispute/chargeback reverses entitlement and records the event.
- Refund returns credit/money per the documented rule and revokes what was purchased.
- Partial refund, over-refund, and refund of already-refunded item are rejected safely.

### B04 — Subscription lifecycle
- Trial → active → past_due → cancelled → expired transitions each behave as documented.
- Dunning/retry schedule produces the documented number of attempts and final state.
- Upgrade takes effect immediately with correct proration.
- Downgrade takes effect at the documented boundary and revokes at that time.
- Cancellation access-until date is respected on every surface.
- Reactivation does not duplicate charges or credits.
- Plan changes during an active usage period do not double-bill or double-spend credits.

### B05 — Credits/coins ledger
- Every debit has a matching reason, actor, timestamp, and balance before/after.
- Concurrent debits of the last credit: exactly one succeeds.
- Reserve → commit → release works; failed jobs release the reservation.
- Top-up increases the balance exactly once, including on webhook retry.
- Expiry applies only to the eligible credits, at the documented timezone and boundary.
- Refund/clawback cannot drive the balance negative and is audited.
- Ledger reconciles with provider charges and with the UI-visible balance.
- Breakage/unused credits are handled per the documented rule, never silently dropped.

### B06 — Quotas and usage limits
- Limit checked server-side on the action, not only displayed in the UI.
- Reset happens at the documented instant and timezone, once, not on every request.
- Usage counters include retries and failed jobs per the documented rule.
- Approaching/at/over limit states are clear and tell the user what changes.
- Different plans' limits do not bleed into each other.
- Quota state survives reload, restart, and cache eviction.

### B07 — Rate limits and abuse
- Limits trigger at the documented threshold with correct `Retry-After` and status.
- Burst allowance behaves as documented and does not become an unlimited window.
- Per-user, per-IP, and per-key limits are applied where documented.
- Limited requests consume no credits/billable units unless explicitly documented.
- Retry storms do not amplify cost or create duplicate side effects.
- Legitimate high-volume users can still make progress (no permanent lockout without a
  documented recovery path).

### B08 — Entitlement and gating
- Each plan bullet maps to a server-side check; verify from an allowed and a denied account.
- Paid features cannot be reached via direct object ids, API params, stale tokens, or
  feature-flag manipulation.
- Seat/user limits enforced server-side.
- Past-due/cancelled states affect access exactly as documented.
- Admin overrides are logged, bounded, and time-limited where applicable.

### B09 — Observability and reconciliation
- Payment and credit events emit structured logs with correlation ids, without PII or
  secrets.
- A reconciliation report can be produced: charges ↔ invoices ↔ ledger ↔ entitlement.
- Alerts exist for negative balance, orphaned payment, duplicated webhook, and failed
  reconciliation.
- Test-mode and live-mode events are clearly distinguishable in logs and dashboards.

### B10 — Phase 8 production-readiness gate

The app passes only when:
- every B01–B09 probe applicable to the plan/feature set has evidence and is `Pass`;
- there are zero open billing/credit issues, or each is named and accepted by the user;
- no live credentials or real customer data were used at any point;
- reconciliation matches on the tested fixtures.

Never report this gate as passed from code inspection alone. A billing bug is a
user-impact bug with money attached; severity is at least High unless you can prove
otherwise with evidence.
