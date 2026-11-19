# Part 3 — Channel knowledge

> Part of the `opennomos-playbook` Skill. Read the section for each channel you research or write up. Back to [SKILL.md](../SKILL.md).

## Part 3 — Channel knowledge

For every channel below (a starting set, not a complete one — add any channel the
evidence shows): what tends to work, concrete tactics, how to research it
(with OpenNomos tools when they are available, otherwise public sources), what
counts as **evidence of fit**, and, where the product can post
itself, an **Own publishing** line (format and cadence for that channel's
`### 自有发布` block and the weekly content calendar; see
[owned-publishing.md](owned-publishing.md)). Include a channel in the
map whenever you find such evidence for this product; skip it without a note when
there is no sign of the ICP and nothing to act on. The library's
`channels` tags use the same names, so you can search cases per channel.

### social-x-linkedin (X / Twitter, LinkedIn, Threads, Bluesky)
- Works for: B2B, developer tools, indie/AI products, founder-led brands, Japan (X).
- Tactics: founder building in public with real numbers; threads breaking down a
  problem the ICP has, ending with the product as one option; replying thoughtfully in
  big accounts' threads where buyers gather; short demo clips; posting customer wins;
  LinkedIn carousels and text posts from the founder's personal profile (outperform
  company pages); engaging with comments in the first hour.
- **Build in public as a live or recorded process.** For a solo or small technical
  team at cold start, consider streaming or recording the actual work: live coding or
  design sessions (Twitch, YouTube Live, X live), weekly build logs with screen
  recordings, public experiments with real numbers, "I shipped X this week" clips.
  It turns development time into distribution time, attracts the first followers who
  feel part of the product, and gives creators and communities something to share.
  Write it as a candidate action whenever the founder builds the product themselves;
  state the cadence (for example two 60–90 minute streams a week), where clips go
  afterwards, and how viewers can join the waitlist or beta. If the founder won't be
  on camera, offer the no-face version (screen plus voice, or written logs with
  GIFs). Judge it on followers, waitlist signups and repeat viewers over 4–8 weeks.
- **Make each build session specific.** Name the first three titles from this
  product's real work, where the first viewers come from (named communities, test
  group, progress-post followers), and what each session produces (clip, post,
  waitlist invite). If the product's use takes seconds, that rules out streaming the
  product, not streaming its making. Choose live vs recorded on whether viewers need
  real-time Q&A and whether the founder can hold a fixed slot — off-camera works for
  both.
- **Tie building in public to the next launch node** when the founder builds the
  product and the ICP includes developers, indie makers or early adopters: every
  progress post and session points at one waitlist, test group or pre-order page.
  List size is the metric; posts and views are leading signals. Keep a rhythm the
  founder can hold. If another engine is stronger (news hook, shelf, page factory,
  built-in brand surface, product-as-community), let BIP run alongside it instead of
  copying a BIP template on top.
- Research: `search_signals x` for problem phrases; `creator_lookup x_profile` for
  voices the ICP follows; `competitor_intel` to see whether competitors run LinkedIn
  ads.
- Evidence of fit: buyers asking for recommendations on X/LinkedIn; lookalike
  founders who grew through it; founder already has some audience.
- Own publishing (自有发布): build logs with real numbers, short demo clips, threads that break down one buyer problem, replies to category moments the same day; X and LinkedIn favour native media over bare links (put the link in a reply or the comments when the reference posts do). Cadence: several short posts a week plus one thread; read the account's own best posts for the window.
- Metrics: profile visits and link clicks per post, replies from ICP accounts,
  signups attributed by UTM, DMs started.

### content-blog (owned articles, guides, newsletters-as-content, docs)
- Works for: considered purchases, products with a teachable method, B2B.
- Tactics: articles that answer the exact questions found in Lens A; original data
  (surveys, product usage stats) that others cite; templates and checklists; "how we
  did X" posts with numbers; docs and tutorials that double as acquisition; one
  cornerstone piece repurposed into threads, short videos and newsletter issues.
- Research: `search_signals` for questions; `seo_research` for which questions have
  search demand; `fetch_url` on competitor blogs to find what is missing.
- Evidence of fit: recurring questions without good answers; lookalikes whose blog
  drove signups; team can write with authority.
- Own publishing (自有发布): one cornerstone piece a week or fortnight built from a real question or a number from the product, then cut into a thread, a short clip and a newsletter issue in the same week's calendar.
- Metrics: signups or leads per article, time on page, backlinks earned, newsletter
  subscribers from content.

### seo (search engine optimization incl. programmatic)
- Works for: problems people search for; marketplaces and tools with lots of
  long-tail intent; products with data that can generate many useful pages.
- Tactics: "[competitor] alternative" and "A vs B" comparison pages; use-case and
  integration pages; free-tool pages (calculators, generators, checkers) that rank and
  convert; programmatic pages built from proprietary data (pattern + data + template);
  fixing technical basics; localized pages for each language market; for China, Baidu
  and in-app search on 小红书/知乎/微信 rather than Google.
- Research: `seo_research keyword_suggestions` for demand, `keyword_difficulty` for
  winnability, `serp` to see who ranks and how strong; `competitor_intel tech_stack`.
- Evidence of fit: meaningful volume on buyer-intent queries; winnable SERPs (weak
  pages, forums ranking); lookalikes with large organic share.
- Metrics: impressions and ranking for target queries (leading), organic signups
  (lagging, expect months).
- **Alternative / "they shut down" pages are a slice, not the whole SEO plan.** When
  search demand spikes around a competitor exit or a "best X alternative" cluster,
  ship the high-intent comparison pages early — and still keep shipping the broader
  matrix (how-to, use-case, integration, glossary) on the stated cadence. Pair the
  alternative cluster with community replies in the same threads where people ask
  "what do I use now". A month of only alternative pages with no community loop is
  a miss.
