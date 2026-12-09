# X system — how X works now, and the daily routine

Class: System skill — the operating system for X (Twitter): what the feed rewards, what to post, how often, and how a launch runs.
Source: research 8 Dec 2026 — Postmoderno "Is X worth it for founders?" (Artem Senenko, 30 Nov 2026, updated 6 Dec 2026, https://postmoderno.io/blog/is-x-worth-it-for-founders), Launchweek "Twitter/X Distribution Strategy" (https://www.launchweek.ai/distribute/twitter-x-distribution), Jasneet Anand "How Founders Build a Cult Following" (Substack, ~30 Nov 2026, https://jasneetanand.substack.com/p/how-founders-build-a-cult-following), Talha Asif "How I Grew on Substack, X, and LinkedIn in 30 Days" (Substack, ~Mar 2026), X algorithm explainers from X's own open-source code (doomers.ai, notpeople.ai, Medium @farid_plus, Nov–Dec 2026, repo https://github.com/xai-org/x-algorithm), FirstHour Media / Ark Media / Nowix launch playbooks (2026). Builds on skills 16, 17, 20, 22, 24 — read those first; this file does not repeat their skeletons.
Owner agents: Steve (X — owns the routine and the launch) → Wren (Writer — writes the posts) → Vera (Checker — measures what pays).
Date: 8 Dec 2026. Free sources only; nothing installed, paid, or posted.

## How X works now (Dec 2026) — the verified core

- Since Jan 2026 X runs **Phoenix**, one Grok-architecture transformer for retrieval + ranking. The 2023 system (Heavy Ranker, SimClusters, RealGraph) is retired. Full For You code + weights published 13 Aug 2026 under Apache v2.
- Published weights (read 19 Nov–4 Dec 2026, `home-mixer/params/param.rs`): copy-link share 20, reply to a mutual follow's original post 20, reply 5, quote 5, DM share 5, follow author 4, repost 1, like 0.708, dwell 0.0075–0.385, profile clicks 0, bookmarks 0. Negatives: report −234, mute −58.8, not interested −53, block −31.2. Weights multiply predicted probability, not raw counts — "one reply = 7 likes" is not how it works.
- Posts live **48h** in For You; already-seen posts are dropped. **New-author boost:** original post, account ≤50K followers, <2h old, <200 views can be lifted to ~16th place in a reader's feed. First 2 hours matter most.
- Multiple posts in one feed load cannibalise each other — 2nd keeps 62.5%, 3rd 43.75% of score. Space posts out; do not batch-post.
- Weights change constantly — copy-link went 20 → 0 → 20 within five days in Nov 2026. Treat any number as direction, not a fixed rule. Re-check the repo before relying on a number.
- Debunked by checking the code (Postmoderno): no "post 3–5x/day" rule exists; no Premium reach multiplier in For You ranking (Premium helps reply ranking + a higher starting reputation score); no rule treats personal vs company accounts differently.
- Nov 2026 code changes: dwell time up ~25%, video opens set to zero weight (tension with "video gets 10x engagement" claims — treat those as vendor claims), image tags now count toward the spam-review trigger, flagged replies stop notifying non-followers.
- Is X worth it for Vedant? Only if his buyers read X. Founders, investors, devs yes; big-company buying teams, weak (LinkedIn better). Pew 2026: 18% of US adults use X; Stack Overflow 2026: 16% of devs use X for tech content vs 38% LinkedIn, 54% Reddit. Test: look up 10 of your customers, see how many post/reply on X. For mimesis, X is the founder/dev audience; LinkedIn is the buyer audience (skill 55).

## Daily routine — 30 min/day, 5 days/week

1. 15 min — write 1–2 original posts (from the pillars below).
2. 10 min — 5–10 thoughtful replies to posts in your space (accounts your ICP follows). Best reply adds a specific story: "+1, we saw the same; in our case…".
3. 5 min — scan timeline / lists for tomorrow's reply targets and buyer problems (search phrases like "any tool for" / "how do you handle" + your topic).
4. Post once, then stay — answer first replies within the hour; never post-then-disappear.

## Weekly routine

- **5–15 posts/week total.** 1–2/day is the sustainable floor; consistency for 6 months beats bursts. Most quit at month 3; compounding starts month 6+.
- 1 thread/week max, 1 long-form post/week, 1–2 short videos/week (cut from longer recordings), 1 founder-story post/week.
- 1–3 quote-tweets/week with your own take (build on, don't dunk). 0–1 personal post/week.
- Weekly review (15 min): top posts by replies, by link clicks, by signups — three different lists. Double down on the format that drives signups, not the one that drives likes.

## Content pillars — pick 3–5, 100 ideas each

- Building in public (1–3/wk): wins AND failures, pivots with reasons, ugly first versions, public goals with updates. Never share: client details without permission, team fights, money you're not comfortable discussing forever, pain you haven't processed ("share scars, not wounds").
- Domain lessons / opinions (2–5/wk): frameworks you actually use, myth-busting, breakdowns of why something worked.
- Behind-the-scenes / process (1–3/wk).
- Customer stories (1–2/wk, permission only).
- Industry takes (0–2/wk). Personal (0–1/wk).
- Anti-pillars: generic motivation, founder clichés, bare retweets, replies-only.
- Sequence for founder-led GTM (Jasneet Anand): **value → stories → building in public → selling.** Value first — every value post should move a reader from "I don't know how" to "I can do this now". Selling comes last; the profile does the work. Cash in too early/too often and you're overdrawn.

## Post types

- **Single insight (daily, ~80% of posts):** hook line (specific number / counter-intuitive claim / mistake) + 1–3 lines of proof + nothing else.
- **Long-form post (1/wk):** Prashant skeleton (skill 16) — coin a label → felt tension → define by behaviour → prove with named people + exact numbers → admit the hard part → younger-self advice → forward claim + human PS.
- **Breakdown thread (1/wk):** Prashant skeleton (skill 20) — mystery → method/data source → one small spark with exact numbers → map the network → contrast the stories → the mechanism in one loop → end with a better question, not a conclusion. 2–15 tweets, each standalone.
- **Value thread (1/wk):** 5–10 tweets, one standalone insight each, first tweet = hook + payoff, last tweet = soft CTA (link).
- **Founder clip (1–2/wk):** 15–45s native video, hook in 3s, captions burned in, text gives context, clip gives the insight.
- **Build-in-public (1–3/wk):** as above.

## Reply / quote strategy

- Replies are the highest-leverage activity: 30 min replying gets more reach than 30 min writing originals, because replies put you in front of your ICP's followers.
- Reply hierarchy: worst "🔥🔥🔥" / "Great take!"; better a counter-take with experience; best "+1, we saw the same; in our case [specific story]".
- Reply within the first hour of a relevant post by a bigger account in your space; add value in your own words; never paste the same reply twice (fast-reply spam can be labelled for 30 days).
- Quote-tweet 1–3x/week: original + your take that adds context. Build on, don't dunk.
- Answer every reply on your own posts — author-answering is the strongest conversation signal in the code.
- Never ask for likes/reposts ("engagement bait" label hides the post from non-followers). No auto-DMs to new followers. Cold-DM only after a meaningful public exchange.

## Profile / bio / funnel

- Personal account first, company account later. Bio format: [Role] | [Company] | [Specific positioning] | [CTA]. Real face photo; header = product screenshot; pinned post = best post answering "what do you do, why follow?"; bio link = UTM-tagged, Twitter-specific landing page, email-only signup.
- Funnel: post → profile → bio link → email → trial. Email is owned; followers are rented.
- Named people post first, brand account second — buyers follow individuals who know things; the brand account amplifies/announces/handles support.

## Video on X

- Native upload only, hook within 3 seconds, burned-in captions always (most watch muted), 30–60s clips, 3–5 clips per long-form asset. Specs: 1920×1080 / 1080×1920 / 1080×1080, MP4/MOV H.264, 1080p; standard accounts max 140s / 512MB, Premium up to 4h / 16GB.
- One 45-min recording → 8–12 standalone clips, each answering one buyer question.
- Judge video by completion + replies + signups, not views — the "10x engagement" claim conflicts with the Nov 2026 code change (video opens set to zero weight).

## Launch checklist (extends skill 24)

- T−21: one honest surprise, stranger-tested ("say it in one sentence to a technical stranger — if they ask a follow-up, you have a surprise; if they say 'nice', you have a feature").
- T−14: video scripted (surprise in first 5s), launch post written (3 hook options ranked), day picked (Tue–Thu ~9am ET; avoid big releases in your category ±48h).
- T−10: roster in layers — inner circle 30–50 (reply + quote in first 10 min), creators 20+ (quote in own words in first hour, picked by who replies to them, not follower count), long tail (communities/newsletters/customers). Calendar invite for the launch minute.
- T−7: creators get the product early, no obligation; brief the angle, never the wording; show example quote posts that worked. Warm up the founder account (reply daily, post ordinary things — an account that wakes up only to launch looks like an ad).
- T−72h: everything locked — post, video, landing page matching the post (same claim, same visual, one button), creator list finalised with specific jobs, link tested.
- T0: post by hand, pin it; +2 min ping inner circle; +5 min first quotes; +15 min creators in; +30 min second ping; all day in the replies, ship obvious fixes same day and say so. Link in first reply or post — test both.
- T+1–7: second beat (clip / early number / thank-you thread); LinkedIn version for buyers; DM everyone who engaged (warmest leads); turn engagers into a lead list; book the next launch.
- Pre-launch (30 days): build an operator audience first — 30–50 accounts of founders/engineers/investors who actually build in your category, engage consistently. A launch cannot be your first day on X.
- Within Vedant's rules: creators = real people who used the product, briefed on angle, writing in their own words, with consent; paid posts labelled per X rules. No fake accounts, no pods, no automated reposts, no same-copy blast.

## Measurement — what counts

- Profile clicks/post, bio link clicks, email signups by UTM, trial signups attributed, inbound DMs from ICP-fit people, replies that become conversations, quote-mentions.
- Ignore: follower count, likes, total impressions. Give it 8 weeks at 20 min/day before judging.
- 6-month targets (Launchweek, author's claims, unverified): 500–2K relevant followers, 5–15 link clicks/post, 1–5 ICP DMs/week. Ask every new customer "how did you hear about us" — direct attribution misses 50%+ of value.
- Reality check (Talha Asif, honest diary): 30 days of daily writing gave small numbers (Substack 38 → 51, X 61K impressions total) — the value is the process, not the numbers. And bought followers poison an account: his old X account (~3K, mostly bought/fake) got 10–20 impressions per post. Never buy followers.

## Checks before using

- Spaces: only one source covers it ("optional, high-effort, pick sparingly"). No evidence-backed Spaces playbook found — treat as a later lever, not a core routine.
- All growth numbers in the sources are creators' claims, not verified — use the structures because they're testable; don't quote the numbers as facts.
- "Post 3–5x/day", "personal accounts reach 3–5x more", "buy Premium for reach" — checked against X's code and found no supporting rule. Guide folklore, not guidance.
