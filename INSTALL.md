# Install & distribution guide

The canonical form is an [Agent Skills](https://agentskills.io/specification) folder named
`germaine-product-assurance` containing `SKILL.md`, `references/`, `templates/` and
`scripts/`. The same folder works in every agent that supports that standard. Agents
without skill support can use the included `AGENTS.md` and thin rule files.

> Machine name: `germaine-product-assurance` — lowercase kebab-case, must match folder name.
> Human title: **Germaine Product Assurance Skill**.

## 1. Scripted install

```bash
./scripts/install.sh --scope project
./scripts/install.sh --scope global
./scripts/install.sh --agent claude --scope global
```

```powershell
.\scripts\install.ps1 -Scope Project
.\scripts\install.ps1 -Scope Global
.\scripts\install.ps1 -Agent claude -Scope Global
```

Default: every supported project-scope location. The scripts copy `SKILL.md`,
`references/`, `templates/`, `scripts/`, `README.md` and `LICENSE`. Keep `scripts/` — the
protocol uses `scripts/coverage.py` for headline numbers.

With the `skills` CLI:

```bash
npx skills add ibrahimgermaine1-dev/germaine-product-assurance
```

## 2. Manual install by agent

| Agent | Project-level path | User/global path | Invoke |
|---|---|---|---|
| OpenCode | `.opencode/skills/germaine-product-assurance/` | `~/.config/opencode/skills/germaine-product-assurance/` | `@germaine-product-assurance` or the `skill` tool |
| Claude Code | `.claude/skills/germaine-product-assurance/` | `~/.claude/skills/germaine-product-assurance/` | `/germaine-product-assurance` |
| Cursor / Grok Build | `.agents/skills/germaine-product-assurance/` or `.cursor/skills/…` | `~/.agents/skills/…` | `/germaine-product-assurance` |
| OpenAI Codex | `.agents/skills/…` | `~/.codex/skills/…` | mention the skill name; `AGENTS.md` also works |
| GitHub Copilot | skill folder + `AGENTS.md`; `.github/copilot-instructions.md` included | user instructions | ask in chat |
| Aider | copy `AGENTS.md` to the project root | — | ask in chat |
| Gemini CLI | copy `AGENTS.md`; set `context.fileName` in settings | — | ask in chat |
| Windsurf, Zed, Warp, Devin, VS Code, Roo, Kilo, Cline | copy `AGENTS.md`; thin rule files included | — | ask in chat |

One copy in `.agents/skills/` covers OpenCode, Claude Code and Cursor, because OpenCode
also discovers `.claude/skills` and `.agents/skills`.

## 3. Chat-only or unknown agent

Paste `SKILL.md` into the conversation, then paste whichever reference file the agent asks
for next, and tell it which phase you are on. See `references/PORTABILITY.md` §5–§7 for
no-shell, no-web and small-context modes. Never let an agent skip evidence because it
lacks a tool — it must report `BLOCKED (reason)`.

## 4. Static HTTP catalog

```bash
python scripts/publish-catalog.py
```

Writes `catalog/index.json` and `catalog/germaine-product-assurance/`; host `catalog/` on
any static host and add its URL to your agent's skill catalog config. Bump
`metadata.version` and re-run the publisher when files change.

## 5. Before you publish your fork

Replace the repository placeholder in `SKILL.md` frontmatter, `README.md` commands and
any catalog metadata with your own URL. Then run:

```bash
python scripts/validate.py
python scripts/coverage.py --selftest
```

Nothing else is author-specific.
