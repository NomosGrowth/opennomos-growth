# Installation

## 1. Clone

```bash
git clone https://github.com/NomosGrowth/opennomos-growth
cd opennomos-growth
```

## 2. Install the Skills with your agent

Open Codex or Claude Code in the repo directory and say:

> Install all the Skills under skills/ in this repo for me.
> （帮我把这个仓库里 skills/ 下的 Skill 都装上）

Each Skill is a folder. Install the whole folder: `skills/playbook` must keep its
`references/` directory next to `SKILL.md`.

| Skill folder | Skill name | Purpose |
| --- | --- | --- |
| `skills/playbook` | `opennomos-playbook` | Growth Playbook method |
| `skills/opennomos` | `opennomos` | Connect, verify and use OpenNomos |

## 3. Connect OpenNomos (recommended)

This is optional. The Playbook method can run on public sources without MCP.
Connecting it makes the research fuller. If you skip this step, still write the
Playbook; the agent should not invent tool results.

Say:

> Set up OpenNomos for me.
> （帮我设置 OpenNomos）

The agent follows [`skills/opennomos/SKILL.md`](../skills/opennomos/SKILL.md):

- **Codex**: `codex mcp add opennomos --url https://mcp.opennomos.com/mcp`, then
  `codex mcp login opennomos`.
- **Claude Code**: `claude mcp add --transport http opennomos https://mcp.opennomos.com/mcp`,
  then `/mcp` in Claude Code → OpenNomos → authenticate.
- **Other MCP hosts**: add `https://mcp.opennomos.com/mcp` to the host's MCP config and
  use its authentication action.

You sign in to OpenNomos in the browser and authorize your workspace (OAuth). No key to
create or paste.

Endpoints:

- MCP: `https://mcp.opennomos.com/mcp` (Streamable HTTP, OAuth)
- REST: `https://service.opennomos.com`
- Console: `https://tools.opennomos.com/console`

Hosts without OAuth support can use an API key from
`https://tools.opennomos.com/console/keys` with the REST API; see the "Existing API key /
scripts" section of `skills/opennomos/SKILL.md`.

## 4. Verify once

The agent calls one real tool (`discover_tools`, or `list_case_tags`). Only a successful
call counts. If it fails, the Playbook Skill cannot use hosted data yet; the agent should
say which step is missing.

## 5. First Playbook

> Use OpenNomos to write a growth Playbook for <product name or URL>.
> （用 OpenNomos 给 <产品> 做一份增长 Playbook）

If the growth goal, hours, budget, team or margin are unknown, the agent asks once
first. The Skill then works in two stages:

1. **Map.** It writes `projects/<product>/brief.md` (complete project background) and
   `projects/<product>/channel-map.md` (look at every channel; write only those that
   fit, each with enough to confirm and a status), then stops and asks you which channels to do (做),
   skip (不做) or leave for later (以后再说).
2. **Week.** From the 做 channels it writes `projects/<product>/runs/YYYY-MM-DD/`
   (a second run that day goes in `YYYY-MM-DD-b/`):
   - `<product>-growth-playbook-YYYY-MM-DD.md` — the week: stage, channels in play,
     opportunities, rule set JSON (see [rule-schema.md](rule-schema.md)), D1–D7 plan,
     assets, items to confirm.
   - `<product>-growth-plan-YYYY-MM-DD.json` — snapshot, rules, assets, D1–D7 plan and
     an empty execution log; tell the agent each opportunity you handle and it appends
     to the log and to `projects/<product>/daily/YYYY-MM-DD.md`.

Example project: [../examples/](../examples/).
