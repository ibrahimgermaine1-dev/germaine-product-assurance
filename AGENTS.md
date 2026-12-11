# Repository instructions for coding agents

This repository is itself an Agent Skill: `germaine-product-assurance`
(human title: **Germaine Product Assurance Skill**).

- The canonical protocol is [`SKILL.md`](SKILL.md). When the user asks for a deep app
  audit, architecture comprehension, user/community research, end-to-end testing of every
  feature, or serial fixing of everything found, read `SKILL.md` in full and follow its
  phases in order. Do not summarise the protocol from this file.
- Detailed rules live in `references/`. Load the file that `SKILL.md` tells you to load at
  each phase; do not guess their contents.
- The feature denominator is fixed in Phase 0. Never shrink it silently.
- Every claim needs evidence: `file:line`, command output, HTTP exchange, screenshot path,
  or a captured URL + verbatim quote. No "looks fine".
- No code changes before the Phase 6 approval gate. Fix exactly one issue at a time.
- `templates/assurance-ledger.md` is copied into the audited project as the live ledger;
  `scripts/coverage.py` recomputes the headline numbers and wins over prose.
- Respect authorization: sandbox/test mode only, no real user data, no live credentials.
- When editing this repository: keep `SKILL.md` under 500 lines, keep file references one
  level deep, bump `metadata.version` in the frontmatter, and run
  `python scripts/validate.py` and `python scripts/coverage.py --selftest` before committing.
- License: MIT. See `LICENSE`.
