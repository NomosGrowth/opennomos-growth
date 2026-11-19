# Part 2 — Judgment lenses

> Part of the `opennomos-playbook` Skill. Read while researching (Lens A–G) and before the mechanism pass (Lens H). Back to [SKILL.md](../SKILL.md).

## Part 2 — Judgment lenses (use in any order, revisit as you learn)

These are the questions that, in practice, separate a playbook that works from a
generic one. You do not have to answer all of them; you do have to answer the ones
that matter for this product with evidence.

Research should serve the growth goal from Part 1. Spend more effort on the
places and questions that would move that goal. Still run a full channel sweep
so you do not miss a stronger path.

### Lens A — Where do buyers already discuss this problem, and in what words?

- Search for the **problem**, not the product category. People rarely say "I need a
  CRM"; they say "how do you keep track of clients without losing follow-ups".
- Try several phrasings, including complaints ("X is so slow", "hate doing Y"),
  requests ("any tool for ..."), comparisons ("A vs B"), and alternatives
  ("[competitor] alternative"). Search in the local language for each market.
- Tools: `search_signals` across `reddit`, `x`, `web`, and for Chinese-speaking
  markets `xiaohongshu`, `zhihu`, `weibo`; `collect_feedback` on competitor apps and
  YouTube reviews; `seo_research keyword_suggestions` for how they phrase searches.
- Record: named communities/subreddits/hashtags/groups, how active they are, recurring
  pains, exact phrases buyers use (these become hooks, headlines and keywords), and
  who the trusted voices are in those threads.
- Evidence for a channel = you saw buyers there, recently, in meaningful numbers,
  talking about this problem.

### Lens B — What specific move made lookalike products work?

- Lookalike = similar buyer, price point, product type or market, not necessarily the
  same industry.
- Tools: `list_case_tags` then `search_growth_cases` (combine product_type + geo,
  then try industry + channels, then loosen), `get_growth_case` to read full cases;
  `search_signals web` and `fetch_url` for founder interviews, "how we got our first
  1,000 users" posts, teardown articles; `news_search hackernews_trending` for launch
  stories.
- For each useful case extract: the starting point, the specific move (format, hook,
  partner, timing, artifact, offer), the numbers, why it worked in that context, and
  whether that context matches this product. Discard moves whose success depended on
  something this product lacks (an existing audience, a big budget, a viral network
  effect).
- Pay attention to disagreement: if one case says "ads killed us" and another says
  "ads from day one", find what differed (price point, payback, creative capacity).

### Lens C — Where do competitors spend, and where are the gaps?

- Tools: `competitor_intel facebook_ads`, `google_ads_advertisers`, `google_ads` for
  paid presence, creatives, offers and how long ads have run (long-running ads are
  likely profitable); `competitor_intel tech_stack` for tools (email, analytics,
  affiliate, chat); `seo_research serp` for who owns the important queries;
  `ai_visibility` for who AI assistants recommend; `creator_lookup` for which
  creators have covered competitors.
- Gaps are often more valuable than imitation: queries nobody serves well, a
  language/market competitors ignore, a community where no competitor is present, a
  complaint in reviews that this product solves.
- Note what competitors do that this product cannot match (budget, brand), and if you
  still pick a fight on their ground, say why it can be won.

### Lens D — What are the local platforms and norms for each market?

Never assume the US stack. For each target market check where discovery, trust and
purchase actually happen. Some starting points to verify, not assume:

- **China**: 小红书 for discovery and reviews (especially consumer, beauty, travel,
  education, tools for professionals), 知乎 for considered purchases and expertise,
  微信 (公众号, 视频号, 社群, 私域 via 企业微信) for retention and repeat sales, 抖音/
  快手 for short video and livestream commerce, B站 for younger and tech audiences,
  微博 for news and celebrity moments, 即刻/少数派/V2EX for indie and tech products,
  Tmall/JD/Pinduoduo for e-commerce. Google, Reddit, Facebook, X are not reachable for
  most users.
- **Japan**: X is very strong; LINE for messaging and CRM; note/Qiita/Zenn for
  content and developer audiences; strong trust in reviews, media coverage and
  detailed documentation; Japanese-language support matters.
- **Korea**: Naver (search, blogs, cafes), KakaoTalk channels, YouTube, Instagram.
- **LATAM**: WhatsApp for sales and support, Instagram and TikTok, Mercado Libre for
  commerce, local payment methods (Pix, OXXO, boleto), Spanish vs Portuguese.
- **India / SEA**: WhatsApp, YouTube in local languages, Instagram, price
  sensitivity, UPI/e-wallets; LINE in Thailand, Zalo in Vietnam, Shopee/Lazada/
  Tokopedia for commerce.
- **Africa**: WhatsApp, mobile money, low-bandwidth experience, radio and community
  agents in some markets.
- **Europe**: language per country, GDPR, local review sites and marketplaces.

Tools: `search_signals` in local language, `creator_lookup` on local platforms,
`seo_research serp` for local queries, `search_growth_cases` filtered by `geo`.

### Lens E — What is the moment of need, and what can ride on it?

- Seasonal moments (tax season, back to school, 618/双11, Black Friday, new year
  resolutions), life events (moving, new job, a baby), business events (fundraise,
  hiring, audits, platform policy changes), technology moments (new model release,
  API change).
- Tools: `news_search news`, `hackernews_trending`, `github_trending`;
  `seo_research keyword_suggestions` for seasonal queries.

### Lens F — What does the product itself make shareable or sticky?