- **Matrix / page-factory SEO in depth.** For utilities, editors, generators,
  converters, directories and data-rich products, prefer a matrix over a handful of
  blog posts. Write it as a production system:
  - *Pattern*: e.g. `/[task]-for-[platform]`, `/[format]-to-[format]`,
    `/[competitor]-alternative`, `/[use-case]-[profession]`, `/[integration]`.
  - *Parameters*: the real list (platforms, file types, professions, languages,
    competitors, object types) taken from keyword suggestions, buyer threads and the
    product's own capabilities.
  - *Unique value per page*: a working embedded tool or demo, the specific rules or
    numbers for that variant (sizes, limits, compliance rules, durations), example
    outputs, FAQ from real buyer questions. Pages that only swap a keyword are thin
    and will not hold.
  - *Linking*: hub pages per dimension, sibling links, links from the product UI and
    docs.
  - *Cadence*: how many pages per week the team can ship and keep quality (e.g. a
    template first, then 5–10 pages a week), and when to review which ones get
    impressions and expand those dimensions.
  - *Head terms*: very competitive head terms are often not worth chasing early, but
    the long tail beneath them frequently is; say which.
- **Comparison and anchor pages.** When an expensive, restrictive or recently changed
  incumbent exists, always draft at least one "[incumbent] alternative" page and one
  page that makes the pricing anchor explicit (limits, unit price, what is free).
  Keep facts verifiable and dated.
- **Free micro-tool pages** (see free-micro-tools) are part of the same system and
  often the best-converting pages in it.

### ai-answer visibility (GEO / AEO: ChatGPT, Perplexity, Gemini, Doubao, Kimi, etc.)
- Works for: any product buyers would ask an assistant about ("best tool for ...").
- Tactics: make sure the product is described clearly on its own site (what it is,
  for whom, pricing, comparisons); get mentioned on the sources assistants cite
  (comparison articles, Reddit threads, review sites, 知乎 answers, Wikipedia-like
  directories); publish clear comparison and FAQ pages; keep facts consistent across
  the web.
- Research: `ai_visibility` with 5–15 real buyer questions in each language; note
  which competitors are named and which sources are cited; `fetch_url` those sources.
- Evidence of fit: assistants already answer buyer questions in this category; the
  product is missing or misdescribed.
- Metrics: share of target questions where the product is mentioned, re-checked
  weekly; referral traffic from AI assistants.

### partnerships-integrations
- Works for: products that sit inside a workflow (SaaS, APIs, plugins), brands with a
  complementary audience.
- Tactics: list in integration marketplaces of tools the ICP uses (Shopify, Slack,
  Notion, Zapier, WordPress, Figma, 企业微信/飞书/钉钉 app stores); co-marketing
  (joint webinar, guide, bundle) with a non-competing product serving the same ICP;
  agency/consultant/reseller programs; affiliate programs (with the rate comparison
  described under influencer-kol); white-label or embed deals.
- Research: `competitor_intel tech_stack` on the ICP's sites to see common tools;
  `fetch_url` on marketplace listings to see competitor presence and reviews;
  `search_growth_cases channels=partnerships-integrations`.
- Evidence of fit: ICP clusters on a platform with a marketplace; competitors get
  installs from it; obvious complementary partners exist.
- Metrics: installs/leads from each partner, partner-sourced revenue, number of
  active partners.

### community-forums (Reddit, Discord, Slack groups, Facebook groups, V2EX, 豆瓣小组, niche forums)
- Works for: problems people discuss openly; enthusiast and professional niches.
- Tactics: become a genuinely helpful member before mentioning the product; answer
  questions with real detail; share free resources; AMAs; run a niche community where
  none exists; follow each community's self-promotion rules.
- Research: `search_signals reddit/web/zhihu` to list communities and threads,
  measure activity and recency; `fetch_url` to read rules.
- Evidence of fit: active threads with the problem in the last 30–90 days; members
  asking for tool recommendations; lookalikes that grew from a specific community.
- Own publishing (自有发布): original posts only where the community's rules allow them (Show / feedback / weekly self-promo threads, the founder's own profile posts, an own subreddit or Discord); a lesson or data post with the product mentioned once beats a launch post. Read each community's rules page before scheduling.
- Metrics: helpful replies posted, upvotes/replies, referral visits and signups from
  each community, DMs.
- **Use communities for validation and first customers, not only for answering
  questions.** Besides being helpful, write a validation loop for at least one
  community where the ICP gathers: (1) post a concrete artefact and ask for blunt
  feedback — a design mockup, a screenshot of a new feature, a pricing table, a short
  clip — framed as "would this solve X for you?", following the group's rules; (2)
  reply to every comment; (3) message every commenter one by one (where the platform
  and group allow it) with a short personal note quoting their comment, asking one
  follow-up question and offering early access; (4) turn the replies into the next
  feature, the copy and the first paid users — for example an early-adopter offer for
  those who helped (a lasting discount or lifetime plan for the first N people) with a
  clear deadline. Give the post template, the DM template, the target (comments,
  conversations, paid users) and the stop signal. Use the same loop with creators or
  power users found on X or other networks: a direct, personal message plus an
  early-adopter offer can convert on day one when the product clearly saves them
  money or time.
- **Split communities by language when the market is multilingual (hint).** If the
  product supports several languages or targets non-English markets, list groups and
  forums per language in the community scan, and run at least one validation or
  helpful post in a local language. Local-language groups are often smaller but far
  less crowded, and a native post stands out.
- **Include the platform where the ICP works (hint).** Choose the daily commenting
  venues by where the buyers spend their working day and post their own work, not
  only by where tools get discussed. For example, people who manage social accounts
  for clients live on the social networks themselves; tradespeople live in owner
  groups; developers live in issue trackers and forums. Q&A sites with questions in
  buyer words count too.
- **Guesting in groups is not owning a group.** The community scan and the daily
  helpful replies happen in other people's spaces. When research shows the ICP already
  uses Facebook groups, Discord servers, Slack communities or WeChat 社群 to learn and
  hire, and a free training or resource pack could filter serious buyers, also write
  the owned free community subsection under influencer-kol ("Own the medium"). Do not
  end the community chapter with only "answer in existing groups".
