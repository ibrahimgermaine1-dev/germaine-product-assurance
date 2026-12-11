# HTML report specification

The report is a **review surface**, not a slide deck. It must be readable offline, from
disk, with no network calls. Load `references/HTML_DESIGN_SPEC.md` before writing any HTML
and apply it item by item; do not substitute generic design advice.

## Mandatory constraints

- One self-contained `.html` file at `<project>/.germaine/assurance-report.html`.
- Inline CSS and inline vanilla JS only. No external fonts, CDNs, images, libraries, or
  network calls. It must open from disk offline.
- Hash routes with a sidebar, breadcrumbs, previous/next links, and a working deep link on
  load. Every detail gets its own addressable section — no single scrolling wall.
- Cross-links from the register to issue detail and back, from features to test cases,
  from community items to the test case or hypothesis they mapped to.
- Redact secrets, tokens, customer identifiers, and real user data everywhere.
- Do not generate the report before Phase 9 completion; do not claim completion because
  the report exists.

## Pages and routes

| Route | Content |
|---|---|
| `#/overview` | Scope, authorization, verdict, headline numbers, before/after table |
| `#/architecture` | Components, request lifecycle, trust boundaries, state machines, data flows |
| `#/files` | Collapsible file tree with coverage status and UNREAD reasons |
| `#/features` | Feature census with entry points, plans, cost drivers, test status |
| `#/users` | Segments, jobs, expectation ladder, expectation-mismatch table, evidence labels |
| `#/community` | Venues, quota, complaint categories, verbatim quotes with URLs and dates, expected-use and complaint maps, shortfall |
| `#/tests` | Test plan and results by feature and domain T01–T16, coverage matrix |
| `#/issues` | Issue register, sortable/filterable by severity, domain, status |
| `#/issues/QA-001` | One page per issue: evidence, impact, failure scenario, fix record, before/after |
| `#/billing` | B01–B09 probe results, invariants, reconciliation, production-readiness gate |
| `#/verification` | Final verification table, stress results, adversarial verifier challenges and resolutions, residual risks accepted by the user |

Add subpages for any section that would otherwise dump more than a screen of text into a
parent route. Each subpage must be reachable from its parent and from the breadcrumbs.

## Components worth building

- Coverage bars for features, files, domains, and cases — with the denominator visible.
- Before/after tables whose numbers come from `scripts/coverage.py` and the ledger, not
  from prose.
- Evidence drawers showing command + output, request/response, or screenshot path.
- Status chips using the canonical statuses: `Pass`, `Fail`, `BLOCKED`, `N/A`, `Open`,
  `Fixed & verified`, `Deferred`.
- A residual-risk panel that names every accepted risk — never an empty silent section.

## Verification before saying done

Emit a design/structure verification table that checks, item by item:

1. Every nav link resolves to an existing section id.
2. Every issue detail route exists and is linked from the register and back.
3. Every feature in the Phase 0 denominator appears on `#/features` and `#/tests`.
4. No external CSS, JS, font, image, or URL calls; file opens offline.
5. No unreplaced secrets, tokens, PII, or customer identifiers.
6. Type scale, spacing grid, contrast, surfaces, interaction states, hierarchy,
   responsive/mobile, accessibility, composition and motion rules from
   `HTML_DESIGN_SPEC.md` each have a checked row.
7. Headline numbers match `scripts/coverage.py` output exactly.

Only when every row is checked is the report complete.
