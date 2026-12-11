# Community research protocol

Goal: discover how people *actually* use the app and its category, and what they actually
complain about. The output is captured evidence, never remembered sentiment.

## 1. Capture quota (hard)

- At least **50 evidence items** from at least **5 distinct venues**.
- At least **15 items** must concern the product's own features (not generic market gripes).
- At least **5 items** must describe a workaround or an unanticipated use.
- If the quota cannot be met, emit `FAIL (shortfall)` with the true count and an exclusion
  list. Never pad with invented quotes, paraphrases, or "users commonly say…".

## 2. Venues to search

Direct product venues first: official forum/Discord public channels, GitHub
issues/discussions, app-store and extension-store reviews, Trustpilot/G2/Capterra, support
forums, Stack Overflow, Reddit, Hacker News, and competitor communities for the same job.

Search strings: exact product name; product name + `alternative`, `review`, `complaint`,
`doesn't work`, `workaround`, `limits`, `pricing`, `refund`; category name + the jobs from
Phase 2; names of the top competitors found in Phase 2/3. Vary phrasing; do not stop at the
first page of results.

## 3. Capture schema — one row per item

Use `templates/community-registry.csv`:

| Field | Rule |
|---|---|
| `id` | `C001`, `C002`, … |
| `venue` | Concrete site/community name |
| `url` | Full permalink to the post/review/issue |
| `retrieved_at` | Date (and time if available) of capture this session |
| `quote` | **Verbatim** snippet, short enough to be exact; no paraphrase |
| `author_context` | e.g. "free user", "self-hosted", anonymous — no real identity |
| `product` | This product or a named competitor |
| `feature` | Feature id from Phase 1 if it maps, else the feature phrase used |
| `category` | One of the eight categories below |
| `sentiment` | positive / negative / mixed / neutral |
| `maps_to` | Test case id, risk hypothesis id, or `none (with reason)` |

## 4. The eight complaint categories (closed set)

1. `BUG` — reported malfunction.
2. `EXPECTATION_MISMATCH` — product did something the user reasonably did not expect.
3. `UNSUPPORTED_USE` — a legitimate job the product cannot do.
4. `COMPETITOR_GAP` — a capability users get elsewhere.
5. `PRICING_VALUE` — cost, limits, credits, refunds, trial, value objection.
6. `TRUST_PRIVACY` — data handling, permissions, opaque behaviour.
7. `WORKAROUND` — how users cope with a gap (high-value signal).
8. `NOISE` — off-topic, spam, or unverifiable. State the reason; keep the row for honesty.

A complaint may carry one primary category and one secondary. Do not create new categories
to make a point.

## 5. Integrity rules

- Verbatim means verbatim. If you cannot copy the exact words, do not include the item.
- Record the retrieval date; a quote without a date is `BLOCKED`, not evidence.
- Dedupe by **claim**: ten users reporting the same bug is one claim with ten supporting
  items, not ten requirements.
- Note when a venue is company-owned, moderated, or likely astroturfed; count it but flag
  it.
- If a page is blocked or dead, record it as `BLOCKED (url, reason)` — never substitute a
  remembered price or complaint.
- Redact personal identifiers, emails, tokens, and customer data from quotes you publish.
- A complaint is a **test case or a risk hypothesis**, not an approved feature request.
  Phase 6 approval is the only way it becomes work.

## 6. Synthesis output

Produce two maps before leaving this phase:

1. **Expected-use map**: feature → what users try to do with it → workarounds found →
   implications for test cases.
2. **Complaint map**: category → count → representative verbatim quote + URL + date →
   mapped test case or risk hypothesis.

Emit the summary table required by SKILL.md Phase 3, including the shortfall and the count
of items that mapped to test cases. Unmapped items must have a stated reason.