- **When the product itself is the free community** (a group, server, challenge or
  reading/writing space the founder runs), operating it *is* acquisition: write it
  as its own main chapter — join path, join gift, a 90-day calendar, the ladder from
  free member to paid or founding seat, and how member work flows out to social and
  newsletter. Guesting in other people's groups then feeds the owned room.
### influencer-kol (YouTube, Instagram, TikTok, 小红书, B站 creators, newsletters run by creators)
- Works for: consumer products, prosumer tools, anything visual or demonstrable;
  B2B influencers increasingly work for SaaS.
- Tactics: start with micro creators (5k–100k) whose audience matches the ICP; send
  product and a clear brief with the hook found in Lens A, but let them speak in their
  own voice; affiliate or rev-share for performance; whitelist/boost best-performing
  creator content as ads; batch 10–20 small collaborations rather than one big one;
  on 小红书, seed many 素人/KOC notes plus a few KOLs.
- Research: `creator_lookup youtube_search / xiaohongshu_search / xiaohongshu_notes /
  tiktok_creator / x_profile` for creators covering the problem or competitors; check
  engagement rate, comment quality and audience fit; `collect_feedback
  youtube_comments` on their videos.
- Evidence of fit: creators already review alternatives; comments show purchase
  intent; lookalikes grew via creators.
- Metrics: cost per signup or sale per creator, views, saves, promo-code redemptions.
- **Creator channels are judged by evidence, not by cost.** Do not label creators or
  KOLs a "small test" just because the default budget is small. If the ICP clearly
  learns from a type of creator (tutorial channels, vertical TikTok/Reels educators,
  newsletter writers, live streamers in the niche) and lookalikes or competitors got
  users through them, write creators as a full section. Budget changes only the form:
  free access, product swaps, revenue share or affiliate links instead of flat fees.
  A small test is right only when the evidence itself is thin (few creators cover the
  topic, comments show no buying intent, no lookalike grew this way).
- **Make the creator plan concrete.** Name the creator type and platform, the size
  band (for example 5k–50k followers), how to find them (search terms, hashtags,
  marketplaces such as a platform's creator marketplace, lists of who covered
  competitors), the format you will ask for (tutorial, before/after, honest review,
  live session, inclusion in a roundup), the frequency, and the money: typical price
  range per post when you can find it, or "unknown — ask, don't estimate" when you
  can't. Write the first 10–20 names or the exact search that produces them.
