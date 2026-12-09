# Checking dashboard — how Vera watches Instagram, X, LinkedIn, YouTube

Class: Checking skill — what Vera measures on each platform, how she benchmarks against competitors, the weekly loop, and what triggers a change.
Source: research 8 Dec 2026 — skills 12 (Instagram team), 13 (Eden weekly loop), 15 (free data API), 39 (Sandcastles outlier strategy), 40 (creator tracking pillars), 52 (X measurement), 55 (LinkedIn measurement). Builds on the creator tracking system (skill 40) — this file is the dashboard on top of it.
Owner agents: Vera (Checker — owns the dashboard) → Wren (Writer — acts on it) → Vedant (architect — approves changes).
Date: 8 Dec 2026. Free sources only; no paid analytics tools. Nothing here is connected to a live account yet — the dashboard is a system to run, not a live feed.

## What Vera measures — per platform

### Instagram (Alex / Carol)
- Per reel: views, reach, saves, shares, comments (keyword purity — share of comments that are the keyword, skill 32), follows, profile visits, watch time / completion.
- Per week: best format (skill 27), best layout (28), best hook (29), best series episode (30).
- Benchmark: vs the account's own average (outlier = 5× average, skill 42) and vs 3–5 competitor accounts' outliers (skill 39 method, free version: manual + freeapi.so, skill 15).

### X (Steve)
- Per post: replies, quote-mentions, link clicks, profile clicks, bio link clicks, email signups by UTM, inbound DMs from ICP-fit people, replies that become conversations.
- Ignore: follower count, likes, total impressions.
- Benchmark: vs the account's own average; vs named competitors' reply rates (public replies are visible — count them, do not scrape).

### LinkedIn (Tyler)
- Per post: dwell (long dwell is a ranking signal, skill 55), comments (quality, not count), saves, DM-shares, profile views from CS operators, connection requests from buyer-fit people, conversations started, inbound DMs mentioning a post.
- Ignore: likes, total impressions.
- Benchmark: vs the account's own average; vs 3–5 operator/founder accounts in the same 2–3 topics (Topic Authority, skill 55).

### YouTube (Bella)
- Per video: views, watch time, average view duration / retention curve, CTR on thumbnail, subscribers gained, comments.
- Benchmark: vs the channel's own average; vs competitor channels' outliers. Clips <30s underperformed text on LinkedIn (skill 55) — do not assume Shorts rules transfer to long-form; measure separately.

## The tracker — skill 40, used here

- Five tabs: Monthly Content Log (one row per post: date, platform, pillar, title, format, views, reach, saves, comments, shares, follows, link clicks) → Monthly Pillar Breakdown (auto-calculated; the decision tab) → Platform Comparison → Growth Tracker → 90-Day Forward Plan.
- Four pillars (skill 40): Reach/Growth (Tutorial/Tool — views, saves, new followers), Authority/Retention (Concept/Insight — comments, shares, watch time), Conversion (Social Proof/Results — link clicks, sign-ups, DMs), Trust/Relatability (Founder/BTS — engagement rate, saves, story replies).
- **Tab 2 is the most important tab for decision-making.** Once a month, look at which pillar is underperforming and ask whether it's a volume problem or a quality problem before changing anything.

## Weekly loop (Vera)

1. **Monday — collect:** log last week's posts in the tracker (skill 40). Pull numbers by hand from each platform's own analytics (free, built-in) — no paid tool needed.
2. **Tuesday — outliers:** find the week's outliers (5× the account average) and the flops. For each outlier: hook type, format, layout, topic, length — what made it win (skill 42 method).
3. **Wednesday — competitors:** check 3–5 competitor accounts' top posts the same way (public data only — no scraping, no logins beyond Vedant's own accounts). Note which hook/format/topic is winning for them.
4. **Thursday — report to Wren:** one page: what to write more of, what to stop, one format to test next week, one hook to retire. Numbers + what to change next — no publish decisions.
5. **Friday — forward plan:** fill the 90-Day Forward Plan tab with next week's posts by pillar.

## Monthly / quarterly

- **Monthly (skill 40 prompts):** performance analysis (which pillar drives reach/saves/followers), platform breakdown, content-mix plan for next month, pattern in best posts (top 10 by views + top 10 by saves — what they have in common; posts in both lists are the highest-value content types).
- **Quarterly:** pillar health check — for each pillar: is volume appropriate for its job, is it hitting its primary KPI, is it trending up or down. Summarise strategy health in three sentences, give two priorities for next quarter.
- **Growth forecasting:** only with 2–3 months of data; suggest how to shift the mix to increase new followers, chart current vs accelerated trajectory.

## What triggers a change

- A format/hook/topic beats the account average 2 weeks in a row → Wren writes more of it; it becomes a series candidate (skill 30).
- A pillar underperforms for a month → first check volume (did we post enough of it?), then quality (were the posts good?) — do not kill a pillar on one bad week.
- A competitor's format starts winning in our niche → test it once (one post), do not copy it wholesale.
- Comments/DMs from ICP-fit people rise → tell Vedant same day; that is a lead signal, not a vanity metric.
- Any metric flat for 8 weeks → the problem is usually territory too broad or profile unclear, not volume (skill 55). Do not fix it by posting more.

## What needs Vedant's approval

- Any change to the content pillars or the weekly mix.
- Any new series, any retired format/hook.
- Any reply/DM drafted by Muse (Vedant writes DMs himself; Muse drafts only when asked).
- Any post, caption, thumbnail, or publish — every time, no exception.
- Any new tool, install, or paid tier — free-only rule stands.

## What is NOT working yet (honest)

- **No live connection:** Instagram is not linked (Meta Accounts Center needed); X and LinkedIn logins are Vedant's to give — the dashboard is a system to run by hand until then. Vera cannot pull numbers automatically; the tracker is filled by hand from each platform's built-in analytics.
- **No automation:** no scheduled pulls, no API feeds. freeapi.so (skill 15) covers Reddit/TikTok/YouTube only — X/IG/LinkedIn are NOT in its free tier. Sandcastles (skill 39) needs a paid account — not used under the free-only rule.
- **Benchmarks are manual:** competitor numbers are counted by hand from public posts. That is slow but honest — and it is the only free way that respects the no-scraping rule.
- **Fix/ask:** Vedant gives the X/LinkedIn/Instagram logins when ready (he said he will); until then, Vera runs the tracker by hand and the dashboard is a weekly report, not a live screen.
