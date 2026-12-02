# OpenNomos Growth Skills

[English](README.md) | 中文

OpenNomos 官方**增长 Skills**：一套有证据支撑的增长 Playbook 方法，加上接入线上 OpenNomos MCP 的说明。Playbook 方法在没有 MCP 时也能用公开来源跑完。接上 MCP 之后，研究会更完整（买家讨论、SEO、AI 回答可见度、创作者、竞品广告、增长案例库）。

本仓库**不是**可自托管的完整 OpenNomos 平台。案例检索、项目记忆和数据工具在线上服务里，需要一个 OpenNomos 账号。它们能加强研究，但不是跑 Playbook 的前提。

## 仓库里有什么

| 路径 | 作用 |
| --- | --- |
| `skills/opennomos-playbook/` | Playbook 方法 Skill（`opennomos-playbook`）。`SKILL.md` 是主流程和质量标准；`references/` 是按需读取的详细方法；`scripts/` 是零依赖的 Stage B 本地 HTML 预览工作台生成器 |
| `skills/opennomos/` | 接入 Skill（`opennomos`）：配置 MCP（支持 `OPENNOMOS_API_KEY` 直连或 OAuth 登录）、验证连接、工具和项目记忆怎么用 |
| `projects/` | 本地运行 Skill 时生成的工作目录（默认已被 `.gitignore` 忽略）：每个产品一个目录，包含 `brief.md`、`channel-map.md`、周度 `runs/<日期>/`、`daily/<日期>.md` 与 `preview/index.html` |
| `examples/` | 按 `projects/<产品>/` 结构的示例项目：brief、渠道地图、一周的运行、每日记录与生成的预览页（示意数据） |
| `docs/` | [安装](docs/installation.md)、[规则结构](docs/rule-schema.md)、[服务边界](docs/service-boundaries.md) |

## 快速开始：从安装到第一份 Playbook

**1. 安装 Skill**

最快方式（一键安装 `opennomos-playbook` 和 `opennomos`）：

```bash
npx skills add NomosGrowth/opennomos-growth
```

或者克隆仓库后，在仓库目录打开 Codex / Claude Code 让 Agent 安装：

```bash
git clone https://github.com/NomosGrowth/opennomos-growth
cd opennomos-growth
codex      # 或 claude
```

> 帮我把这个仓库里 skills/ 下的 Skill 都装上

Agent 会把 `skills/opennomos-playbook`（连同 `references/` 和 `scripts/`）以及 `skills/opennomos` 装到它自己的 Skill 目录，之后新会话也能用。生成可选的本地 HTML 预览页需要 **Python 3.10+**。

**2.（建议）让 Agent 接入 OpenNomos**

这一步不是必须的。没有 MCP，Playbook 也可以用公开来源跑完。接上之后，关键词量、AI 回答检查、案例库和部分竞品信号会更完整。

> 帮我设置 OpenNomos

Agent 按 `skills/opennomos` 执行，支持**直接提供 `OPENNOMOS_API_KEY`（免浏览器 `login`）**或 **OAuth 登录**两种方式：

- **直接用 `OPENNOMOS_API_KEY`（免 `login`）**（在 `https://tools.opennomos.com/console/keys` 创建后导出 `OPENNOMOS_API_KEY`）：
  - Codex：`codex mcp add opennomos --url https://mcp.opennomos.com/mcp --bearer-token-env-var OPENNOMOS_API_KEY`
  - Claude Code：`claude mcp add --transport http opennomos https://mcp.opennomos.com/mcp --header "Authorization: Bearer $OPENNOMOS_API_KEY"`
  - 同一个 key 也可以直接调用 REST 接口（`https://service.opennomos.com/v1/tools`）。
- **用 OAuth（浏览器登录，免配 key）**：
  - Codex：`codex mcp add opennomos --url https://mcp.opennomos.com/mcp`，再 `codex mcp login opennomos`
  - Claude Code：`claude mcp add --transport http opennomos https://mcp.opennomos.com/mcp`，然后在 Claude Code 里输入 `/mcp`，选 OpenNomos 认证

**3. 如果已经接入，Agent 做一次真实调用验证**

