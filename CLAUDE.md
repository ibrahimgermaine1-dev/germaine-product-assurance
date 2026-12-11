# Claude Code instructions

This directory is the `germaine-product-assurance` Agent Skill.

When the user asks for a rigorous app audit — architecture, real users, community research,
end-to-end testing of every feature, or fixing everything found — read `SKILL.md` in full
and follow its phases. Do not act from this summary.

Key gates: authorization and the feature denominator in Phase 0; evidence for every verdict;
a hard approval gate in Phase 6; one issue at a time in Phase 7; the adversarial verifier and
full re-test in Phase 8; the report offer in Phase 9.

Use the ledger at `<project>/.germaine/assurance-ledger.md` and recompute counts with
`python scripts/coverage.py`. Never claim completion while any case is unchecked or any
issue is open.
