# OpenNomos Growth Skills

English | [中文](README.zh-CN.md) | [Online Workbench](https://opennomos.com/en)

**OpenNomos** is an AI-driven growth operating system built around a four-step loop — **Playbook + Opportunity + Daily Plan + Feedback** — helping solo builders and small teams turn a product URL into a grounded growth strategy, real buyer conversations, daily execution, and continuous iteration.

This repository contains the official open-source **OpenNomos Skills**: the complete evidence-backed Playbook methodology (`opennomos-playbook`) plus the MCP connection guide (`opennomos`) for Claude Code, Codex, Cursor, and other agent clients.

## Two ways to run OpenNomos

| | Open Source (this repo) | OpenNomos Cloud ([opennomos.com](https://opennomos.com/en)) |
| --- | --- | --- |
| **How you run it** | Local install in Claude Code, Codex, or Cursor | Directly in the browser — paste a product URL |
| **Core loop** | **Playbook** (Stage A → Confirm → Stage B) + local log & HTML preview | **Playbook + Opportunity + Daily Plan + Feedback** hosted end to end |
| **Research & data** | Public sources out of the box; optional MCP connection for richer data | Live web, community, creator, SEO & case-library tools built in |
| **AI & compute** | Bring your own AI models and subscriptions | Hosted cloud runtime (Cloudflare Workers & Workflows) |
| **Best for** | Builders who prefer running inside their own coding agent | Founders & teams who want zero setup and continuous daily execution |

> Both versions share the same Playbook structure, channel map format, and rule schema. OpenNomos **never** auto-posts, auto-replies, or sends unsolicited DMs on your behalf.

## What's in the repo

| Path | Purpose |
| --- | --- |
| `skills/opennomos-playbook/` | Playbook method Skill (`opennomos-playbook`). `SKILL.md` holds the main flow and quality bar; `references/` holds the 7 detailed methodology guides loaded on demand; `scripts/` holds the zero-dependency Stage B HTML workbench preview generator |
| `skills/opennomos/` | Connection Skill (`opennomos`): configure OpenNomos MCP (with `OPENNOMOS_API_KEY` or OAuth), verify connectivity, and use research tools and project memory |
| `projects/` | Created locally when you run the Skill (gitignored by default): one folder per product with `brief.md`, `channel-map.md`, weekly `runs/<date>/`, `daily/<date>.md`, and `preview/index.html` |
| `examples/` | A complete example project in the `projects/<product>/` layout: brief, channel map, one week's run, daily records, and generated preview (illustrative data) |
| `docs/` | [Installation](docs/installation.md), [rule schema](docs/rule-schema.md), [service boundaries](docs/service-boundaries.md) |

## Quick start: from install to your first Playbook

### Option A — Use online (zero setup)

Open **[opennomos.com](https://opennomos.com/en)**, sign in, and paste your product URL. OpenNomos runs Stage A research, pauses for you to choose which channels to adopt, and generates your weekly Playbook and interactive Daily Workbench.

### Option B — Run locally in your AI coding agent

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

**2. (Optional, recommended) Connect OpenNomos MCP**

The Playbook can run on public sources without MCP. Connecting MCP gives your agent live buyer conversation search, SEO keyword volumes, AI-answer checks, creator lookup, competitor signals, and the growth case library.

> Set up OpenNomos for me.

The agent follows `skills/opennomos`. You can connect either with **`OPENNOMOS_API_KEY` (no browser login)** or with **OAuth**:

- **With `OPENNOMOS_API_KEY`** (create one at `https://opennomos.com/console/keys`, export `OPENNOMOS_API_KEY`):
  - Codex: `codex mcp add opennomos --url https://mcp.opennomos.com/mcp --bearer-token-env-var OPENNOMOS_API_KEY`
  - Claude Code: `claude mcp add --transport http opennomos https://mcp.opennomos.com/mcp --header "Authorization: Bearer $OPENNOMOS_API_KEY"`
  - The same key also works directly with REST (`https://service.opennomos.com/v1/tools`).
- **With OAuth (browser login, no key needed)**:
  - Codex: `codex mcp add opennomos --url https://mcp.opennomos.com/mcp`, then `codex mcp login opennomos`
  - Claude Code: `claude mcp add --transport http opennomos https://mcp.opennomos.com/mcp`, then `/mcp` inside Claude Code, select OpenNomos and authenticate

**3. Verify the connection (if connected)**

The agent calls `discover_tools` (or `list_case_tags`). Only a successful call counts as connected; if the host needs a reload before new tools appear, the agent tells you.

**4. Generate your Playbook**

> Write a growth Playbook for <your product name or URL>.

If MCP is connected, the agent uses it. If not, it continues with public sources and may recommend connecting once.

It works in two stages, saved in `projects/<product>/`:

**Stage A — map everything (wide).** If your growth goal, budget, team, or pricing model aren't known, the agent asks once in a short list first (say "use defaults" to skip). It then writes:

- `brief.md` — the project background, grounded in real site & market evidence: product, ICP, alternatives, price, stage with numbers, owned accounts, resources, what was tried, and assumptions. Updated in place on later runs.
- `channel-map.md` — sweeps every channel that could reach your buyers and writes only those that fit now (not a generic shortlist). For each fitting channel: why it may work, the main play, dated evidence or leads, and what was searched. Each carries a status: `to confirm` / `do` / `don't` / `later` (Chinese projects use `待确认` / `做` / `不做` / `以后再说`).

Then it **stops and asks** which channels you want to adopt. Rejected channels are recorded in the map so they aren't asked about again.

**Stage B — this week (focused).** From the channels you marked `do`, it writes `runs/YYYY-MM-DD/`:

- `<product>-growth-playbook-YYYY-MM-DD.md` — the week's Playbook: current stage and bottleneck, active channels (linked to the map), opportunities, goal and metrics, the **rule set JSON** ([rule schema](docs/rule-schema.md)), the **D1–D7 plan**, the **content calendar**, one-off assets, channel specifics, and confirmation checkpoints.
- `<product>-growth-plan-YYYY-MM-DD.json` — structured data for the same rules, D1–D7 plan, `snapshot`, `content_calendar`, `assets`, and an execution `log` that starts empty ([format](docs/rule-schema.md)).

After Stage B, the agent also generates a read-only workbench at `projects/<product>/preview/index.html` (requires Python 3.10+). Open it in a browser to inspect the product brief, channels, opportunities, and execution plan. Markdown and the plan JSON remain the source of truth. To regenerate manually: `python3 skills/opennomos-playbook/scripts/render_preview.py projects/<product>` (or `<installed-skill-dir>/scripts/render_preview.py`; `scripts/render_preview.py` also works from the repo root).

See [examples/](examples/) for a full example project.

While you execute through the week, tell the agent what you handled (`"log this one: I replied to <link> for incumbent_switch_thread"`, or `"posted x_build_log_d2: <link>"`). It appends an entry to the plan's `log` and a line to `projects/<product>/daily/<date>.md`. Next week, ask again: the agent refreshes the brief and channel map, reads last week's log, and writes the new week.

**Optional — Push to OpenNomos Cloud workbench.** Local files are never uploaded automatically. Whenever you want to view or track a local project on [opennomos.com](https://opennomos.com/en), tell the agent `"sync to cloud"` (or run `python3 skills/opennomos-playbook/scripts/sync_cloud.py projects/<product>` with `OPENNOMOS_API_KEY`, or `--token` from MCP `create_sync_token` for OAuth users). Re-pushing merges execution logs without overwriting items you already checked off online.

> Installed and readable is not the same as connected. If auth or a tool call fails, the agent should say so, never invent tool results, and continue the Playbook with public sources.

## Safety & boundaries

- **Human-in-the-loop**: OpenNomos never posts, replies, or messages anyone for you.
- **Browser boundaries**: `browser_guidance` returns guidance only, and only when you are already using OpenNomos `fetch_url` and it cannot read a page; your agent does any browsing with its own tools.
- **Service boundaries**: This repository is not a self-hosted copy of the OpenNomos cloud backend. Hosted data tools, case retrieval, project memory, and the cloud runtime live on [opennomos.com](https://opennomos.com/en). See [docs/service-boundaries.md](docs/service-boundaries.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE) for the Skills, docs, examples, and scripts in this repository. Hosted service data, indexes, and backend implementations are not included.
