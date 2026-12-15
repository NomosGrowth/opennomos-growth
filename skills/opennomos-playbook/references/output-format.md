# Part 4 — Output: project files and weekly runs

> Part of the `opennomos-playbook` Skill. Read before writing. Back to [SKILL.md](../SKILL.md).

## Two stages, four kinds of file

The Skill works in two stages. Stage A maps everything; Stage B plans the week from
what the user confirmed.

| File | Stage | Purpose |
|------|-------|---------|
| `projects/<product>/brief.md` | A | The project background, as complete as you can make it. Kept and updated across runs |
| `projects/<product>/channel-map.md` | A | Each fitting channel's growth plays, leads, executable items and the user's decision on it. Kept and updated across runs |
| `projects/<product>/runs/YYYY-MM-DD/<product>-growth-playbook-YYYY-MM-DD.md` | B | This week: status, the confirmed channels in play, opportunities, rule set, D1–D7 plan, content calendar, one-off assets |
| `projects/<product>/runs/YYYY-MM-DD/<product>-growth-plan-YYYY-MM-DD.json` | B | The executable record: `snapshot`, `rules`, `content_calendar`, `assets`, the D1–D7 `plan`, and the execution `log` |

Markdown files are for people, in the user's language. The JSON file is what an agent
reads and appends to while the plan runs, and what the next run reads first.
`<product>` is a lowercase slug (e.g. `opennomos`, `northstar-notes`).

**Stage A comes first and is wide.** Do not write a weekly playbook until the user has
gone through the map's 待确认 channels. Stage B only uses channels marked 做.

## Where files go

```
projects/<product>/
  brief.md              project background (living document)
  channel-map.md        all channels: plays, leads, executable items, decision
  runs/YYYY-MM-DD/      this week's playbook.md and plan.json
  daily/YYYY-MM-DD.md   what was run and what was executed that day
  preview/index.html    Stage B only: generated, read-only workbench preview (not a source file)
```

- `brief.md` and `channel-map.md` are updated in place. Add what is new, mark what is
  out of date, keep the user's decisions; never wipe and rewrite them. Git keeps the
  history.
- A second weekly run on the same day goes in `YYYY-MM-DD-b/`, then `-c/`. Never
  overwrite an earlier run. The latest folder is the plan in force; the day's `daily`
  file says so.
- `daily/YYYY-MM-DD.md` is short and for people: which run is in force (or what was
  mapped or run today), each opportunity handled that day (`event_name`, link, what
  was done, result so far), a `## 发布` section for posts that went out (`post_id`,
  link, numbers so far), and anything changed. Handled items also go into the plan
  file's `log`; the daily file does not replace it.
- Nothing else goes in the project folder: no weekly reviews, reports or scratch files.
  The one exception is generated `preview/index.html` (from this Skill's
  `scripts/render_preview.py`), a read-only workbench written only after Stage B
  (product brief, channels, opportunities, and the execution plan). It is not
  generated at the end of Stage A. If the renderer is called on a Stage A-only
  project, it explains that no preview is written and does not write a file.
  Regenerate the workbench after Stage B files change; never treat it as source
  or write status into it.

**Avoid duplication.**
- Channel how-to, templates and leads live in `channel-map.md`. The weekly playbook
  links to a channel's section and adds only this week's specifics.
- The rule set appears in the weekly playbook and in the plan file, identical in both,
  and nowhere else. The 7-day table in the playbook says the same as the plan file's
  `plan`.
- Product facts, goal and resources live in `brief.md`; the weekly playbook restates
  the goal in one line and links to the brief.

## Writing rules (all Markdown files)

- Write **conclusions and actions**, not the research process. No meta-narration:
  never write "本轮", "本次", "工具返回", "快照", "this run", "the tool returned", "I
  searched…" in the body. (The map's "搜过什么" lines are the one place that records
  searches, briefly.)
- Keep data dated and sourced: "KD 23（Ahrefs via `seo_research`, 2026-11-09）",
  "[r/SaaS thread](https://reddit.com/r/SaaS/…), 2026-10-28".
- Put uncertainty in one place per file: the brief's "假设与待确认" section, and the
  weekly playbook's "需要你确认". One sentence per item.
