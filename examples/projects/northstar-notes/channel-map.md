# Northstar Notes · channel map

Updated: 2026-11-09

> Illustrative data only. Statuses are set by the founder (here: after the 2026-11-09
> confirmation). The real map has more leads per channel; this one is shortened.

## Overview
| Channel | Status | Main play | Leads |
|---------|--------|-----------|-------|
| Product and conversion | do | Point CTAs to the trial | 1 |
| SEO comparison pages | do | One page per incumbent | 4 |
| Community | do | Founder replies to switch threads | 3 |
| Free tools | do | Action-item extractor | 1 |
| Directories and listings | do | AlternativeTo, G2, Notion gallery | 3 |
| Pricing | do | Annual plan anchor | 1 |
| Newsletters and creators | to confirm | Sponsor or guest-post in PM newsletters | 2 |
| Integrations | later (after the Linear sync ships) | Linear and Notion integration listings | 1 |
| Launch platforms | later (next launch: Linear sync) | Product Hunt relaunch | — |
| Founder's LinkedIn | don't (founder: no time to post daily) | Build in public | — |
| Paid search | later (when trial-to-paid passes 15%) | Competitor-name ads | 1 |

## Product and conversion

- Status: do
- Why it may work: comparison-page CTAs lead to a waitlist, so any traffic sent now
  is lost (opened 2026-11-09).

### Growth plays
1. **Fix the trial path** — point every comparison-page CTA to the trial sign-up and
   test it end to end. Metric: trial starts from /compare.

### Leads
- 2026-11-09 [/compare CTA](https://example.com/compare) — goes to the waitlist.

### Executable items
- One-off: `fix_trial_cta` — CTAs on /compare to the trial sign-up.

## SEO comparison pages

- Status: do
- Why it may work: "[Incumbent A] alternative" ranks thin listicles on page one, KD
  12–22 (2026-11-09). A lookalike grew from 0 to 300 teams with 30 comparison pages.
  [SERP](https://example.com/serp) · [case](https://example.com/case)

### Growth plays
1. **One page per incumbent** (page factory) — side-by-side table, a "no bot in your
   call" demo GIF, price per seat, trial CTA. Up to 4 pages a week. Metric:
   impressions by day 10, trial starts from search.
   Template: H1 "[Incumbent] alternative without a bot in your meetings" → H2 "Side
   by side" → H2 "When [Incumbent] is the better choice" → H2 "Switch in 5 minutes".
2. **Turn the best page into a community post** after it ranks.

### Leads
- 2026-11-09 "[Incumbent A] alternative", KD 18, page one is listicles.
- 2026-11-09 "[Incumbent B] alternative", KD 22.
- 2026-11-09 "[Incumbent B] pricing", KD 12, rising after the price change.
- 2026-11-09 "meeting notes without bot", no volume data; autocomplete shows it.

### Executable items
- Recurring: `incumbent_alternative_query`, about 4 a week.

## Community

- Status: do
- Why it may work: PMs ask for "meeting notes without a bot joining" in
  r/ProductManagement every week, and in Lenny's Slack #tools. [thread, 2026-11-02](https://example.com/thread)

### Growth plays
1. **Answer switch threads first** — mention Northstar only when asked or when it is
   the direct answer; no link in the first reply on Reddit. About 10 a week.
   Template: "We stopped using bots in calls because [reason]. What worked: [method].
   (I build Northstar Notes, happy to share if useful.)"
2. **Answer action-item workflow questions** with the free tool once it ships.

### Leads
- 2026-11-02 [r/ProductManagement: quieter note-taker?](https://example.com/thread) — open.
- 2026-11-07 [Lenny's Slack #tools](https://example.com/thread-1) — open.
- 2026-10-20 [r/remotework thread](https://example.com/thread-2) — stale.

### Executable items
- Recurring: `incumbent_switch_thread` (about 10 a week), `action_item_workflow_ask`
  (about 5 a week after the tool ships).

## Free tools

- Status: do
- Why it may work: the lookalike's free tool brought 20% of its sign-ups. [case](https://example.com/case)

### Growth plays
1. **Action-item extractor** — paste notes, get owners and due dates; sign-up wall
   only on export. Metric: 100 uses and 10 sign-ups in week 1.

### Leads
- 2026-11-09 the lookalike's tool page ranks for "meeting action items template".

### Executable items
- One-off: `ship_extractor` — one page on northstar.example/tools.

## Directories and listings

- Status: do
- Why it may work: AlternativeTo lists both incumbents with 200+ likes each, and the
  Notion template gallery is where the ICP looks for meeting templates (2026-11-09).

### Growth plays
1. **List once, keep current** — AlternativeTo as an alternative to both incumbents,
   a G2 profile, a Notion gallery template that exports to Northstar.

### Leads
- 2026-11-09 [AlternativeTo: Incumbent A](https://example.com/alt-a)
- 2026-11-09 [G2 category](https://example.com/g2)
- 2026-11-09 [Notion template gallery](https://example.com/notion)

### Executable items
- One-off: `list_alternativeto`, `list_g2`, `notion_template`.

## Pricing

- Status: do
- Why it may work: Incumbent B now costs $20 per seat (2026-10). [pricing](https://example.com/pricing)

### Growth plays
1. **Annual anchor** — show the annual price next to Incumbent B's per-seat price.
   Metric: 2 of the next 10 paid teams choose annual.

### Executable items
- One-off: `annual_anchor` — one line on the pricing page.

## Newsletters and creators

- Status: to confirm
- Why it may work: two PM newsletters review tools monthly and accept sponsors from
  $150 (2026-11-09).

### Growth plays
1. **Small sponsor test** — one $150 slot, a trial link with UTM; kill if fewer than
   5 trial starts.
2. **Guest post** — "How we run meetings without a bot", free.

### Leads
- 2026-11-09 [PM newsletter A, sponsor page](https://example.com/news-a)
- 2026-11-09 [PM newsletter B, tool reviews](https://example.com/news-b)

### Executable items
- One-off: one sponsor slot or one guest post.

### Searched
- 2026-11-09 `creator_lookup` YouTube "product manager meeting notes" → only
  general productivity channels.

## Integrations

- Status: later (after the Linear sync ships)
- Why it may work: Linear's integration directory lists two note-takers.

### Leads
- 2026-11-09 [Linear integrations](https://example.com/linear)

## Launch platforms

- Status: later (next launch node: the Linear sync)
- Why it may work: the 2026-06 launch brought about 40 sign-ups.

### Growth plays
1. **Relaunch with the Linear sync** — 14-day warm-up, Product Hunt plus Show HN.

## Founder's LinkedIn

- Status: don't (founder: no time to post daily)

## Paid search

- Status: later (when trial-to-paid passes 15%)
- Why it may work: Incumbent B has run the same ad for 9 months. [ad library, 2026-11-09](https://example.com/ads)