Agent 会调用一次 `discover_tools`（或 `list_case_tags`）。调用成功才算接通；如果宿主需要重启才能看到新工具，Agent 会告诉你。

**4. 开始写 Playbook**

> 给 <你的产品名或网址> 做一份增长 Playbook

接上了 MCP 就用它；没有就用公开来源继续，并可以提醒你接入一次。

它分两段，文件都放在 `projects/<产品>/` 下：

**第一段：把盘子铺开。** 如果这个阶段的增长目标、预算、团队、钱怎么流动这些还不清楚，Agent 会先一次性列几个问题问你（回「先按默认做」也行）。然后写两份长期维护的文件：

- `brief.md`：尽可能完整的项目背景。产品、ICP、替代品、价格、阶段和数字、资源、试过什么、假设。以后每次运行在原文件上增量更新。
- `channel-map.md`：渠道地图。看遍可能触达买家的渠道，只把现在适合的写进去（不是最短路径的短名单，也不列「不适用」）。每个适合的渠道写清楚为什么可能有用、主方案是什么、有足够证据或线索让你确认，以及搜过什么。每个渠道有一个状态：待确认 / 做 / 不做 / 以后再说。你标了「做」之后，第二段再补模板、更密的线索和内容日历。

写完它会**停下来问你**：哪些渠道你和 Agent 能做，哪些不做，哪些以后再说。你的回答记进地图，不做的渠道以后不会再问。

**第二段：本周 Playbook。** 只用你标了「做」的渠道，写进 `runs/YYYY-MM-DD/`：

- `<产品>-growth-playbook-YYYY-MM-DD.md`：本周的一页纸。当前阶段和卡点、本周渠道（链接到地图）、本周机会、目标与计量、**规则 JSON**（[规则结构](docs/rule-schema.md)）、**D1–D7 计划表**、**内容日历**（自己的账号发什么、什么时候发、要准备哪些素材）、一次性资产、各渠道本周要点、需要你确认的事项。
- `<产品>-growth-plan-YYYY-MM-DD.json`：同一套规则和 D1–D7 计划的结构化版本，加上状态快照 `snapshot`、自有发布的 `content_calendar`、一次性资产 `assets`，和起初为空的执行记录 `log`（[格式](docs/rule-schema.md)）。

第二段写完后，还会生成一份只读工作台 `projects/<产品>/preview/index.html`（需要 Python 3.10+）。用浏览器打开可看产品档案、渠道、机会和执行计划。第一阶段结束不生成预览页。Markdown 和计划 JSON 仍是真源。重新生成：`python3 skills/opennomos-playbook/scripts/render_preview.py projects/<产品>`（全局安装时使用 `<已安装 Skill 目录>/scripts/render_preview.py`；在仓库根目录仍支持 `scripts/render_preview.py`）。

完整示例项目见 [examples/](examples/)。

执行过程中，每处理一条机会或发出一条帖子就告诉 Agent（「记一条：我按 `incumbent_switch_thread` 回了 <链接>」或「`x_build_log_d2` 发了：<链接>」），它会往计划文件的 `log` 里追加一条，并在 `projects/<产品>/daily/<日期>.md` 记一行。下周再让它跑，它会先更新 brief 和地图（新线索追加，新渠道标「待确认」），再读上周的记录，写新一周。

> “Skill 装上并能读到”不等于“线上服务已接通”。鉴权或工具调用失败时，Agent 应说清楚，不要编造工具结果，并用公开来源把 Playbook 做完。

## 开源与线上边界

| 本仓库（开源） | OpenNomos 线上服务 |
| --- | --- |
| Playbook 方法 Skill | 案例库检索 |
| 接入与使用 Skill | 项目记忆 |
| 示例、文档 | 数据工具、MCP / REST、控制台 |

OpenNomos 不替你发帖、回复或发消息；`browser_guidance` 只返回指引，且只在你已经在用 OpenNomos `fetch_url`、而该调用读不了页面时才需要；浏览器操作由你的 Agent 用它自己的工具完成。如果没有在用这个 `fetch_url`，直接用你自己的抓取或浏览器，不必先调 `browser_guidance`。

## 参与贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 许可

本仓库内的 Skill、文档、示例和脚本使用 [MIT](LICENSE)。线上服务的数据、索引和后端实现不在本仓库内。
