# GitHub Copilot instructions

This repository is the `germaine-product-assurance` skill. For any request to audit,
test, harden, or repair an app end to end, read `SKILL.md` completely and follow the
phases in order. Do not summarise the protocol.

Enforcement highlights: authorization before probing; a fixed feature denominator;
evidence for every verdict; no fixes before the Phase 6 approval gate; one issue at a
time; a full re-test plus adversarial verifier before completion; coverage numbers from
`scripts/coverage.py`, not prose.

Keep `SKILL.md` under 500 lines and references one level deep. Before committing, run
`python scripts/validate.py` and `python scripts/coverage.py --selftest`.
