# MKT Skills

**Marketing Skills for AI Agents.** 133 marketing skills for AI agents: a marketing router (`00-router`) plus 132 skills across 20 sections covering market research, customer research, positioning, offers, copywriting, creative strategy, paid ads, shopping feeds, local SEO, marketplaces, WhatsApp, funnels, CRO, sales, retention, referrals, measurement, experimentation, growth, and operations.

Works with Claude Code, OpenAI Codex, Cursor, Windsurf, GitHub Copilot, Antigravity, and any agent that supports the [Agent Skills spec](https://agentskills.io).

Built by [Vince Servidad](https://www.vinceservidad.com/) · Website: <https://mktskills.com> · Public repository: <https://github.com/vinceservidad/marketingskills>

## Install

### Option 1: CLI Install (all AI agents)

```bash
# Install all 133 skills (Vercel skills CLI)
npx skills add vinceservidad/marketingskills

# List all available skills
npx skills add vinceservidad/marketingskills --list

# Install specific skills
npx skills add vinceservidad/marketingskills --skill 00-router 07-offer-design 11-shopping-feeds
```

### Option 2: Claude Code Plugin

For Claude Code 2.1.275 or later, install the full plugin or select individual packs. Use `/plugin` to check that each pack loads.

```bash
# All 133 skills
/plugin install marketingskills --marketplace vinceservidad/marketingskills

# Or install modular packs (start with the router, then add the sections you need)
/plugin install mkt-core --marketplace vinceservidad/marketingskills
/plugin install mkt-q1-audience --marketplace vinceservidad/marketingskills
/plugin install mkt-q2-offer --marketplace vinceservidad/marketingskills
/plugin install mkt-q3-message --marketplace vinceservidad/marketingskills
/plugin install mkt-q4-reach --marketplace vinceservidad/marketingskills
/plugin install mkt-q5-decide --marketplace vinceservidad/marketingskills
/plugin install mkt-q6-after --marketplace vinceservidad/marketingskills
/plugin install mkt-q7-improve --marketplace vinceservidad/marketingskills
/plugin install mkt-q8-run --marketplace vinceservidad/marketingskills
```

### Option 3: Cursor Plugin

Run inside Cursor:

```text
/add-plugin vinceservidad/marketingskills
```

### Option 4: OpenAI Codex Plugin

```bash
codex plugin marketplace add vinceservidad/marketingskills
```

Then run `/plugins` inside Codex and select **marketingskills**.

### Option 5: Antigravity

```bash
agy plugin install https://github.com/vinceservidad/marketingskills
```

### Option 6: ChatGPT and Claude.ai (no MKT Skills login required)

Add the read-only remote MCP connector:

```text
https://mktskills.com/mcp
```

Setup help: <https://mktskills.com/support>

## About this repository

This repository is generated from the MKT Skills source and updated on each release. Please open issues here; pull requests that edit `skills/` directly will be overwritten on the next sync.

## Validate before release

From the repository root, run these commands in a Python 3 virtual environment before pushing a generated update. Fix generated content in the source repository before syncing again.

```bash
python3 -m pip install PyYAML==6.0.3
python3 scripts/validate.py
```

## License

MIT. See [LICENSE](https://github.com/vinceservidad/marketingskills/blob/main/LICENSE).
