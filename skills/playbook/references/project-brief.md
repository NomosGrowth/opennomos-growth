# Part 1 — The project brief

> Part of the `opennomos-playbook` Skill. Read in Stage A, before writing `projects/<product>/brief.md`. Back to [SKILL.md](../SKILL.md).

## Part 1 — The project brief (write this first, as completely as the evidence allows)

Before recommending anything, pin down the project. Gather from the user's input,
from the product's own public surfaces (site, docs, store listing, repo,
changelog, or whatever is actually public — prefer OpenNomos `fetch_url` when MCP
is available, otherwise ordinary web fetch or your own browser), from search, and
from competitor signals when you can get them (OpenNomos `competitor_intel
tech_stack` if MCP is available). When
a product fact is unknown and cannot be found, write down an explicit assumption and
keep going; do not stall on research gaps. If the gap does not change the business
model, whether a channel fits, or a material risk, say what is unknown and how it
affects a recommendation, then continue. If it would, bound the related
recommendation and list it in 假设与待确认. The brief is written to
`projects/<product>/brief.md` (format in [output-format.md](output-format.md),
File 1) and updated in place on later runs: add what is new, mark what changed, keep
what is still true. **The growth goal and
resource inputs are different: ask before assuming** (see "Ask once for the growth
goal and resources" below).

The brief should cover:

1. **Growth goal** — the outcome this playbook is trying to move in the next 30 days,
   in the user's words, plus a number and date if they have one, and how they will
   know it worked. Do not assume a goal they didn't state.
2. **Product** — what it is in one plain sentence, how it is used, the core
   "aha" moment, and how a new person reaches it.
3. **Who pays and who uses** — they may differ, they may be the same, or the
   product may have no price (cost may sit elsewhere). Note what is actually true.
4. **ICP** — the narrowest group that feels the problem most often and most
   painfully, described concretely (role/life situation, company size or household,
   tools they already use, where they spend time). Avoid broad demographics.
5. **Job to be done** — the situation that triggers the need ("when I ..., I want to
   ..., so I can ..."). Note the moment of need: the event that makes someone start
   searching.
6. **Alternatives** — the real competition, which is usually wider than direct
   competitors: direct competitors, adjacent tools that partially do the job,
   spreadsheets/manual work/agencies (DIY), and doing nothing. For each, note why
   someone would switch away and why they might not.
7. **Why switch** — the one-line reason this product wins for the ICP, in buyer
   language, plus any proof (numbers, testimonials, demos).
8. **Market and language** — countries/regions, languages, local platforms that
   matter, payment and trust norms (invoicing, app stores, WeChat Pay, cash on
   delivery, etc.).
9. **Business model and price** — how value and money flow, if at all: whether there
   is a price, who pays, and any other cost the user bears. This shapes which
   channels can pay back. Do not invent a price, a plan, or a margin.
10. **Stage and starting point** — e.g. pre-launch, just launched, growing, expanding,
    mature; the traction numbers that actually exist. Do not invent a user, revenue
    or traffic figure you don't have.
11. **Owned accounts (自有账号现状)** — every account the product or founder posts
    from (and platforms where the ICP is but no account exists yet): handle, size,
    posts in the last 30 days, typical engagement, best recent posts and what they
    share, what is missing in bio / pinned post / link, and a one-line judgment.
    Review each known account yourself in a reasonable scope and use what is
    readable. If a profile cannot be read, say so and mark numbers `null`, not 0.
    Follower counts and a complete last-30-days history are useful when you have
    them, not a condition for finishing the brief. Format in
    [owned-publishing.md](owned-publishing.md).
12. **Resources** — budget per month (cash for ads, tools, creators), team hours per
    week, skills on the team (can someone write, film, code, sell, speak the local
    language?), founder's personal reach.
13. **What has been tried** — channels and campaigns already attempted, what happened,
    and why the user thinks it did or didn't work.
14. **Open questions and assumptions** — what you assumed and how it would change the
    plan if wrong. In `brief.md` these go to the single "假设与待确认 /
    Assumptions to confirm" section, one sentence each, not scattered through the text.

**When the brief and what you find disagree.** The user's brief may be outdated or
incomplete: a price "not published" that the founder posted in a thread, a launch date
that differs from the store listing, a feature that isn't live, a claimed audience
that isn't visible. Use the verified fact as the working fact, and write
both down in the brief: "Brief says X; [source, date] shows Y; this plan uses Y." If
the conflict changes the strategy (a different price tier, a different platform),
list it in the open questions so the founder can correct you. Never silently overwrite
the brief, and never ignore a verified fact because the brief said otherwise.

**Ask once for the growth goal and resources, before research.** Once confirmed,
the goal decides *order and emphasis in the weekly plan* (Stage B), not which
fitting channels appear in the Stage A map. Hours, cash and team decide
*pacing*. Both must come from the user, not from you. After reading the user's
input and the product's public surfaces, check whether these are known:

1. This stage's growth goal: what should move first, in their words, and how they
   will know. Skip this item if they already said it.
2. Hours per week available for growth (and who: founder only, or a team).
3. Monthly cash budget for ads, tools and creators.
4. Team size and skills (write, design, film, code, sell, local language).
5. How money works, if that isn't already clear (a price, who pays, or that the
   product is free).
6. Any hard constraint (deadline, launch date, channels they refuse to use).

If any are missing, ask **once**, as one short numbered list in a single message, e.g.:
"开始前确认几件事（不知道可以直接说「先按默认做」）：1. 这个阶段最想先做成哪件事？用你自己的话，和能观察的数字说。
2. 每周能投入增长的时间？
3. 每月现金预算？4. 团队几个人、谁能写/拍/做开发？5. 如果有收费或成本，大概怎么计？" Skip items the user
or a public page already answered. Do not ask about anything you can look up yourself.

- If the user answers, use their goal and numbers everywhere.
- If the user says they don't know, says "just go", or the session is non-interactive
  (no way to get an answer), use a default and **label it**. For resources: "默认假设：1 位创始人，每周
  10 小时，每月现金 ≤ $300". For the goal, infer from the evidence you already have
  about this product and stage, label it as a 待确认 placeholder, and write in one
  or two sentences how the weekly plan would change if the goal is different. Do
  not narrow the Stage A map to that placeholder. Never present a default as a
  fact, never invent a margin or price, and never silently pick a canned goal.
- Never ask twice and never block on the answer beyond this one question. At the
  end of Stage A, the confirmation message only restates goal or resource items
  that are still unknown or need correction, together with the channel choices
  (see [output-format.md](output-format.md)); it is not a second full questionnaire
  and not a new document.

**The goal shapes the weekly plan, not the Stage A map.** After the user confirms
channels — and once a goal is confirmed or a labelled placeholder is in use — the
main bet, the opportunities, the rules and the Week 1 actions must serve that
same goal. Evidence still decides what is possible; the goal decides which of
those possibilities to run first. An unconfirmed goal does not drop or shrink
fitting channels in the map.

Show how the plan scales with resources in one or two sentences (what you'd add with
2× hours or $1–2k/month; what to keep at 5 hours/week). **Resource inputs decide
pacing and order, never whether an evidenced channel appears.** A fitting channel stays in the map; in the weekly plan a 做 channel gets a
slower cadence, a lighter format, or a bridge (contractor, creator, template,
screen recording instead of on-camera).
Whether a channel is done at all is the user's call. Never
drop video because you assumed the founder "isn't comfortable on camera" —
screen-recorded tutorials and voice-over demos need no face.

**The growth goal is different from resources.** It decides the order and the
scores in the weekly plan, never whether a channel appears in the map or, once the
user marked it 做, in the week. A slower channel gets a lighter cadence, not a later
week.

Write the brief to `brief.md`; `memory_add` the key points if useful.