- **When the creator's price is unknown, still propose the deal.** "Unknown — ask"
  is the right label for the price, but it must not collapse the plan into "send a free
  code and hope". For each creator type, write three offers side by side and say which
  to lead with:
  1. *Free access or product swap* — free paid tier, early features, an exclusive
     preset or template for their audience. Best for micro creators who already use
     tools like this.
  2. *Performance pay* — revenue share, a fixed amount per install, per signup or per
     paid customer, tracked with a campaign link, promo code or affiliate link. This
     is the default lead offer whenever the product is cheap, the creator's audience
     is large relative to the price, or the creator is unproven: you pay only for
     what arrives. For apps on stores that no longer run affiliate programs, use
     campaign links or promo codes and settle per tracked download or purchase
     directly with the creator.
  3. *Small fixed fee plus performance* — a modest flat fee to get on the calendar,
     with the share on top, for creators whose recent videos show steady views.
  Then compute a ceiling from unit economics: what one acquired user is worth (price ×
  expected purchases or months × margin), times the users one post is likely to bring
  (from the creator's recent view counts and a stated conversion assumption), minus
  any fee. That number is the most the founder should pay per post; write it.
- **Who runs the creator pipeline.** When the plan asks the founder to contact ten or
  more creators a week, say who does it. Outreach, follow-ups, code delivery, link
  tracking and payouts are repetitive and can be handed to a part-time assistant or
  virtual assistant. Write the handover: the candidate sheet columns, the pitch and
  follow-up templates, the offer rules (which tier gets which deal, the price
  ceiling), the weekly report (contacted, replied, posted, installs, sales per
  creator), and what the founder still does (approving deals over the ceiling,
  answering technical questions on camera). Give the assistant cost as an
  assumption, not a budget.
- **The founder as a creator ("founder as media").** Separately from paying or asking
  other creators, check whether the founder can become a content source the ICP
  already watches: dev vlogs, workflow or setup videos, tool roundups, teardown and
  "how I built it" videos, newsletters, recurring live sessions. This fits especially
  when (a) the ICP consumes a lot of creator content in this niche, (b) the founder has
  real expertise or a visible build process, and (c) the product is easy to show on
  screen. If it fits, write it as its own channel with a cadence (for example one
  video a week for 12 weeks), topics drawn from buyer search terms and community
  questions, the formats that need no one on camera if the founder prefers that
  (screen recordings, voice-over), and how the product appears (in the workflow, in the
  description, not as an ad). Judge it on a 3-month horizon, not 30 days; say so. A
  single demo video per release is not this channel.
- **Choose the founder's medium from how the ICP consumes content, not by habit.**
  Before writing "founder as media", evaluate at least four formats and write one
  line each: (1) video (YouTube long-form, Shorts/Reels/TikTok), (2) social posts (X,
  LinkedIn, Threads), (3) a podcast or audio show, (4) an email newsletter or digest.
  Decide from the ICP's daily context: people who drive, commute, walk routes, work in
  the field, on shop floors or in vehicles listen more than they watch, so a short
  niche podcast fits; people who learn a tool at a desk watch tutorials; professionals
  who want curated know-how read a monthly digest; developers and indie founders
  follow X and blogs. For B2B verticals with a field, travel or commuting context,
  write "own niche podcast" and "monthly resource digest" as candidate channels with a
  format: episode length (15–25 minutes), guests (trainers, authors, top
  practitioners, customers), practical topics instead of thought leadership, where it
  is distributed (podcast apps, YouTube, clips on LinkedIn), and how the digest is
  assembled (the best training resources of the month, linked and summarised).
- **A competitor's own media is evidence for the format, not a reason to stay away.**
  When you find that a competitor or lookalike runs its own podcast, channel,
  newsletter or community, the conclusion is "this format works for this audience";
  ask whether the founder can run a better or narrower version (a different sub-niche,
  a different format, more practical episodes) — not only "don't appear on the
  competitor's show".
- **Own the medium, not only guest on others'.** When buyers belong to a named
  trade or niche (it has trade associations, trade podcasts, owner groups, trade
  shows) and a competitor or peer already runs its own podcast, newsletter, group or
  live show, write "run our own" as a full channel next to "appear as a guest", and
  say which comes first and why. Guesting borrows an audience for one episode; an
  owned weekly email, an owned free group or an owned interview series keeps
  compounding and becomes the place where buyers "already heard of us" before they
  ever compare tools. Do not reduce the owned version to a one-line small test just
  because there is no audience yet — every owned medium starts at zero, so write how
  it gets its first readers instead.
- **Owned media are separate assets.** An owned newsletter/digest, an owned podcast
  or interview series, and an owned free community do different jobs; one does not
  stand in for another, and a nurture sequence is not a community. Where the
  evidence supports one, write it as a real section:
  - format and rhythm, chosen from how the ICP consumes content;
  - the first four issues or episodes, titled from the most repeated buyer questions,
    each with one practical takeaway;
  - where the first 50–200 readers or members come from;
  - guests or experts to invite (named from research);
  - for an owned community: who it is for, the join gift, a monthly calendar for 90
    days, the ladder to trial or paid, weekly interaction targets, and how the product
    appears without pitch dumps;
  - how it links to the rest (clips, launches, warm list), judged on a 3-month horizon.
- **Affiliate and revenue-share economics.** Look up what competitors and adjacent
  tools pay (rate, duration, cookie window, payout threshold) and say whether yours
  should be higher, equal or lower and why; write "no data" if none found. Do the
  maths per partner, not only per sale — commission × what one typical partner can
  drive per post or month — because a small commission can still be a good deal at
  volume. A low price alone is not a reason to reject affiliate or rev-share.
### email-newsletter
- Works for: almost every product once there is a list; retention and reactivation;
  B2C repeat purchase.
- Tactics: lead magnet tied to the ICP's problem (template, mini-course, report);
  welcome sequence that drives the aha moment; sponsoring niche newsletters the ICP
  reads; newsletter swaps; lifecycle emails (onboarding, win-back).
- Research: `search_signals web` for newsletters in the niche; `competitor_intel
  tech_stack` to see competitors' email tools; `fetch_url` on their signup flows.
- Evidence of fit: niche newsletters exist with engaged readers; product has a
  consideration period; existing user list.
- Own publishing (自有发布): a fixed send day, one useful item per issue (a lesson, a template, a number from the build), the week's best post reused; schedule it in the calendar like any post.
- Metrics: subscriber growth, open/click rates, signups or purchases from sequences,
  cost per subscriber for sponsorships.
- **Every lead magnet needs a nurture sequence, not only a product lifecycle.** When
  the plan collects emails in exchange for a template, calculator, checklist, report
  or free tool, write what those people receive afterwards — most of them will not
  start a trial that week. Trial and onboarding emails only reach people who already
  signed up; the nurture sequence is for everyone else. Write:
  - the rhythm (weekly by default; fortnightly if the topic is slow-moving);
  - the first six emails with titles and the one practical action each teaches,
    drawn from the same buyer questions as the lead magnet (for a trade: pricing,
    hiring, contracts, seasonal planning; for developers: a real bug, a performance
    fix, a migration; for consumers: a habit, a saving, a seasonal check);
  - when the product appears (a short "how we do this in the product" line from about
    the third email, a direct offer only after several useful emails) and what the
    offer is;
  - signals: open and reply rate, clicks to the product, trials started from the
    sequence, unsubscribes per email; and when to rewrite or stop an email.
  If the plan also proposes an owned newsletter or digest (see influencer-kol,
  "Own the medium"), treat the nurture sequence and the newsletter as the same asset:
  new subscribers get the evergreen first six, then join the regular issue.

### referral-viral
- Works for: products used with others (collaboration, sharing outputs), consumer
  apps with strong delight, marketplaces; also free or freemium tools whose every
  send, export or install already shows a brand surface to a new person.
- Tactics: two-sided incentives that match the product's value (credits, extra
  usage, months free); shareable artifacts with branding (exports, public pages,
  badges, year-in-review); invites built into the core workflow; waitlist with
  referral position; watermark on free plan; footer credit / "powered by" lines;
  mandatory or opt-out badges that buy free tiers; success-page invite prompts.
- Research: `collect_feedback` for what users love enough to show others; lookalike
  cases with `channels=referral-viral`; product page and free-tier rules for built-in
  brand surfaces (footer credit, badge, watermark, powered-by, share card).
- Evidence of fit: users already recommend it in reviews/threads; product output is
  inherently visible to others; free tier already forces or offers a visible brand
  surface on every use.
- Metrics: invites sent per active user, invite acceptance rate, viral coefficient,
  share of signups from referrals; for built-in surfaces, also attributed signups or
  installs from the credit / badge / watermark / powered-by path.
- **Product-native distribution is work, even at zero users.** If the product has a
  built-in brand surface (footer credit, powered-by, badge, watermark, share page,
  "made with" card, success-page invite) and research treats it as a lever, give it
  named time in Weeks 1–2: copy and placement, style, default on/off and free-boundary
  rules, attribution. Near-zero users is a reason to design and ship the surface now,
  not to postpone it.
