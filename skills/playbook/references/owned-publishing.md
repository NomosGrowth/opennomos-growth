# Part 6 — Owned publishing: accounts, content calendar, post results

> Part of the `opennomos-playbook` Skill. Read in Stage A when writing the brief's
> 自有账号现状 and each channel's 自有发布 play, and in Stage B before writing the
> 内容日历. Back to [SKILL.md](../SKILL.md).

Rules catch outside signals. Owned publishing is the other half of the week: what the
product's own accounts post, when, in what form, and which materials have to be
made first. Both live in the same D1–D7 plan. The user (or their team) publishes;
the agent drafts the posts, prepares the materials and reads the results.

## Stage A — 自有账号现状 (in `brief.md`)

For every platform where the product or founder has, or could reasonably have, an
account, write one row. Actually review the account: open the profile when you
can, and use a readable bio, pinned post or recent visible posts. Prefer OpenNomos
tools when they are available (`fetch_url`, `creator_lookup x_profile` /
`xiaohongshu_search` / `tiktok_creator`); otherwise use public pages, platform
search, or your own browser. Call `browser_guidance` only if you already tried
OpenNomos `fetch_url` and it failed. Never guess numbers. Listing a URL without
opening it or trying an equivalent public path is not a review.

| Field | What to write |
|-------|---------------|
| 平台与账号 | platform, handle, link; whose account (product, founder, team member) |
| 规模 | followers / subscribers / members, with the date checked |
| 最近 30 天 | posts in the last 30 days and the dates of the last 3 |
| 互动 | typical replies, reposts, likes or views on recent posts (a range, not an average you computed from 2 posts) |
| 表现最好的内容 | the recent posts that did best, with links when they could be read, and what they have in common (format, topic, hook) |
| 账号底子 | bio, pinned post, avatar/banner, link in bio, UTM on that link: what is missing or wrong |
| 判断 | one sentence: keep as main account, light cadence, fix first, or open (and why) |

- A platform with no account still gets a row when the ICP is there; 判断 says
  whether opening one is worth it. Opening an account is the user's call, recorded as
  a 待确认 item.
- If an account cannot be read, say so in the row; mark numbers `null`, not 0.
  A missing follower count or incomplete 30-day history does not block Stage A;
  write the unknown and whether it changes the 判断. Do not claim every
  platform can be read, and do not invent activity or inactivity from unread data.
- Note which accounts the user can post from and who writes or films (from the
  resources question). This decides formats, not whether a channel appears.

## Stage A — 自有发布 per channel (in `channel-map.md`)

In every channel section where the product can post itself (X, LinkedIn, Reddit
own-subreddit or profile posts, Indie Hackers posts, blog, newsletter, YouTube,
short video, 小红书, 公众号, 即刻, and so on), add a `### 自有发布` block next to the
growth plays:

- **适合发什么**: content types that fit this channel and this ICP (for example a
  build log with numbers, before/after demo clip, teardown thread, tutorial,
  customer story, changelog note, opinion on a category moment). One line each,
  with why. Real examples when you have them; no fixed count.
- **参照**: real posts from lookalike or competitor accounts that did well here,
  when you have them, each with link, date and the visible engagement. Say what
  made them work. If you do not have them yet, say so — complete these for 做
  channels in Stage B. Prefer OpenNomos `search_signals` / `creator_lookup` when
  MCP is available; otherwise use public platform search and `site:` queries.
- **节奏与时间**: a suggested cadence and posting window. Base the window on the
  account's own best posts if it has data, otherwise on when the ICP's region is
  awake and the reference posts went out; label it `待验证` until the account's own
  results confirm it. Never quote a generic "best time to post" statistic as fact.
- **平台规矩**: self-promotion rules, link rules, formats the platform favours
  (native video, carousels, no external links in the first post) from the
  platform's or community's own pages.

Content ideas that keep recurring become themes in Stage B; one-off pieces (a launch
thread, a pinned post rewrite) are `assets`. For channels marked 做, Stage B is
where you add any missing real reference posts, a copy-paste template when there
is one, and the executable content calendar.

## Stage B — 内容日历 (weekly playbook + plan JSON)

Only for channels marked 做. Write it after the snapshot and the rules, so the
week's content uses the same evidence.