- Outputs users show others, collaboration invites, public pages, embeds, templates,
  free tools. Built-in brand surfaces (footer credit, badge, watermark, share card)
  are covered under referral-viral — ask whether they need Week 1 work, not only a
  metric line.
- Check reviews (`collect_feedback`) for moments users rave about: hooks for referral,
  UGC and creators.
- If activation or retention is broken (reviews say "confusing", "uninstalled after a
  day"), say so: acquisition on top of a leaky product is a risk to flag.

### Lens G — What can this team actually execute?

- Match every recommendation to the brief's budget, hours and skills. A team with no
  video skills and 5 hours a week should not get a "post 3 TikToks a day" plan unless
  you also show how (creators, templates, repurposing).
- Distinguish cheap, fast tests from slow compounding assets, and label them.
- Limited resources change the *order and size* of work, not the list of channels. If
  the team can't do something yet, say what bridge makes it possible or when in the
  sequence it starts; do not delete it.

### Lens H — Which growth mechanisms could apply here?

Channels are *where*; mechanisms are *the engine running inside a channel*. Small
products that grew fast usually ran one or more of the mechanisms below. Consider each
one for this product. None is required; none is a gate. The point is to avoid silently
forgetting an engine that the category commonly relies on. For each, the questions
are: is there evidence it fits this product, market and team? If yes, what would it
look like concretely here? If no, what is the one-line reason?

1. **Matrix / programmatic SEO (page factories).**
   One URL pattern multiplied by many jobs, inputs, platforms, file types, use cases,
   integrations or competitors, each page genuinely useful on its own. Typical for
   utilities and editors (a background-removal tool with pages per marketplace image
   rule, per object type, per output format; a transcription tool with pages per file
   length, source platform, language, profession), generators, converters,
   calculators, directories and data products. Ask: what is the pattern, what are the
   parameters, where does each page's unique value come from (a working embedded tool,
   real data, specific rules), how do pages link to each other, and how many can the
   team ship per week without becoming thin content?

2. **Launch heat (pre-launch and re-launch warmup).**
   Launch platforms amplify momentum that already exists; they rarely create it. Heat
   comes from real relationships built in the one to four weeks before launch day: a
   Coming Soon or waitlist page, people who already use or tested the product, small
   communities where the founder is a known member, direct messages to people who
   asked for exactly this, early reviewers lined up with access. This applies to the *first* launch and to a later launch (a major feature, a
   new market, a new pricing plan, an integration) when there is a node worth
   warming. If the product already launched and there isn't one now, say so in one
   line; do not invent a warmup or treat "already launched" as a required 14-day
   table.

3. **Pricing anchor as a growth lever.**
   When a comparable price or cost would change someone's choice, it can be the
   hook — in a comparison, a post, or an opener. If there isn't one, skip this
   lever. Don't promise a paid feature in a free experience, or invent a price
   the product doesn't have.

4. **Paid amplification after organic signal (with an explicit gate).**
   "No ads before product-market fit" and "ads from day one" are both sometimes right.
   The useful middle: state the signal that would justify a small paid test (a launch
   that converted, a post or creative that outperformed, a comparison page with a good
   conversion rate, a stable trial-to-paid rate), the network that fits (search on
   competitor and problem terms, Meta/TikTok with the creative that already won
   organically, LinkedIn for high-value B2B, creator whitelisting), a starting budget,
   and the kill metric. Don't forbid paid forever when lookalikes in the category scaled
   on it; don't recommend it without a gate either.

5. **Free micro-tools and lead magnets.**
   Small, standalone, free tools that solve one narrow sub-job for the ICP and rank or
   get shared on their own: a post-hook generator or headline checker for a
   personal-brand tool, a speed-to-lead calculator for a sales agent, a file-length
   checker for a transcription tool, a marketplace image-compliance checker for a
   photo editor. Each one is an indexable page, a shareable link and a natural on-ramp
   to the paid product. Also templates, checklists, swipe files and benchmark reports.

6. **Founder-led outbound for first revenue.**
   Especially when deal value is meaningful, the buyer is identifiable, or the product
   is literally "hand us your list / your pipeline". The founder personally contacts a
   tight list of people with a visible trigger, using the product's own output as the
   opener where possible (a recorded walkthrough on the prospect's own site, a sample
   result on their own data). Include the money threshold that defines a good fit
   (only accounts where one customer is worth enough to justify the product), so the
   list is filtered before the script.

7. **Demo-trust media (long demos and walkthroughs).**
   Products that must be seen to be believed — agents acting on someone's behalf,
   complex editors, anything where buyers fear errors — benefit from long-form,
   honest walkthroughs: YouTube videos of a real end-to-end run, screen recordings of a
   setup, recorded live sessions, side-by-side output comparisons. These build trust
   with sceptical buyers, rank on YouTube search for "how to …" and "[category] demo",
   and become the asset every other channel links to.

8. **Proof → referral loop.**
   Once a few customers get a result, systematically collect proof (numbers, quotes,
   before/after, screenshots with permission), turn it into case pages and posts, and
   ask satisfied customers for referrals with an incentive that matches the value
   (credits, months free, revenue share for consultants and agencies). This matters
   most for high-ticket, trust-heavy and emotionally visible products, and for any
   category where buyers ask "who else uses this?"

Mechanisms combine with channels: matrix SEO lives in seo, launch heat in
launch-platforms and community-forums, pricing anchors show up in seo comparison
pages, paid-ads creative and outbound openers, and so on. The channel sections in Part
3 describe each in more depth.
