# Feature catalogue — Phase 0 denominator

Every user-facing feature goes here before any testing. This list is the denominator: it
may only shrink by an explicit, recorded scope amendment naming the excluded feature and
the reason. A feature with no cost driver is still a row (`0`, sourced).

| ID | Feature name | Entry point | Trigger | Call chain | Data touched | Plan/role reach | State machine | Cost driver | Notes |
|---|---|---|---|---|---|---|---|---|---|
| F001 | | | | | | | | | |

## Detail block (one per feature)

### F001 — Name
- **Entry point:** path / screen / command
- **Trigger:** what the user does
- **Call chain:** UI → handler → service → store → third party, with `file:line`
- **Data touched:** entities and fields read/written
- **Reachability:** public / authenticated / role / plan
- **State machine and transitions:** with `file:line`
- **Cost driver:** compute/model calls/storage/network, with source
- **Expected user job:** from Phase 2, with source or `HYPOTHESIS`
- **Community evidence ids:** C…
- **Applicable domains:** T01…T16 or `N/A (reason)` per domain
- **Risk rank:** Critical / High / Medium / Low (drives case depth, not coverage)

## Completeness check

- Features found in code:
- Features found in marketing/docs but not in code (phantom):
- Features found only in community reports:
- Total denominator:
- Excluded by user amendment (with reason):
