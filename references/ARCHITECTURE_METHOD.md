# Architecture comprehension method

This file tells the agent *how* to build the Phase 1 model. It is a reading protocol, not
a template for architectural opinions. Every statement in the model must be traceable to
a file and line (or to a documented full-tree search).

## 1. Reading rules

- **Bounded chunks**: read files in 200–400 line chunks. Mark each chunk in the ledger with
  file, line range and "done". Never claim a file was read if only a grep preview was seen.
- **Grep is a pointer, never proof**: after a grep hit, open the file and read the enclosing
  function/class and its callers. A grep miss does not replace reading a small file whole.
- **Follow configuration**: env files and examples, CI/CD, Dockerfiles, infra manifests,
  reverse-proxy config, build configs, dependency manifests and lockfiles, route tables,
  middleware order, migration files, feature flags, manifests (`AndroidManifest.xml`,
  `Info.plist`), and git history when it explains a current decision.
- **Binary/generated/locked files**: mark `UNREAD (reason)` and name the alternative
  evidence (e.g. generated schema source, lockfile, build output). Never guess content.
- **Unfamiliar files are user work**: investigate before overwriting, never delete to
  simplify a model.

## 2. What to extract

### Components and boundaries
List each component with: id, responsibility, entry point, language/framework, inputs,
outputs, state it owns, and the boundary it crosses (process, network, trust, tenant,
plan). Note who may call it: public, authenticated user, admin, internal service, job.

### Request lifecycle
Trace one representative request end to end: DNS/edge → proxy → auth/middleware → router
→ handler → service → data store → third party → response → client render. Record where
context is enriched (session, tenant, entitlements) and where it can be lost.

### Data model and flows
For every input — form field, URL/query parameter, header, cookie, file upload, webhook,
deep link, message/queue item, clipboard, intent, third-party callback — follow it to every
sink: DB query/ORM, DOM/HTML, shell/process, file path, redirect/URL, payment call, email
or SMS, log, cache key, third-party request. Record `source → transform → sink` with
`file:line` at each hop. Flag inputs that cross a trust boundary without validation.

### State machines
Record states, transitions, triggers, and the code location of each transition for:
- signup, verification, password reset, account deletion;
- subscription: trial → active → past_due → cancelled → expired, plus upgrade/downgrade;
- credits/coins: earn, burn, reserve, expire, refund, clawback, reconcile;
- background jobs: queued → running → retry → succeeded/dead-lettered;
- uploads/exports: created → processing → available → failed.
For each machine, note the failure path and whether it is idempotent.

### Dependencies and integrations
List every third-party (auth, payments, email, SMS, AI/model APIs, storage, search, maps,
analytics, support, CDN), what credential it uses, where the credential lives, what
happens when it is down, and whether calls are retried. Flag client-trusted values that
should be server-authoritative (price, plan, credit balance, feature entitlement).

### Deployment and runtime
Entrypoints, build steps, environment variables, secrets flow, worker processes, cron
jobs, queues, caching layers, databases, file storage, regions, and what runs in production
versus development. Record the health check and the observability surface (logs, metrics,
traces, alerts).

## 3. Outputs required from Phase 1

1. **Architecture model** — the sections above, each claim with `file:line`.
2. **Feature catalogue** — completed `templates/feature-catalogue.md`: every feature, entry
   point, trigger, call chain, data touched, plan/role reach, cost driver, state machine.
3. **Data-flow list** — every source→sink path with line references.
4. **Trust-boundary map** — public/authenticated/admin/internal/service, with the boundary
   checks that exist today.
5. **Coverage statement** — files a/total, lines n, UNREAD list with reasons, features
   a/total, flows a/total, state machines a/total.

## 4. Evidence format

Use the exact verdict language required by the protocol:

- `PASS` — verified by a concrete observation; cite `file:line`.
- `FAIL` — a concrete gap; cite `file:line` and record it as a candidate issue.
- `BLOCKED (reason)` — could not verify; name the missing access or capability.
- `N/A (reason)` — genuinely does not apply; state why.

Never write "probably", "likely", "seems", or "appears" in the model.

## 5. Common mistakes that invalidate the model

- Describing the framework's documented behaviour instead of the app's actual code.
- Listing a feature from the marketing page without confirming an implementation point.
- Treating a client-side check as an enforced entitlement.
- Counting a file as visited because it appeared in a directory listing.
- Assuming a webhook, retry, or state transition exists because the vendor SDK offers it.
