# OpenNomos Growth Skills

English | [中文](README.zh-CN.md)

Official **growth Skills** for OpenNomos: an evidence-backed growth Playbook method, plus the instructions for connecting to the hosted OpenNomos MCP. The Playbook method can run without MCP, using public sources. Connecting MCP makes the research fuller (buyer conversations, SEO, AI-answer visibility, creators, competitor ads, a growth case library).

This repository is **not** a self-hosted copy of the OpenNomos platform. Case retrieval, project memory and data tools run on the hosted service and need an OpenNomos account. They are recommended, not required, to run a Playbook.

## What's in the repo

| Path | Purpose |
| --- | --- |
| `skills/opennomos-playbook/` | Playbook method Skill (`opennomos-playbook`). `SKILL.md` holds the main flow and quality bar; `references/` holds the detailed method loaded when needed; `scripts/` holds the zero-dependency Stage B HTML workbench preview generator |
| `skills/opennomos/` | Connection Skill (`opennomos`): configure MCP (with `OPENNOMOS_API_KEY` or OAuth), verify, use tools and project memory |
| `projects/` | Created locally when you run the Skill (gitignored by default): one folder per product with `brief.md`, `channel-map.md`, weekly `runs/<date>/`, `daily/<date>.md`, and `preview/index.html` |
| `examples/` | An example project in the `projects/<product>/` layout: brief, channel map, one week's run, daily records and generated preview (illustrative data) |
| `docs/` | [Installation](docs/installation.md), [rule schema](docs/rule-schema.md), [service boundaries](docs/service-boundaries.md) |

## Quick start: from install to your first Playbook

**1. Install the Skills**

Fastest way (installs both `opennomos-playbook` and `opennomos`):

```bash
npx skills add NomosGrowth/opennomos-growth
```

Or clone the repo and ask Codex / Claude Code to install them for you:

```bash
git clone https://github.com/NomosGrowth/opennomos-growth
cd opennomos-growth
codex      # or claude
```

> Install all the Skills under skills/ in this repo for me.

The agent copies `skills/opennomos-playbook` (including `references/` and `scripts/`) and `skills/opennomos` into its own skills directory so they are available in future sessions. Generating the optional local HTML preview requires **Python 3.10+**.

**2. (Recommended) Ask the agent to set up OpenNomos**

This step is optional. The Playbook can run on public sources without MCP. Connecting it makes keyword volumes, AI-answer checks, the case library and some competitor signals fuller.

> Set up OpenNomos for me.

The agent follows `skills/opennomos`. You can connect either with **`OPENNOMOS_API_KEY` (no browser login)** or with **OAuth**:

- **With `OPENNOMOS_API_KEY`** (create one at `https://tools.opennomos.com/console/keys`, export `OPENNOMOS_API_KEY`):
  - Codex: `codex mcp add opennomos --url https://mcp.opennomos.com/mcp --bearer-token-env-var OPENNOMOS_API_KEY`
  - Claude Code: `claude mcp add --transport http opennomos https://mcp.opennomos.com/mcp --header "Authorization: Bearer $OPENNOMOS_API_KEY"`
  - The same key also works directly with REST (`https://service.opennomos.com/v1/tools`).
- **With OAuth (browser login, no key needed)**:
  - Codex: `codex mcp add opennomos --url https://mcp.opennomos.com/mcp`, then `codex mcp login opennomos`
  - Claude Code: `claude mcp add --transport http opennomos https://mcp.opennomos.com/mcp`, then `/mcp` inside Claude Code, select OpenNomos and authenticate

**3. If you connected it, the agent verifies with one real call**

The agent calls `discover_tools` (or `list_case_tags`). Only a successful call counts as connected; if the host needs a reload before new tools appear, the agent tells you.

**4. Write a Playbook**

> Write a growth Playbook for <your product name or URL>.

If MCP is connected, the agent uses it. If not, it continues with public sources and may recommend connecting once.

It works in two stages, saved in `projects/<product>/`:

**Stage A — map everything (wide).** If your growth goal, budget, team or how money works aren't known, the agent asks once in a short list first (say "use defaults" to skip). It then writes:

- `brief.md` — the project background, as complete as it can make it: product, ICP, alternatives, price, stage with numbers, resources, what was tried, assumptions. Updated in place on later runs.
- `channel-map.md` — look at every channel that could reach your buyers; write only those that fit now (not a shortest-path shortlist, and not a "not applicable" list). For each fitting channel: why it may work, the main play, enough evidence or leads for you to decide, and what was searched. Each has a status: `to confirm` / `do` / `don't` / `later` (Chinese projects use `待确认` / `做` / `不做` / `以后再说`). After you mark `do`, Stage B adds templates, denser leads and the content calendar where useful.

Then it **stops and asks** which channels you and the agent can do. Your answers are recorded in the map, so rejected channels aren't asked about again.

**Stage B — this week (focused).** From the channels you marked `do`, it writes `runs/YYYY-MM-DD/`:

- `<product>-growth-playbook-YYYY-MM-DD.md` — the week's one page: current stage and bottleneck, the channels in play (linked to the map), opportunities, goal and metrics, the **rule set JSON** ([rule schema](docs/rule-schema.md)), the **D1–D7 plan**, the **content calendar** (what the product's own accounts post, when, and which materials to make), one-off assets, this week's specifics per channel, and what you need to confirm.
- `<product>-growth-plan-YYYY-MM-DD.json` — the same rules and D1–D7 plan as structured data, the status `snapshot`, the `content_calendar` of own posts, one-off `assets`, and an execution `log` that starts empty ([format](docs/rule-schema.md)).

After Stage B, the agent also generates a read-only workbench at `projects/<product>/preview/index.html` (requires Python 3.10+). Open it in a browser to see the product brief, channels, opportunities, and execution plan. Stage A does not write a preview page. Markdown and the plan JSON remain the source of truth. To regenerate: `python3 skills/opennomos-playbook/scripts/render_preview.py projects/<product>` (or `<installed-skill-dir>/scripts/render_preview.py`; `scripts/render_preview.py` also works from the repo root).

See [examples/](examples/) for a full example project.

While you work through the week, tell the agent what you handled ("log this one: I replied to <link> for `incumbent_switch_thread`", or "posted `x_build_log_d2`: <link>"). It appends an entry to the plan file's `log` and a line to `projects/<product>/daily/<date>.md`. Next week, ask again: the agent refreshes the brief and map (new leads, new channels as `to confirm`), reads last week's log, and writes the new week.

> Installed and readable is not the same as connected. If auth or a tool call fails, the agent should say so, not invent tool results, and continue the Playbook with public sources.

## Open source vs hosted service

| In this repo (open source) | OpenNomos hosted service |
| --- | --- |
| Playbook method Skill | Case library retrieval |
| Connection / usage Skill | Project memory |
| Examples, docs | Data tools, MCP / REST runtime, console |

OpenNomos never posts, replies or messages anyone for you. `browser_guidance` returns guidance only, and only when you are already using OpenNomos `fetch_url` and it cannot read a page; your agent does any browsing with its own tools. If you are not using that `fetch_url`, use your own fetch or browser and do not call `browser_guidance` first.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) for the Skills, docs, examples and scripts in this repository. Hosted service data, indexes and backend implementations are not included.