- Every sentence is complete. Table cells may be short phrases, but must be readable
  alone.
- Resource figures and the growth goal come from the user or are labelled defaults
  per Part 1 — never silently invented.

## File 1 — `brief.md`

The 14 items of Part 1, each as its own heading, written as completely as the
evidence allows: growth goal, product, who pays and who uses, ICP, job to be done,
alternatives (each competitor with why switch / why not), why switch, market and
language, business model and price, stage and starting point (with numbers and
dates), owned accounts (自有账号现状, one table row per platform), resources, what has been tried (with results), and 假设与待确认. Where the
user's statement and a verified fact disagree, write both and which one the plan uses.

Start with one line `更新：YYYY-MM-DD` and keep a short `## 更新记录` at the end (one
line per run: date and what changed). No length cap; be complete, not padded.

## File 2 — `channel-map.md`

The full map of what could be done, for the user to confirm. **Go wide**: look at every
channel in Part 3; every one that fits this ICP gets a section, plus any channel
the evidence shows that Part 3 does not list. Channels you can act on without waiting
for a buyer post (directories, awesome lists, launch platforms, integration or
marketplace listings, the founder's own accounts, email, partners, and the surface
where this product is actually found or started) are included when they fit.
Never leave a fitting channel out for being slow, small or a longer path; that is
for the user to decide. Channels that don't fit are skipped with no note and no
不适用 list. Stage A needs a consistent floor for each fitting channel: why it may work, the
main play, and enough fact to support that judgment. Do not force the same
section shape, a fixed number of leads, or templates. Copy-paste templates, denser
leads and the content calendar belong in Stage B for 做 channels. No length cap.

~~~markdown
# <Product> 渠道地图

更新：YYYY-MM-DD

## 总览
| 渠道 | 状态 | 主要方案 | 线索 |
|------|------|----------|------|
| 社区（Reddit / Indie Hackers / Discord） | 做 | 回答求工具帖 | 6 |
| 目录与 awesome 列表 | 待确认 | 一次性提交 8 处 | 8 |
| …    | …    | …        | …    |

## <渠道名>

- 状态：待确认 | 做 | 不做（用户给的原因） | 以后再说（什么时候再看）
- 为什么可能有用：the evidence in one or two sentences, with links and dates.

### 增长方案
1. **<play name>** — what to do, where exactly, the mechanism (Lens H name or
   "direct channel work"), cadence, the leading metric, and a copy-paste template
   (post, reply, page outline, submission text) when there already is one.
   Templates can wait until Stage B for 做 channels.
2. …