- **Proof → referral loop in depth.**
  - *Capture proof at the success moment*: in-product prompt or a personal message
    when a user hits a result (first booked meeting, first published asset, first
    large batch done); ask for a number, a quote and permission to show it.
  - *Publish proof*: case pages with specifics, short posts, before/after visuals,
    logos only with permission; link them from pricing, comparison pages and outbound.
  - *Ask for referrals*: right after a result, with an incentive matched to the value
    (usage credits, months free, revenue share for consultants, agencies and
    resellers who serve many potential buyers).
  - *Metrics*: proofs collected per month, referral signups, revenue from referred
    customers.

### paid-ads (Google, Meta, TikTok, LinkedIn, Apple Search Ads, Baidu, 巨量引擎, etc.)
- Works for: products whose price and retention can pay back acquisition cost;
  proven message; ability to produce lots of creative.
- Tactics: start with high-intent search (brand + competitor + problem keywords); on
  Meta/TikTok, creative is the targeting — test many hooks from buyer language, UGC-style
  videos, creator whitelisting; retarget site visitors; small daily budgets with clear
  kill rules; track conversions properly before scaling.
- Research: `competitor_intel facebook_ads / google_ads / google_ads_advertisers` for
  competitors' creatives, offers and longevity; `seo_research keyword_suggestions` for
  search terms and intent.
- Evidence of fit: competitors run ads persistently (suggests they work); price and
  LTV can support CAC; there is budget.
- Metrics: CTR, cost per signup/trial, cost per paying customer, payback period.
- **Paid amplification gate.** Rather than a blanket yes or no, write:
  - *The signal*: what organic result would justify spending (e.g. a launch or post
    that converted at a known rate, a creative that outperformed, a comparison page
    with good conversion, a stable trial-to-paid rate, payback that fits the price).
  - *The first test*: the network and format that match the signal (search on
    competitor/problem terms for high intent; Meta/TikTok reusing the organic hook or
    creator content that already won; LinkedIn or retargeting for high-value B2B),
    the starting daily or weekly budget, and the time box.
  - *The kill / scale rule*: the cost per signup or customer at which you stop or
    double.
  - *Dependencies*: tracking, a landing page that converts, proof on the page.
  When competitors or lookalikes run persistent ads, mention it as evidence that the
  category can pay back, and still keep the gate.

### outbound-sales (cold email, LinkedIn outreach, cold calls, founder-led sales)
- Works for: B2B with meaningful deal value; clearly identifiable accounts; early
  stage learning.
- Tactics: tight list of accounts showing a trigger (hiring for a role, using a
  competitor per `tech_stack`, recent funding, posting about the problem); short,
  specific messages referencing the trigger; founder-led outreach for the first 20–50
  customers; follow-up sequences; offer something useful (audit, benchmark).
- Research: `competitor_intel tech_stack` to find accounts using competitor tools;
  `search_signals x / web / reddit` for people posting about the problem;
  `news_search news` for triggers.
- Evidence of fit: identifiable buyers, deal size worth a conversation, lookalikes
  who sold founder-led.
- Metrics: reply rate, meetings booked, conversion to paid, time to close.
- **Founder-led outbound in depth.**
  - *Fit filter first*: define the minimum value of one customer (deal size or
    lifetime value) and the visible trigger that makes outreach relevant; only build
    the list from accounts that pass both.
  - *Product-as-opener*: where possible the first message contains a result made with
    the product for that prospect (a short recording on their own site, a sample
    output on their public data, an audit), not a pitch.
  - *Volume and rhythm*: a realistic daily number for one founder (e.g. 10–20
    personalised messages), a short follow-up sequence, and a weekly review of which
    triggers and openers earn replies.
  - *Learning loop*: every call is also customer research; record objections and
    language and feed them back into pages and posts.
  - *Respect platform and legal rules*: sending limits, consent and calling rules by
    region, email authentication.

### instagram-pinterest
- Works for: visual consumer products, home, fashion, food, design, travel,
  education for creators.
- Tactics: Reels with hooks from buyer language; carousels that teach; Pinterest pins
  for evergreen search (recipes, decor, templates) linking to pages; UGC reposts;
  shoppable posts.
- Research: `search_signals web` for hashtag activity; `creator_lookup` for
  creators; `competitor_intel facebook_ads` (Meta covers Instagram).
- Evidence of fit: competitors and lookalikes active with engagement; visually
  demonstrable product.
- Own publishing (自有发布): carousels and Reels from the same material as other channels (before/after, step-by-step); Pins that link to pages worth saving.
- Metrics: saves, shares, profile visits, link clicks, sales.

### pr-media
- Works for: products with a newsworthy angle (data, first-of-kind, founder story,
  timely moment), credibility-sensitive markets (Japan, enterprise).
- Tactics: pitch a story not a product (original data, trend, contrarian take);
  target journalists who covered competitors; niche trade publications and
  podcasts; launch exclusives; founder guest posts; respond to journalist requests;
  for China, 36氪/虎嗅/少数派 and 公众号 KOLs.
- Research: `news_search news` for who covered the category and when;
  `fetch_url` their articles; `search_signals web` for podcasts.
- Evidence of fit: recent coverage of competitors; a real news angle exists.
- Metrics: articles placed, referral traffic and signups, backlinks.
- **News hook.** A hook is not only original data or a category exit. A product
  mechanism a journalist can open with in one sentence (a counter-intuitive rule, a
  hard constraint the buyer feels, a force you can show on camera, local-only
  privacy) or a timely regulation or platform change also counts. Missing survey data
  is not by itself a reason to treat PR as a small test.