1. **Read last week's post results first.** From the previous plan's `log` entries
   with `post_id`, compare 24-hour and 7-day numbers by theme, format, time and
   platform. Repeat what moved the goal or got a real response; change or drop what got
   nothing. Say the change in one line per platform.
2. **Pick 2–3 themes for the week.** Each theme comes from real material that
   exists this week: a product change or changelog line, a number from the
   execution log, a buyer question the rules caught, a competitor or category event
   (with date), a case from the library. Write the source next to each theme. No
   theme without material.
3. **Schedule the posts.** Every 做 channel the product can post to gets posts at
   the cadence from the map (light is fine; a channel is never dropped). Each post:
   platform, day, posting window, format, theme, a one-line hook, a clear next
   step, and the materials it needs. Spread posts so most days have at
   least one, without crowding one platform.
4. **List the materials.** Each screenshot, screen recording, chart, image, demo
   clip or long draft is a material with an owner (agent drafts / user records) and
   a due day before the post. Reusable or bigger materials (a demo video, a
   template, a data chart) are `assets`; small ones stay in the post's
   `materials` list.
5. **Draft the copy.** For the first 2–3 days, write the full post text in the
   weekly playbook (or a short draft per post in the plan JSON `draft`). Later days
   may have the hook only; the agent drafts them the day before.

### Plan JSON: `content_calendar`

An array next to `rules` and `assets`. One object per scheduled post:

```json
{ "post_id": "x_build_log_d2", "channel": "X", "day": "D2", "date": "2026-11-17",
  "window": "09:00–11:00 PT（待验证）", "format": "thread, 5 posts + 1 screen recording",
  "theme": "gummysearch_migration", "hook": "GummySearch shuts down for LTD users on 11-30. Here is how I moved my Reddit research to an agent.",
  "cta": "https://example.com/compare?utm_source=x&utm_campaign=growth_20261116",
  "materials": ["screen recording of one search → reply draft", "before/after table"],
  "material_assets": ["workflow_demo"], "draft": "", "status": "planned" }
```

- `post_id` snake_case and unique in the week; `channel` is the channel's heading in
  `channel-map.md`, exactly; `day` is D1–D7 and matches `date`.
- `material_assets` names `asset_id`s that must be done on or before `day`.
- `status` is `planned` in the file as written; the result goes in `log`, never
  by editing the calendar.
- Each plan day lists its posts in `posts` (the `post_id`s due that day), next to
  `items` and `assets`. Opportunity items stay on every day; posts are added on top.

### Weekly playbook: `## 内容日历`

Placed after `## 7 天计划`:

~~~markdown
## 内容日历
本周主题：1) <theme> — 素材来源 [link]; 2) …
上周回看：X 上 build log 7 天 12 次点击，教程 0 次；本周多做 build log。（first run: skip）

| Day | 平台 | 时间 | 形式 | 主题 · 钩子 | 素材（谁做、哪天前） | CTA |
|-----|------|------|------|-------------|----------------------|-----|
| D2  | X    | 09:00–11:00 PT（待验证） | thread + 录屏 | gummysearch_migration · "…" | 录屏（用户，D1）| 比较页 UTM |

### 前几天的草稿
**x_build_log_d2**
<full post text>
~~~

The table and `content_calendar` say the same thing; the D1–D7 table's assets
column also shows the materials due that day.

## While the week runs — post log and review

When the user says a post went out, append a `log` entry with `post_id` instead of
`event_name`:

```json
{ "date": "2026-11-17", "post_id": "x_build_log_d2", "status": "published",
  "action_url": "https://x.com/…/status/…", "posted_at": "2026-11-17T09:40-08:00",
  "result_24h": { "views": null, "replies": null, "reposts": null, "clicks": null, "signups": null },
  "result_7d": null, "next_check": "2026-11-18" }
```

- `status` is `published`, `moved` (new day in `reason`) or `dropped` (say why).
- Fill `result_24h` and `result_7d` from the platform's own analytics, the post
  page, or outcome numbers the user shares; `null` means not measured. Keep the
  platform counts you have, and any outcome tied to the goal. Bad results are
  logged too.
- The day's `daily/YYYY-MM-DD.md` gets a `## 发布` section: each post, link, and
  the numbers so far.
- Next week's Stage B starts from these entries (step 1 above) and updates the
  brief's 自有账号现状 numbers.
