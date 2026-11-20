# Northstar Notes · weekly growth playbook · 2026-11-09

> Illustrative data only. Northstar Notes is not a real customer project.

Week of 11-09 to 11-15. Growth goal: more trial starts from search and community, then
new paying teams (see [brief.md](../../brief.md)).

## Current stage

- **In one sentence:** a working product and 14 paying teams, but new visitors cannot
  start a trial and almost nobody finds it in search.
- **Since last time:** first run, no earlier snapshot to compare.
- **Bottleneck:** the product path. The comparison-page CTA leads to a waitlist
  (opened 2026-11-09), so traffic sent now is lost. Fixing it is D1.

## Channels this week

- [Product and conversion](../../channel-map.md#product-and-conversion): fix the trial CTA on D1.
- [SEO comparison pages](../../channel-map.md#seo-comparison-pages): 4 incumbent pages.
- [Community](../../channel-map.md#community): about 8 founder replies.
- [Free tools](../../channel-map.md#free-tools): ship the extractor on D5.
- [Directories and listings](../../channel-map.md#directories-and-listings): AlternativeTo and G2 on D3.
- [Pricing](../../channel-map.md#pricing): annual anchor on D6.

Main bet: comparison pages plus founder replies, because buyers already name the
incumbents they want to leave and the founder can write both.

## Opportunities this week

1. **Comparison pages for named incumbents** — 4 pages; success is 2 showing
   impressions by day 10. [SERP, 2026-11-09](https://example.com/serp)
2. **Founder replies to switch threads** — success is 5 trial starts from replies by
   day 14. [r/ProductManagement thread, 2026-11-02](https://example.com/thread)
3. **Free action-item extractor** — 100 uses and 10 sign-ups in its first week. [case](https://example.com/case)
4. **Listings next to the incumbents** — AlternativeTo and G2 send their first
   referral visits. [AlternativeTo](https://example.com/alt-a)
5. **Annual plan anchor** — 2 of the next 10 paid teams choose annual. [pricing](https://example.com/pricing)

## Goal and metrics

- **This week's focus:** more trial starts from search and community, then new
  paying teams (from the brief). Watch whether the trial CTA is fixed, whether the
  first comparison pages get impressions, and whether founder replies produce trial starts.
- **Activation:** a team shares one meeting's action items with a teammate within 72
  hours of sign-up.
- **Reported weekly (not rules):** trial starts by source, activated teams, new
  paying teams.

## Rule set

```json
[
  {
    "event_name": "incumbent_switch_thread",
    "channel": "Community",
    "action_category": "opportunity",
    "description": "A post from the last 7 days in r/ProductManagement or Lenny's Slack where a remote product team says it wants to leave a named AI note-taker or asks for quieter meeting notes; the author is still replying; skip vendor self-promotion",
    "score": 4,
    "mode": "weekly",
    "limit": { "limit_num": 10 }
  },
  {
    "event_name": "incumbent_alternative_query",
    "channel": "SEO comparison pages",
    "action_category": "opportunity",
    "description": "An \"[incumbent] alternative\" or \"[incumbent] vs\" query with measured US search demand where page one has no honest side-by-side; one hit per query",
    "score": 3,
    "mode": "weekly",
    "limit": { "limit_num": 4 }
  },
  {
    "event_name": "action_item_workflow_ask",
    "channel": "Community",
    "action_category": "opportunity",
    "description": "A public question about turning meeting notes into a task list, in a community where linking a free tool is allowed",
    "score": 2,
    "mode": "weekly",
    "limit": { "limit_num": 5 }
  }
]
```

- `incumbent_switch_thread` scores highest because these posters can start a trial this week; about 10 a week is a comfortable pace.
- `incumbent_alternative_query` turns into a page; 4 a week is the writing capacity once the template exists.
- `action_item_workflow_ask` brings tool users first and sign-ups second; 5 a week once the tool ships.

## 7-day plan

| Day | Opportunities to handle (rule · how many · where · how) | One-off assets / prep | Check today |
| --- | --- | --- | --- |
| D1 | Reply to 2 `incumbent_switch_thread` hits in r/ProductManagement and Lenny's Slack; log each | `fix_trial_cta`; comparison page template | 2 replies posted, each logged |
| D2 | Handle 2 `incumbent_alternative_query` hits: publish "[Incumbent A] alternative" and "[Incumbent B] alternative" | — | 2 pages live, submitted to Search Console |
| D3 | Reply to 3 `incumbent_switch_thread` hits; log each | `list_alternativeto`, `list_g2` | 3 replies logged, listings submitted |
| D4 | Reply to 3 `incumbent_switch_thread` hits | Developer builds the extractor | tool works on 5 real notes |
| D5 | Answer 3 `action_item_workflow_ask` hits with the extractor link | `ship_extractor` | uses, sign-ups |
| D6 | Handle 2 more `incumbent_alternative_query` hits (pages 3–4); answer 2 `action_item_workflow_ask` hits | `annual_anchor` | pages live |
| D7 | No new hits | Review the log per rule against trial starts: keep, re-score or drop each rule | decision written per rule |

Pages come on D2 before most replies so replies have something to link to.

## One-off assets

- `fix_trial_cta` (Product and conversion): CTAs on northstar.example/compare to the trial sign-up, D1.
- `list_alternativeto`, `list_g2` (Directories and listings): list as an alternative to both incumbents, D3.
- `ship_extractor` (Free tools): one page on northstar.example/tools, D5.
- `annual_anchor` (Pricing): annual price next to Incumbent B's per-seat price, D6.

## This week per channel

- **SEO comparison pages:** Incumbent A and B pages first (KD 18 and 22), then
  "[Incumbent B] pricing" and "meeting notes without bot". Template in the map.
- **Community:** start with the open threads listed in the map; no link in the first
  Reddit reply; Lenny's Slack allows a link when asked.
- **Directories:** reuse the comparison table as the AlternativeTo description.

## Please confirm

- [ ] Default: up to $200 a month, no paid ads.
- [ ] Is a 70% gross margin right? It decides whether creator rev-share can pay back.
- [ ] May we name incumbents on comparison pages?
- [ ] Newsletters and creators is still "to confirm" in the map: do, don't, or later?

## Sources

- Product: [site](https://example.com) · [pricing](https://example.com/pricing)
- Buyers: [r/ProductManagement thread, 2026-11-02](https://example.com/thread)
- Competitors and cases: [SERP, 2026-11-09](https://example.com/serp) · [ad library](https://example.com/ads) · [lookalike case](https://example.com/case)

Plan file: [northstar-notes-growth-plan-2026-11-09.json](northstar-notes-growth-plan-2026-11-09.json)
