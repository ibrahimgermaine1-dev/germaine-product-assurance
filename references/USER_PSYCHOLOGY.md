# Users, jobs and psychology — evidence rules

This phase builds a model of who uses the app and what they expect. It is deliberately
conservative: an unsupported persona is worse than no persona, because it silently becomes
"requirements" later.

## 1. Evidence sources, in priority order

1. **Product copy the user actually sees**: landing page, onboarding, empty states, error
   messages, tooltips, pricing page, emails. These are explicit promises.
2. **Code that encodes a user assumption**: defaults, limits, validation messages,
   timeouts, retry behaviour, plan gates, deletion confirmations.
3. **Support surface**: FAQ, help centre, known-issues, changelog, status page.
4. **Observed community evidence** from Phase 3 (workarounds, mental models, complaints).
5. **User-supplied business inputs** (interviews, analytics, support tickets).

Anything else is `HYPOTHESIS` and is labelled as such everywhere it appears.

## 2. Model each segment with these fields

| Field | Content |
|---|---|
| Segment id | `U01`, `U02`, … |
| Who they are | Role/context, expertise level, frequency of use |
| Job to be done | The progress they are trying to make, in their words where available |
| Trigger | What makes them open the app right now |
| Mental model | What they believe the app does and how (including wrong beliefs) |
| Success criterion | What they consider "it worked" |
| Stated vs observed | Marketing claim vs what product/community evidence shows |
| Expectation created | What the UI/promise leads them to assume |
| Reality in code | What actually happens, with `file:line` |
| Mismatch | The gap, with severity and a linked test case id |
| Frustration triggers | Latency, surprise charges, lost work, confusing limits, dead ends |
| Evidence | Source path/URL + date, or `HYPOTHESIS (why)` |

## 3. The expectation ladder

For every feature, walk these four rungs and record where the product breaks them:

1. **Notice** — can the user tell the feature exists and what it is for?
2. **Predict** — can the user predict what will happen before they act (cost, time,
   reversibility, who sees the result)?
3. **Control** — can the user undo, cancel, adjust, or export?
4. **Trust** — does the system behave consistently, explain itself, and recover from
   failure without losing user work?

A feature that fails *Predict* on a paid action is a billing finding, not just a UX nit.
A feature that fails *Control* on deletion or spend is a severity-raiser.

## 4. Frustration taxonomy (use these categories, do not invent new ones)

- **Surprise** — cost, limit, or side effect the user did not expect.
- **Loss** — work, data, or money disappears without confirmation or recovery.
- **Friction** — extra steps, unclear labels, dead ends, repeated input.
- **Wait** — unexplained latency, silent queueing, no progress feedback.
- **Distrust** — inconsistent state, unexplained errors, unclear who can see what.
- **Blocked** — a legitimate use case is impossible or gated without explanation.

Map each category to at least one test case id in Phase 4. This is how psychology becomes
verifiable behaviour instead of speculation.

## 5. Bias controls

- Do not write a persona for every demographic; write segments that differ in **jobs,
  permissions, and expectations**.
- Do not treat the loudest community user as representative — Phase 3 enforces source
  diversity and dedupe.
- Do not assume the user is technical. If the code implies deep expertise, say so with
  evidence; otherwise mark the assumption `HYPOTHESIS`.
- Contradictions between stated and observed audience are recorded as findings, not
  smoothed over.
- Never promote a `HYPOTHESIS` to fact because it appeared in two summaries. Only new
  evidence can do that.

## 6. Phase 2 output

Emit the segment table, the expectation-mismatch table (with linked test case ids), and a
one-line coverage statement: `Segments: n | Evidence-backed: n | Hypotheses: n |
Features mapped to expectations: a / total`.
