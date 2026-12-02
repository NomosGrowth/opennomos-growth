# Installation

## 1. Install the Skills

**Option A — One-command install (recommended)**

```bash
npx skills add NomosGrowth/opennomos-growth
```

**Option B — Clone and install with your agent**

```bash
git clone https://github.com/NomosGrowth/opennomos-growth
cd opennomos-growth
```

Open Codex or Claude Code in the repo directory and say:

> Install all the Skills under skills/ in this repo for me.
> （帮我把这个仓库里 skills/ 下的 Skill 都装上）

Each Skill is a folder. Install the whole folder: `skills/opennomos-playbook` must keep both its `references/` and `scripts/` directories next to `SKILL.md`. Generating the optional Stage B HTML workbench preview requires **Python 3.10+**.

| Skill folder | Skill name | Purpose |
| --- | --- | --- |
| `skills/opennomos-playbook` | `opennomos-playbook` | Growth Playbook method and Stage B preview renderer |
| `skills/opennomos` | `opennomos` | Connect, verify and use OpenNomos |

## 2. Connect OpenNomos (recommended)

This is optional. The Playbook method can run on public sources without MCP.
Connecting it makes the research fuller. If you skip this step, still write the
Playbook; the agent should not invent tool results.

Say:

> Set up OpenNomos for me.
> （帮我设置 OpenNomos）

The agent follows [`skills/opennomos/SKILL.md`](../skills/opennomos/SKILL.md). Both **API key (`OPENNOMOS_API_KEY`, no browser login)** and **OAuth (browser login)** work on the same MCP endpoint:

**Option A — Direct API key (`OPENNOMOS_API_KEY`, no `login` needed)**

Create a key at `https://tools.opennomos.com/console/keys` and export `OPENNOMOS_API_KEY` in your shell:

- **Codex**:
  `codex mcp add opennomos --url https://mcp.opennomos.com/mcp --bearer-token-env-var OPENNOMOS_API_KEY`
- **Claude Code**:
  `claude mcp add --transport http opennomos https://mcp.opennomos.com/mcp --header "Authorization: Bearer $OPENNOMOS_API_KEY"`
  (or `.mcp.json` with `"Authorization": "Bearer ${OPENNOMOS_API_KEY}"`)
- **Other MCP hosts**: add `https://mcp.opennomos.com/mcp` with header `Authorization: Bearer <OPENNOMOS_API_KEY>` (or your host's env-var syntax).
- **REST scripts**: `curl https://service.opennomos.com/v1/tools -H "Authorization: Bearer $OPENNOMOS_API_KEY"`.

**Option B — OAuth (browser login, no key needed)**

- **Codex**: `codex mcp add opennomos --url https://mcp.opennomos.com/mcp`, then
  `codex mcp login opennomos`.
- **Claude Code**: `claude mcp add --transport http opennomos https://mcp.opennomos.com/mcp`,
  then `/mcp` in Claude Code → OpenNomos → authenticate.
- **Other MCP hosts**: add `https://mcp.opennomos.com/mcp` to the host's MCP config and
  use its authentication action.

Endpoints:

- MCP: `https://mcp.opennomos.com/mcp` (Streamable HTTP, `OPENNOMOS_API_KEY` Bearer or OAuth)
- REST: `https://service.opennomos.com`
- Console & API keys: `https://tools.opennomos.com/console` (`/console/keys`)

## 3. Verify once

The agent calls one real tool (`discover_tools`, or `list_case_tags`). Only a successful
call counts. If it fails, the Playbook Skill cannot use hosted data yet; the agent should
say which step is missing.

## 4. First Playbook

> Use OpenNomos to write a growth Playbook for <product name or URL>.
> （用 OpenNomos 给 <产品> 做一份增长 Playbook）

If the growth goal, budget, team or margin are unknown, the agent asks once
first. The Skill then works in two stages:

1. **Map.** It writes `projects/<product>/brief.md` (complete project background) and
   `projects/<product>/channel-map.md` (look at every channel; write only those that
   fit, each with enough to confirm and a status), then stops and asks you which channels to mark `do`, `don't`, or `later` (in Chinese: `做` / `不做` / `以后再说`).
2. **Week.** From the `do` channels it writes `projects/<product>/runs/YYYY-MM-DD/`
   (a second run that day goes in `YYYY-MM-DD-b/`):
   - `<product>-growth-playbook-YYYY-MM-DD.md` — the week: stage, channels in play,
     opportunities, rule set JSON (see [rule-schema.md](rule-schema.md)), D1–D7 plan,
     assets, items to confirm.
   - `<product>-growth-plan-YYYY-MM-DD.json` — snapshot, rules, assets, D1–D7 plan and
     an empty execution log; tell the agent each opportunity you handle and it appends
     to the log and to `projects/<product>/daily/YYYY-MM-DD.md`.

Example project: [../examples/](../examples/).
