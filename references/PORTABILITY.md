# Runtime portability — all coding agents

The method adapts to the environment; the evidence bar does not. A weaker capability
changes *how* evidence is captured, never *whether* it is required.

## 1. Capability matrix

| Capability | Full protocol | Reduced mode |
|---|---|---|
| Shell + file reads | Line-by-line scan, commands, scripts | `references/MANUAL` style: read chunks, record outputs by hand |
| Web access | Capture 50 community items across 5 venues | Ask user for saved pages/CSVs with dates; `BLOCKED (no web)` otherwise |
| Browser/UI automation | Click through real UI, screenshots, breakpoints | Manual UI steps with screenshots, or `static only` with explicit limitation |
| File writes | Ledger copied into target repo | Emit ledger blocks in chat with filenames; user saves them |
| Python available | `scripts/coverage.py`, `scripts/validate.py` | Recompute counts by hand, label `DERIVED (manual)` |
| Large context | All phases in one run | One feature per turn, persist ledger, resume next turn |
| Sub-agents | Adversarial verifier as a separate agent | Same-session second pass with a checklist and fresh reads |

## 2. Command discovery

Try `python3`, then `python`, then `py -3`. Verify once with the script's `--selftest` flag
where present. If none works, do not present hand arithmetic as script output.

## 3. Language

Write to the user in their language. Keep ids, field names, statuses, check ids, domain
ids, URLs and currency codes canonical so the ledger and scripts stay machine-readable.

## 4. Installation shapes

The canonical form is an [Agent Skills](https://agentskills.io/specification) folder named
`germaine-product-assurance` with `SKILL.md` plus `references/`, `templates/` and
`scripts/`. The same folder works in agents that support that standard. The included
`AGENTS.md`, `CLAUDE.md`, `.github/copilot-instructions.md`, `.cursor/rules/` and thin
rule files cover agents that read instruction files instead of skills.

See `INSTALL.md` for the per-agent install matrix and `scripts/install.sh` /
`scripts/install.ps1` for scripted installation.

## 5. No-shell / chat-only mode

1. Ask the user to paste the relevant files or describe the stack.
2. Read what is provided in bounded chunks; record `file:line` from pasted content.
3. Emit each ledger update as a fenced markdown block labelled with its filename.
4. Mark dynamic cases `BLOCKED (no shell)` and record static evidence only.
5. Never convert a static observation into a dynamic `Pass`.

## 6. No-web mode

Community research is `BLOCKED (no web)`. Ask for saved pages, screenshots, forum exports,
or app-store review CSVs with capture dates. A quote from memory is a fabrication and must
be deleted, not approximated. The rest of the protocol continues normally.

## 7. Small-context mode

- Complete one feature (Phase 5 cycle) per turn; write the ledger before stopping.
- Load only the reference file needed for the current phase.
- At Phase 8, load `references/HTML_DESIGN_SPEC.md` last (sections on tokens and
  composition first) and only if the user accepted the report offer.
- Never drop evidence from the ledger to save context. Compress prose, not proof.

## 8. Weak-model guardrails

The tables are the guardrails. Emit them even when writing feels slow. If a rule cannot be
followed, say `BLOCKED (reason)` in the ledger. A short, honest, blocked run is a valid
run; a confident, evidence-free pass is not.