### 自有发布
(Only where the product can post itself; see [owned-publishing.md](owned-publishing.md).)
- 适合发什么：content types that fit, one line each, with why. Real examples when you have them; no fixed count.
- 参照：any real lookalike or competitor posts you already have: YYYY-MM-DD [post](https://…) — engagement shown, what made it work. If you don't have them yet, say so; complete these for 做 channels in Stage B.
- 节奏与时间：cadence and posting window, labelled 待验证 until own data confirms it.
- 平台规矩：self-promotion and link rules, favoured formats, with the source page.

### 线索
- YYYY-MM-DD [title](https://…) — who/what, why it matters, still open or not.

### 执行项
- 一次性：`asset_id` — what, where.
- 持续：the opportunity type that would become a rule (`event_name`), and a
  suggested rhythm.

### 搜过什么
- YYYY-MM-DD `tool` / query → what came back (only where evidence was thin).
~~~

- Statuses are written in the user's language; the four values are 待确认 / 做 / 不做 /
  以后再说 (English: to confirm / do / don't / later). The `channel` field in rules,
  plan items and assets uses the channel's heading in the map, exactly.
- **状态 belongs to the user.** A new channel starts as 待确认. Only the user moves it
  to 做 / 不做 / 以后再说; record their reason in their words. Never change a status
  the user set unless they ask.
- "The team is small" or "a slower path" never drop a fitting channel. A fitting
  channel with little data stays in the map with its plays and 搜过什么, as 待确认.
- **Leads are appended**, newest first within a channel. Mark a lead that has gone
  stale (`已过期` / `已处理`) instead of deleting it.
- **On later runs**, update the map before planning: add new leads to existing
  channels, add newly found channels as 待确认, refresh plays where evidence changed,
  and update the 总览 table.

**After writing or updating the map, stop and ask.** In one short message, gather
what the user still needs to decide: any growth goal or resource item that is
still unknown or needs correction (point to `brief.md`, do not repeat its tables),
and every 待确认 channel (channel, the main play, one lead). In a few sentences,
say how the important remaining choices would change Stage B (order or emphasis),
not a matrix of every combination. Ask which channels they and the agent can do,
which not, and which later. Do not choose 做 / 不做 / 以后再说 for them. Record
the answers in the existing brief and map — no third file. Then go to Stage B.
In a non-interactive session, stop after the map and say that the weekly playbook
waits for confirmation.

## File 3 — weekly playbook (`runs/<date>/<product>-growth-playbook-<date>.md`)

Built only from channels marked 做. It is the one page to work from this week, so it
stands alone, but it does not repeat the map's how-to: it links to the channel
section and adds this week's targets. Target about 120–200 lines. Fixed skeleton
(headings in the user's language):

~~~markdown
# <Product> 本周增长 Playbook · YYYY-MM-DD

执行期 MM-DD 到 MM-DD。增长目标：<one line>（详见 [brief.md](../../brief.md)）。

## 当前阶段
- 一句话结论：where the product is and what is stuck.
- 和上次比：what changed, with the number and source (skip on a first run).
- 卡点：the first broken layer (product path, indexing, ranking/AI citation,
  off-site, execution), why, and how sure.

## 本周渠道
One line per 做 channel: what this week does there, and a link to its map section
([社区](../../channel-map.md#社区)). Every 做 channel appears, at a light cadence
if needed; the bottleneck sets order and scores, not which channels appear.
Then one sentence on the main bet for this week and why.

## 本周机会
1. **[name]** — the move and what success looks like. [key source](https://…)
2. … (as many as the 做 channels give; one most important source each)

## 目标与计量
- 本周关注：the observable signals or direction this week watches. If the user
  already gave a goal, use that; do not invent or derive monthly numbers.
- 成功定义：the exact event that counts, in this product's terms.
- 计量：the outcome numbers reported weekly, the ones that show the goal moving.
  These are outcomes, not rules.

## 规则集
```json
[ { "event_name": "...", "channel": "社区", "action_category": "opportunity",
    "description": "...", "score": 3, "mode": "weekly", "limit": { "limit_num": 8 } } ]
```
One short line per rule: why this score, and roughly why this many per week.

## 7 天计划
| Day | 处理哪类机会（规则 · 几条 · 在哪 · 怎么处理） | 一次性资产 / 准备 | 当天检查 |
|-----|-----------------------------------------------|-------------------|----------|
| D1  | handle up to N hits of `rule_a` in [place], log each | `asset_id` | hits logged |
| …   | …                                             | …                 | …        |
| D7  | review hits per rule: keep / re-score / drop  | —                 | decision written |

If the order of days does not follow the scores, say why in one line under the table.

## 内容日历
本周主题（each with its material source）, 上周回看 (one line per platform), then
one row per post: Day, 平台, 时间（待验证 until confirmed）, 形式, 主题 · 钩子,
素材（谁做、哪天前）, 下一步. Then full drafts for the first 2–3 days. Format and
rules in [owned-publishing.md](owned-publishing.md).

## 一次性资产
- `asset_id`（渠道）: what, where, which day (a broken path to first value first, if there is one).

## 本周各渠道要点
For each 做 channel, 3–8 lines: this week's specific targets (threads, keywords,
directories, creators with links), which play from the map is used, and any template
adapted for this week. Link to the map for the full how-to.

## 需要你确认
- [ ] One sentence per item: defaulted goal or resources, decisions only the founder
  can make, and any new 待确认 channels added to the map in this run.

## 来源
Grouped links (product, buyers, competitors/cases, keyword data with date).
~~~

- Every 做 channel appears in 本周渠道 and somewhere in D1–D7, as an item, a post or
  an asset. Every 做 channel the product can post to has posts in 内容日历.
- The D1–D7 `plan` in the plan JSON is the only daily plan; the table above shows the
  same thing. No channel gets its own calendar.
- Every day, D1 included, has opportunity items, usually from several channels.
  Assets and posts are added on top; they never replace a day's opportunities.
- Suggested numbers lean generous. Doing several times more than suggested is fine
  and expected when good hits turn up; never size a day small to stay safe.

## Rule set JSON

Rules describe **opportunity types**, the outside signals worth acting on for this
growth goal, in channels marked 做. They are not the founder's tasks and not funnel
metrics. Usually one or more per recurring channel.

Required fields:

- `event_name` — snake_case name of the signal, e.g. `first_users_ask_thread`,
  `competitor_replacement_thread`, `unanswered_search_question`
- `channel` — the channel's name as it appears in `channel-map.md`
- `action_category` — always `"opportunity"`
- `description` — what counts as one hit: who, where, how recent, what they say or
  search, and what disqualifies it
- `score` — how close this kind of hit is to the growth goal. Use the spread (for
  example 1–5); a hit that can move the goal this week scores higher than one
  that only teaches buyer language. Never score every rule 1.
- `mode` — `"daily"` | `"weekly"` | `"total"`: the period the limit applies to
- `limit` — `{ "limit_num": <a suggested number of hits for that period> }`. It is a
  loose, generous suggestion, not a cap or a quota: the user may go several times
  over it. Don't shrink the suggested number; no per-hit minute arithmetic.
- Do **not** include `contribution_enabled`.

Optional workbench fields (recommended — used directly by the OpenNomos Cloud workbench when synced, so each opportunity shows a readable title, clickable evidence links, and one-click copyable copy):

- `title` — concise human-readable opportunity title in the user's language
- `where` — specific subreddit, X search query, directory, or target list
- `source_urls` — array of grounded URLs discovered during research (`string[]`)
- `how` — concrete execution steps (`string[]`)
- `deliverable` — `{ "format": "reply" | "post" | "outreach" | "listing", "title"?: "...", "body": "<ready-to-copy full copy or template>" }`

A one-off action (submit to one directory, fix one listing) is an asset, not a rule:
put it in `assets` and on its day in the plan. It is a rule only when such signals keep recurring week after week (e.g.
new directories or lists that accept the product).

Example object:

```json
{"event_name":"competitor_replacement_thread","channel":"社区","action_category":"opportunity","description":"A post from the last 14 days asking for a replacement for [named competitor] after it shut down or raised prices; skip vendor self-promotion","score":4,"mode":"weekly","limit":{"limit_num":5}}
```

**Rules follow the growth goal.** Write what a hit looks like in this product's
terms. Do not put founder tasks or outcome metrics in the rules.

**The plan consumes the rules.** Each 7-day row names the rule, how many hits, where
they are found, how each is handled and that each is logged. The hits scheduled
across the week are in the same range as the rule limits;
they need not match exactly. Pure setup work may appear in
the "一次性资产 / 准备" column but should not take most of the week.

**Metrics stay separate.** Outcome numbers (whatever this product uses to see the
goal moving) go in "计量", never in the rule
set. Every rule is used by at least one row in the 7-day plan.

## The plan file (JSON)

`<product>-growth-plan-YYYY-MM-DD.json` holds a `snapshot` and five arrays: the snapshot keeps this run's status numbers, the rules say which signals
count, the content calendar lists the week's own posts, the assets list one-off work done once, the plan says how many hits of each
rule to handle and which assets to do on which day, and the log says what was
actually handled and what came of it.

```json
{
  "product": "northstar-notes",
  "growth_goal": "trial starts from search and community",
  "week_start": "2026-11-09",
  "snapshot": { "date": "2026-11-09", "bottleneck": "indexing",
    "cta_ok": false, "sitemap_urls": 24,
    "queries": [ { "q": "notion alternative for pm", "google_rank": null } ],
    "ai_questions": [ { "q": "best PM notes tool", "cited": false } ],
    "mentions": 0, "visits_30d": null, "signups_30d": null },
  "rules": [
    { "event_name": "incumbent_switch_thread", "channel": "社区", "action_category": "opportunity",
      "title": "在竞品切换求助帖中提供真实对比回复",
      "description": "…", "where": "r/ProductManagement",
      "source_urls": ["https://…"], "how": ["先回答具体痛点，再附对比页链接"],
      "deliverable": { "format": "reply", "body": "可直接复制修改的完整回复正文…" },
      "score": 4, "mode": "weekly", "limit": { "limit_num": 10 } }
  ],
  "content_calendar": [
    { "post_id": "x_build_log_d1", "opportunity_id": "incumbent_switch_thread", "channel": "X", "day": "D1", "date": "2026-11-09",
      "window": "09:00–11:00 PT（待验证）", "format": "thread + screenshot",
      "theme": "week_one_numbers", "hook": "…", "cta": "https://…?utm_campaign=…",
      "materials": ["signup chart screenshot"], "material_assets": [], "draft": "…",
      "status": "planned" }
  ],
  "assets": [
    { "asset_id": "fix_trial_cta", "channel": "产品与转化", "what": "Point guide CTAs to the trial sign-up",
      "where": "northstar.example/guides", "day": "D1" }
  ],
  "plan": [
    { "day": "D1", "date": "2026-11-09",
      "items": [ { "event_name": "incumbent_switch_thread", "channel": "社区",
                   "title": "回复 r/ProductManagement 竞品切换帖", "max_hits": 2,
                   "where": "r/ProductManagement", "how": "reply with a concrete answer",
                   "content_draft": "可直接复制发送的回复草稿…" } ],
      "assets": ["fix_trial_cta"],
      "posts": ["x_build_log_d1"],
      "prep": "Comparison page template",
      "check": "2 replies posted and logged" }
  ],
  "log": []
}
```

- `rules` is the same array as the weekly playbook's rule JSON.
- `plan` has one entry per day, D1–D7. `items[].event_name` must name a rule in
  `rules`; `max_hits` is a loose, generous suggestion; exceeding it is fine.
  Optional `title` and `content_draft` on each item (and optional `opportunity_id`
  on `content_calendar` entries) enable rich task cards, one-click copyable drafts,
  and Daily Plan ↔ Opportunity links when synced to OpenNomos Cloud.
  No minute or hour accounting in the plan.
- `snapshot` holds the date, the bottleneck, and the measures taken this run for
  this product and goal. Fields are not fixed: include what you measured, omit what
  doesn't apply, and use `null` when something was not measured. The example below
  belongs to that product; do not treat its keys as a required schema. The next run
  reuses the same measures and compares.
- `assets` holds one-off work (`asset_id`, `channel`, `what`, `where`, `day`); a plan day lists
  the `asset_id`s due that day.
- `content_calendar` holds the week's own posts (fields in
  [owned-publishing.md](owned-publishing.md)); a plan day lists the `post_id`s due
  that day in `posts`. Each `material_assets` id is an `asset_id` due on or before
  the post's day.
- `log` starts empty. While the plan is carried out, the agent appends one entry per
  opportunity handled, or one `none` entry when a day's search found nothing that
  qualifies:

```json
{ "date": "2026-11-10", "event_name": "incumbent_switch_thread",
  "status": "handled", "source_url": "https://…", "posted_at": "2026-11-08",
  "reason": "asks for a quieter note-taker; author replied today",
  "action": "reply with comparison page link", "action_url": "https://…",
  "utm": "growth_20261109_t1", "result": "", "next_check": "2026-11-13" }
```

A post that went out is logged with `post_id` instead of `event_name`, status
`published` / `moved` / `dropped`, and `result_24h` / `result_7d` filled later (see
[owned-publishing.md](owned-publishing.md)).

`status` is `handled` (acted on), `skipped` (looked at, did not qualify; say why in
`reason`) or `none` (searched, nothing qualified). A finished asset is logged the same
way with `asset_id` instead of `event_name`. Fill `result` later (the outcomes you can actually measure,
replies after 72 hours), bad outcomes included ("removed by moderator"); the next run
adjusts rules from these results. Never pad the log with old or off-target posts to hit a number.

Optionally record experiments with `track` / `log_action` and save key findings with
`memory_add` so a later session (or `get_briefing`) can follow up.