- **PR five-piece kit** (when PR is a real section — naming outlets is not a plan):
  1. **Hook in one sentence.**
  2. **Journalist or editor list (aim for ≥8)** who covered the category, a competitor
     or the trend in the last 90 days, with the recent piece and the angle. If the
     list is short today, write the searches that will finish it this week.
  3. **Press kit checklist** — demo GIF/screenshots, one-page fact sheet, founder bio
     and photo or logo, install/trial path; mark missing items with an owner and day.
  4. **Cold email template** — hook in the first two lines, exclusive or embargo, one
     link.
  5. **Timeline** — embargo around D-7 (or the outlet's norm), lift on D0 or the news
     moment; avoid holiday weeks.
  Keep the kit in the PR chapter itself; an unfinished list is a this-week task, not
  a reason to move PR to an appendix.
### events-offline
- Works for: B2B with high deal value, local businesses, communities, markets where
  in-person trust matters.
- Tactics: speak at or sponsor niche meetups; host small dinners/workshops for the
  ICP; booth at trade shows only with pre-booked meetings; pop-ups and sampling for
  consumer; university and coworking partnerships.
- Research: `search_signals web` and `news_search news` for upcoming events;
  lookalike cases with `channels=events-offline`.
- Evidence of fit: ICP gathers physically; lookalikes closed deals at events.
- Metrics: conversations held, qualified leads, deals sourced, cost per lead.

### marketplaces-app-stores (App Store, Google Play, Chrome Web Store, Amazon, Etsy, Tmall, Shopee, Mercado Libre, SaaS marketplaces, G2/Capterra listings, curated subscription baskets, Homebrew/Scoop-style directories, AlternativeTo and vertical software directories)
- Works for: apps, extensions, physical products, any product with in-store search;
  also desktop utilities and free tools that buyers discover inside curated shelves.
- Tactics: ASO (keyword research, title/subtitle, screenshots showing the outcome,
  localized listings); review generation at happy moments; respond to reviews;
  category ranking pushes; marketplace ads; bundles and promotions on sale days;
  for desktop and indie tools, also consider curated Mac/Windows subscription
  baskets, package-manager formulae with a featured or verified badge, and vertical
  directories the ICP already trusts.
- Research: `collect_feedback google_play / app_store` for competitor review themes;
  `fetch_url` on listing pages; `seo_research keyword_suggestions` for in-store terms;
  `search_signals` for "best … for Mac/Windows" roundups and directory threads.
- Evidence of fit: buyers search inside the store; competitors' listings have many
  reviews and visible weaknesses; lookalikes grew share of users from a curated shelf.
- Metrics: listing impressions, conversion rate, ranking for target terms, reviews;
  for free listings, also installs attributed to the shelf and review velocity.
- **Evaluate shelves, don't just name them** — including for free or open-source
  products, which still gain discovery, trust and ranking from stores, curated
  baskets, package managers and vertical directories. For each candidate shelf:
  1. **Entry conditions** — signing/notarisation, sandbox, SKU rules, screenshots and
     privacy policy, review guidelines, fees.
  2. **This week's smallest action** — with an asset checklist and rough hours.
  3. **An attributable metric** — referrer, UTM, a "where did you hear" option, or
     partnership maths; "listed" alone is not a metric.
  Keep deferred shelves on their own line with the missing condition and a review
  date. If shelves are your main early bet, ask whether a shelf you can actually
  submit this week exists and whether the plan's time really goes there.
### short-video (TikTok, Reels, YouTube Shorts, 抖音, 快手, 视频号)
- Works for: consumer products, apps, visual or surprising outcomes, founders who can
  be on camera, markets where short video drives discovery.
- Tactics: hook in the first 2 seconds using buyer pains; demonstrate the outcome;
  post many variations and iterate on what hits; faceless formats if needed (screen
  recordings, before/after); repurpose to all short-video platforms; creators for
  scale.
- Research: `creator_lookup tiktok_creator / youtube_search` for formats that work
  in the niche; `search_signals` for trending topics.
- Evidence of fit: niche content gets views; lookalikes grew through short video.
- Own publishing (自有发布): batches of 3–5 short clips recorded in one session (screen recording plus voice works), each with a one-line hook in the first seconds; repost the same clip across TikTok, Reels and Shorts with platform-native captions.
- Metrics: views, watch time, profile clicks, link-in-bio conversions.

### launch-platforms (Product Hunt, Hacker News Show HN, BetaList, Indie Hackers, Reddit launch posts, 即刻, 少数派, V2EX)
- Works for: tech, dev tools, AI products, indie/prosumer; one-time spikes plus
  backlinks and credibility.
- Tactics: prepare assets (clear tagline, demo GIF/video, first comment telling the
  story); line up early supporters; launch on the right day; answer every comment;
  Show HN with a technical, humble post; re-launch major features; collect emails
  from the spike.
- Research: `news_search hackernews_trending` for what resonates; `search_signals
  web` for competitors' launch pages; lookalike cases with `channels=launch-platforms`.
- Evidence of fit: ICP is early-adopter tech; lookalikes had successful launches.
- Metrics: upvotes/rank, signups during launch week, retained users from launch.
- **Launch heat in depth.** Plan the 14–30 days *before* launch day, not only the day
  itself:
  - A Coming Soon / waitlist page (on the launch platform and on the site) collected
    from week one, with a reason to join (early access, a perk, a say in the roadmap).
  - A warm list: users and testers, people who asked for this in threads found during
    research, peers in the founder's communities, people who follow the founder.
    Contact them individually, not as a broadcast.
  - Community presence built before asking for anything: helpful posts and replies in
    the two or three communities where the ICP lives.
  - Assets ready early: tagline in buyer language, demo video/GIF, first comment with
    the founder story, screenshots, an offer for launch-day users.
  - Launch-day plan: who is told when, how comments are answered, how signups from
    the spike are captured and onboarded.
- **14-day warmup table (optional example, when a launch or re-launch is actually
  in play — not a Stage A required output).** One row per day from D-14 to D0, with
  what, where, how many and who. Typical rows: D-14 pick the node and date, publish
  Coming Soon page, start a warm-list sheet; D-13…D-8 daily 15–20 minutes of genuine
  comments on the platform and in the ICP's communities, add 5–10 names a day to
  the warm list, individual messages to past users/testers; D-7 assets ready
  (tagline in buyer words, 60–90 s demo, first comment, screenshots, launch-day
  offer); D-6…D-2 personal reminders to the warm list, schedule partner/community
  posts, line up a Show HN or directory submissions for the same week; D-1 final
  check of onboarding for the spike; D0 hour-by-hour plan for comments and
  follow-ups. Adapt it to the product; don't copy it blindly. If there is no next
  node worth warming, skip the table and write a one-line reason.
- **Write the launch-day base, not only the countdown.** A launch spike is mostly
  people who committed before D0. Name the base and its target size:
  - **Pre-orders or reservations** where the store or product supports them (app
    stores allow pre-order listings for new apps and new platform versions; physical
    or service products can take paid reservations or deposits). Evaluate this
    whenever the next launch node is a new app or a new platform version; a
    pre-order list turns into first-day downloads and ranking.
  - **Waitlist or "Coming soon" followers** on the launch platform and on the site,
    with a number to reach by D-7 and where those people come from (community
    validation loop, build sessions, owned newsletter, creators, existing users).
  - **Beta or test group** size and what you ask of them on D0 (honest reviews,
    comments, sharing with one peer).
  Put the base target in the warmup table and say what happens if it is far below
  target at D-7 (move D0 rather than launch to an empty room).
- **Launch-day pricing and proof (same day, not only the week before).** On D0,
  write whether price or packaging will move with demand: start lower and raise after
  a named signal (for example N paid orders, or a full early-bird cohort), a stepped
  discount that expires the same day, or a public "first N" lifetime / founding tier.
  Name the metric that triggers the change and where the update is posted. Also plan
  one same-day social-proof beat (an anonymised revenue or signup screenshot, a
  customer quote, a before/after) so the warm list and the public feed see momentum.
  If the product is still free on D0, do **not** leave this blank and do **not** stop
  at "no price to move": write an equivalent scarcity package that **binds to the
  product's free boundary** — at least one of: trial length, export or usage quota,
  watermark, feature gate, seats in a free tier — plus a public counter or a same-day
  cutoff trigger, and where the change is announced. Founding badges or thank-you
  names alone are not enough if they never touch a free-boundary limit or a dated
  unlock. A time-boxed invite code, a join-gift that expires the same day, or a
  "first N get X" unlock for a future paid tier still count when they change what the
  free user can do or keep. Only skip dynamic packaging when price is regulated or
  fixed by a marketplace; even then keep the proof beat.
- **PR around the launch.** If the launch node or the research gives a real news hook,
  write PR as its own section with the five-piece kit (see pr-media).
- **Check holidays before fixing D0 (hint).** Look at public and school holidays in
  the ICP's main markets and where the target journalists and launch-platform
  audience are. Avoid weeks when buyers or journalists are away (year-end holiday
  weeks, national holiday periods, major industry shows the ICP attends), for the
  main date and for any backup date. Write the check in one line.
- **Adapt the warmup to the product's state.** Pick the case that fits; write which
  one you used.
  - *Not yet launched*: the 14-day table above, counting back from the planned launch
    day; if the warm list is empty, extend to 30 days and spend the first two weeks
    only on building the list (community help, waitlist page, individual messages).
  - *Launched with near-zero traction* (few votes, no reviews, no list): don't
    re-launch the same thing. First find a **new launch node** — a new platform
    version (mobile app, browser extension, desktop app), a major feature, an
    integration, a free tool, an open-source release, a new language/market, a
    pricing change, a notable date in the user's workflow — and set D0 on it. Spend
    one to two weeks building a warm list from zero (community answers, early users,
    people from research threads, small creators) before the 14-day countdown starts.
    The countdown table then runs as above. If there is no believable node within 60
    days, say so and keep launch platforms as a later item.
  - *Launched and has users*: the warm list is the user base. Shorter warmup (7–14
    days) focused on asking existing users, sharing proof, and a launch-day offer for
    them to pass on.
  - Don't copy the same table structure across products: the node, the people on
    the warm list and the communities differ, so the rows should too.
- **Every warmup row should be specific to this product** — who (a named source of
  people and how many), where (a named community or page) and what asset is shared
  that day. Drop rows that don't apply; fewer rows with substance beat a generic
  daily template.
- **Re-launch and feature launches.** A product that has already launched — even with
  a weak first result — can launch again on meaningful changes: a major feature, an
  integration, a new market or language, a new plan or price, an API. Treat each as a
  new heat cycle. If the first launch flopped, diagnose why (no warm list, unclear
  tagline, weak demo) and fix that before the next one. Never treat "already on
  Product Hunt" as "launch channel done". If there is no next node worth warming
  now, mark launch heat not applicable in one line; do not force a 14-day table
  into Stage A.

### pricing-anchor (cross-channel lever)
- Works for: categories with a known, more expensive or more restrictive incumbent;
  products whose unit of value is easy to compare (per minute, per image, per
  conversation, per lead, per seat); generous free tiers; one-time purchases in
  subscription-heavy categories.
- Tactics: one clear anchor sentence in buyer terms; a public comparison table of
  limits and prices (dated, verifiable); month vs year framing on the pricing page;
  a calculator ("what this costs you today vs with us"); reuse the anchor as the hook
  in comparison pages, posts, launch tagline, ad creative and outbound openers; make
  the upgrade gate (what free cannot do) explicit everywhere.
- Research: `fetch_url` on the product's and competitors' pricing pages;
  `search_signals` for complaints about price, limits and billing surprises;
  `competitor_intel facebook_ads` for offers competitors push.
- Evidence of fit: buyers complain about price/limits of alternatives; the product is
  materially cheaper or less restrictive on a dimension buyers care about.
- Metrics: conversion on pages or messages that use the anchor.
- If there is no price or comparable cost that would change someone's choice, skip
  this channel.

### free-micro-tools (standalone free tools, templates, lead magnets)
- Works for: almost any self-serve product with a narrow sub-job that can be solved
  in a single page; especially creator and personal-brand tools, marketing and sales
  tools, utilities, finance and productivity.
- Tactics: pick sub-jobs from buyer questions and keyword suggestions; build one
  small tool per page with no signup for the basic result; a clear next step into the
  product; share each tool where the question is asked; list them in tool
  directories; group them under a hub page; add new ones on a steady cadence.
- Research: `seo_research keyword_suggestions` for "generator", "checker",
  "calculator", "template", "free" modifiers; `search_signals` for repeated
  how-to questions; `serp` to see whether existing free tools are weak.
- Evidence of fit: searches and questions for the narrow sub-job; competitors or
  lookalikes own such tools; the team can build small tools quickly.
- Metrics: tool usage, signups from tool pages, backlinks and shares per tool.

### demo-video (long-form walkthroughs, YouTube, screen recordings, recorded live sessions)
- Works for: products buyers must see working before they trust them (agents acting
  for the user, complex editors, automation, anything where errors are costly);
  B2B with considered purchases; developer tools.
- Tactics: one honest end-to-end video of a real run (setup to result), then shorter
  per-use-case cuts; titles in buyer search language ("how to …", "[category]
  demo", "[incumbent] alternative"); chapters; a link to the video from pricing,
  comparison pages and every outbound message; personalised recordings for top
  prospects; recorded webinars or live builds; clips repurposed to social.
- Research: `creator_lookup youtube_search` for what demos exist in the category and
  how they perform; `collect_feedback youtube_comments` on competitor videos for
  objections; `search_signals` for "does it really work" type doubts.
- Evidence of fit: buyers express doubt or fear of errors; competitors' demos get
  views and questions; the product's result is visible on screen.
- Own publishing (自有发布): one walkthrough or recorded session a week or fortnight on the channel; chapters, a pinned comment with the UTM link, and 2–3 short cuts for other channels.
- Metrics: views and watch time, clicks to site from the video, share of booked
  calls or trials that watched the video first.
- A demo video is not the same as an ongoing founder channel. If the evidence says the
  ICP follows creators in this niche, also evaluate "founder as media" (see
  influencer-kol) and recorded build sessions (see social-x-linkedin) as separate
  channels instead of folding them into one demo per release.

### traditional-media (TV, radio, print, outdoor/OOH)
- Works for: mass consumer, local services, geo-concentrated buyers, mature brands;
  occasionally B2B stunts.
- Tactics: local radio and print for local businesses; outdoor near where the ICP
  works/commutes; stunts designed to be photographed and shared online; measure via
  promo codes, dedicated URLs, "how did you hear" surveys.
- Research: lookalike cases with `channels=traditional-media`; `news_search news`.
- Evidence of fit: geo-concentrated buyers; budget; lookalikes used it.
- Metrics: code redemptions, branded search lift, self-reported attribution.

### wechat-private-domain (微信公众号, 视频号, 企业微信, 社群, 小程序)
- Works for: China consumer and B2B, education, retail, high-repeat purchase,
  service businesses.
- Tactics: move users from public platforms (小红书, 抖音, 知乎) into 企业微信 with a
  clear incentive (资料包, 优惠, 测评); segment 社群 by need; regular valuable content
  and limited offers; 朋友圈 content plan; 小程序 for transactions and referral; 公众号
  long-form for trust.
- Research: `search_signals xiaohongshu / zhihu / weibo` to find where users are
  pulled from; lookalike cases with `channels=wechat-private-domain`, `geo=CN`.
- Evidence of fit: China market; repeat-purchase or high-touch sales; competitors run
  社群/企微.
- Own publishing (自有发布): 公众号 articles on a fixed day, 视频号 clips from the same material, 朋友圈 / 社群 posts that point to them; schedule each like any post.
- Metrics: adds per day, 社群 activity, conversion and repurchase rate within the
  private domain.

### livestream (抖音/淘宝/视频号直播, TikTok Live, YouTube Live, LinkedIn Live, webinars)
- Works for: e-commerce in China and SEA, demonstrable products, education,
  B2B webinars.
- Tactics: regular schedule; live demos and Q&A; limited-time offers; host with
  creators; for B2B, workshops that solve one problem live and capture leads.
- Research: `creator_lookup` for hosts; `search_signals` for live formats competitors
  use; lookalike cases with `channels=livestream`.
- Evidence of fit: category sells via live in this market; competitors stream.
- Own publishing (自有发布): a fixed weekly slot announced 1–2 days before on the other accounts; each session yields clips and a recap post in the next days' calendar.
- Metrics: viewers, watch time, GMV or leads per session.
- **Scope of this channel.** This section is about selling or demonstrating live
  (commerce streams, product demos, webinars). A judgement against it — for example
  "the product finishes a job in seconds, there is nothing to stream" — applies only
  to that. Live or recorded build sessions (developing, designing or debugging the
  product in public) are a different action under social-x-linkedin and must be
  judged on their own evidence. When you put livestream in "Not recommended", say
  explicitly whether build sessions are still in the plan.

### xiaohongshu (小红书)
- Works for: China consumer, beauty, fashion, food, travel, parenting, education,
  productivity and AI tools for young professionals.
- Tactics: notes in authentic first-person "种草" style with strong covers and
  titles built from search terms; many KOC/素人 notes plus a few KOLs; search-optimized
  titles (小红书 is a search engine for many users); comment management; 薯条 boosts on
  notes that already perform; funnel interested users to 企业微信 or store carefully
  within platform rules.
- Research: `search_signals xiaohongshu` for problem phrases; `creator_lookup
  xiaohongshu_search / xiaohongshu_notes` for creators and top notes in the niche
  (likes, collects, comments); study top notes' covers and titles.
- Evidence of fit: notes on the problem/category get high collects; competitors are
  seeded there.
- Own publishing (自有发布): image notes with a searchable title and cover text, step-by-step or before/after formats; check the reference notes' titles, covers and tags before writing.
- Metrics: note views, collects, comments asking "哪里买/叫什么", search ranking for
  key terms, private-domain adds.

Other channels not listed (podcasts, Quora, Telegram, Line, Naver cafes, WhatsApp
groups, directories, free tools, etc.) are fine to include when evidence supports
them; describe them in the same way.
