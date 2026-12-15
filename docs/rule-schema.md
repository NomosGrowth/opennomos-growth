# Rules, plan and log

The Playbook Skill writes a plan file next to each weekly playbook:
`<product>-growth-plan-YYYY-MM-DD.json`. It has a `snapshot` of status numbers and five arrays; rules, plan and log are
tied together by `event_name`, own posts by `post_id`, and assets by `asset_id`:

| Array | Answers | Written by |
| --- | --- | --- |
| `snapshot` | Status numbers this run measured for this product and goal, plus the bottleneck | the Skill, once per run; the next run compares |
| `rules` | Which outside signals count as an opportunity, how much each is worth, how many the team can handle | the Skill, once per run |
| `content_calendar` | The product's own posts this week: platform, day, posting window, format, theme, hook, CTA, materials | the Skill, once per run |
| `assets` | One-off work that keeps paying off (the conversion fix, a listing, a launch), each with its `channel` | the Skill, once per run |
| `plan` | On each of D1–D7, roughly how many hits of which rule to handle, where and how | the Skill, once per run |
| `log` | What was actually handled each day, and what came of it | the agent, one entry each time the user reports one |

The weekly playbook shows the same `rules` array and the same D1–D7 plan as a table,
and the same `content_calendar` as its content calendar table.
Rules, plan items, posts and assets carry a `channel` that matches a section in
`projects/<product>/channel-map.md`; only channels marked `do` (or `做` in Chinese) there are used.
Example: [northstar-notes-growth-plan-2026-11-09.json](../examples/projects/northstar-notes/runs/2026-11-09/northstar-notes-growth-plan-2026-11-09.json).

## Rules

Rules match the opportunity event shape used by OpenNomos:

```json
{
  "event_name": "incumbent_switch_thread",
  "channel": "Community",
  "action_category": "opportunity",
  "description": "A post from the last 7 days where a remote product team wants to leave a named AI note-taker; author still replying; skip vendor self-promotion",
  "score": 4,
  "mode": "weekly",
  "limit": { "limit_num": 10 }
}
```

A rule describes an **opportunity type**: a kind of outside signal worth acting on
for the project's growth goal. It is not a task for the founder and not a funnel
metric; activation, retention and paid numbers are reported separately. A one-off
action (submitting to one directory) is an asset, not a rule.

- `event_name`: snake_case identifier
- `channel`: the channel's name as written in `channel-map.md` (a `do` channel)
- `action_category`: always `opportunity`
- `description`: what counts as one hit: who, where, how recent, what disqualifies it
- `score`: points per hit, set by how close this kind of hit is to the growth goal; not all the same
- `mode`: `daily` | `weekly` | `total`
- `limit.limit_num`: a loose, generous suggested number of hits for that period; not a cap, and going several times over is fine
- Do **not** include `contribution_enabled`

Optional workbench fields (recommended for richer display when synced to OpenNomos Cloud):

- `title`: short human-readable title in the user's language
- `where`: concrete target platform, community, or search query
- `source_urls`: array of grounded URLs discovered during research
- `how`: concrete step-by-step execution bullets (`string[]`)
- `deliverable`: `{ "format": "reply" | "post" | "outreach" | "listing", "title"?: "...", "body": "<ready-to-copy copy>" }`

## Plan

One entry per day. Each item names a rule; `max_hits` is a loose, generous suggestion;
exceeding it is fine. No minute or hour accounting.

```json
{ "day": "D1", "date": "2026-11-09",
  "items": [ { "event_name": "incumbent_switch_thread", "channel": "Community",
               "title": "Reply to competitor-switch threads in r/ProductManagement",
               "max_hits": 2, "where": "r/ProductManagement",
               "how": "reply with a concrete answer",
               "content_draft": "Ready-to-copy reply draft…" } ],
  "assets": [], "posts": ["x_build_log_d1"],
  "prep": "Comparison page template",
  "check": "2 replies posted and logged" }
```

`title` and `content_draft` on plan items (as well as `opportunity_id` on `content_calendar` posts) are optional and fully backward-compatible; when present, the OpenNomos Cloud workbench renders one-click copyable drafts and links daily tasks directly to their parent opportunity.

## Content calendar

One object per own post. Full guidance is in the Skill's
[owned-publishing reference](../skills/opennomos-playbook/references/owned-publishing.md).

```json
{ "post_id": "x_build_log_d1", "channel": "X", "day": "D1", "date": "2026-11-09",
  "window": "09:00–11:00 PT (unverified)", "format": "thread + screenshot",
  "theme": "week_one_numbers", "hook": "…", "cta": "https://…?utm_campaign=…",
  "materials": ["signup chart screenshot"], "material_assets": [], "draft": "…",
  "status": "planned" }
```

- `post_id`: snake_case, unique in the week; listed in that day's `posts` in `plan`
- `channel`: the channel's name in `channel-map.md` (a `do` channel)
- `window`: posting window; labelled `unverified` (or `待验证` in Chinese) until the account's own results confirm it
- `materials`: what has to be made for the post; `material_assets` names `asset_id`s due on or before `day`
- `status`: `planned` when written; what happened goes in `log`

## Log

Starts empty. One entry per opportunity looked at, or one `none` entry for a search
that found nothing that qualifies. `status` is `handled`, `skipped` or `none`; `result`
is filled in later.

```json
{ "date": "2026-11-10", "event_name": "incumbent_switch_thread", "status": "handled",
  "source_url": "https://…", "posted_at": "2026-11-08",
  "reason": "asks for a quieter note-taker; author replied today",
  "action": "reply with comparison page link", "action_url": "https://…",
  "utm": "growth_20261109_t1",
  "result": "3 visits, 1 trial start after 72h", "next_check": "2026-11-13" }
```

A published post is logged with `post_id`, `status` `published` / `moved` /
`dropped`, `action_url`, and `result_24h` / `result_7d` (views, replies, reposts,
clicks, and any outcome tied to the goal; `null` when not measured). A finished asset is logged the same way
with `asset_id`. Record bad results too
("removed by moderator"). The next run reads this log first and adjusts rules from
the results, not from how much was done.

## Compatibility caveat

The rule shape is the published Playbook Skill contract. Compatibility with every historical execution endpoint should still be verified against the live executor before treating it as fully production-settled for all legacy projects.
