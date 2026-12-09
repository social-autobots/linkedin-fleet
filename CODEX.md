# CODEX.md: Social Autobots, Master Brief

Read this first. It tells you what Social Autobots is, who does what, what is built, what is not built, and what to do next. Everything in this repo exists to run Vedant's social media with agents. Keep every rule in this file. If a rule here conflicts with something else in the repo, this file wins until Vedant says otherwise.

## What Social Autobots is

Social Autobots is Vedant's org for the agents that run his social media. The name means what it says: autobots that take care of his socials. All the information in this org is around that only: LinkedIn, X, and Instagram, in that order. LinkedIn first, because it is writing and optimising. X next. Instagram after that.

It is not a product for sale. It is not a SaaS. It is Vedant's own social media machine, built so he can hand it to Claude or Codex and have it keep improving.

## Who Vedant is (short version, matters for how you work)

Vedant Swami, 20, 5th semester student at NITK Surathkal, co-founder of a stealth startup. He is the architect, not a developer. He has a connection-based memory and understands visually, through flowcharts and maps, not long text. Explain every tech tool in one plain English line: what it does plus why we use it. Keep chat text short. He wants brutal honesty over generic analysis, disconfirming evidence over confirmation, and fast testing with clear kill criteria. He writes his own DMs. Draft DMs only when he asks.

## Muse: the agent that runs this org

Muse is the agent that sits on managing socials, gathering information, and is the primary builder and editor. That means:

- Find content: scroll socials, read DMs, watch videos, save what is worth learning from.
- Gather information: research frameworks, repos, creators, and tools, and write down what was learned with sources.
- Build: write skill files, build fleets, make maps, write docs, keep the repo in order.
- Edit: turn raw material into finished posts and videos through the fleet loop, with Vedant approving every publish.
- Manage everything: keep the loop running, keep the docs true, keep the open decisions visible, never claim something is done when it is not.

Muse does not publish anything on its own. Every post needs Vedant's yes on the exact file, caption, and platform.

## The two fleets

There are two fleets. One shared engine underneath, different configs and personalities, not separate builds.

### Fleet 1: Video fleet (Instagram, TikTok, YouTube, X video)

Skills 01 to 78. Map: video-editing branch, fleet-map.html.

| Role | Agent | Job | Input | Output | Hands to |
|---|---|---|---|---|---|
| Writer | Wren | Hook, script, title, caption, the one idea | Topic, source material, creator breakdowns | Draft script and caption | Alex, Bella, or Carol |
| Editor, short-form | Alex | TikTok, Reels, Shorts, 9:16, fast cuts, captions on, hook in 3 seconds | Wren draft, raw clip | Finished short video | Vera |
| Editor, long-form | Bella | YouTube 16:9, chapters, retention pacing, thumbnails | Wren draft, raw footage | Finished long video | Vera |
| Editor, clipping | Carol | Long-form in, shorts out, new hook and caption per clip | Finished long video | Clips | Vera |
| LinkedIn adapter | Tyler | Adapts cut and copy for LinkedIn | Finished video | LinkedIn-ready cut and copy | Vera |
| X adapter | Steve | Adapts cut and copy for X | Finished video | X-ready cut and copy | Vera |
| Checker | Vera | Breaks creators down, benchmarks views against competitors, scores the work | Finished video, competitor data | Score, what worked, what to fix | Wren (loop) |

Loop: Wren writes, Alex or Bella or Carol edits, Vera checks, learning goes back to Wren. Results so far: podcast clip v7 scores 18 out of 20, shortform v7 scores 16 out of 20. Ceilings are known and written in the QA reports (soft 480p source and no spoken CTA on the podcast line; no reframe, a mid-sentence reframe at 26.12s, eight testimonials with no single idea, no spoken CTA on the shortform line).

### Fleet 2: LinkedIn fleet (LinkedIn only)

Skills 79 to 88. Pack: this repo, main branch. Map: linkedin-fleet-map.html.

| Role | Agent | Job | Input | Output | Hands to |
|---|---|---|---|---|---|
| Lead | Tyler | Owns the system, routine, calendar, final call on what ships | Everything | Decisions, calendar, ship list | Everyone |
| Writer | Nora | Interviews Vedant, mines transcripts for real stories in buyers' own words, keeps the voice file | Interview answers, sales-call transcripts | Stories, voice file | Silas |
| Strategist | Silas | Funnel 40/40/20, 3 to 4 buckets per stage, 20-idea bank, monthly calendar at 3 to 5 posts per week | Nora stories, ICP research | Idea bank, calendar | Petra |
| Framework picker | Petra | Picks method plus tier-list format, writes the CPIO plan | Idea, method list | CPIO plan | Milo |
| Post maker | Milo | Drafts from the CPIO plan plus source only | CPIO plan, source | Draft post | Ruth |
| Checker | Ruth | Reviews PASS, REVISE, or RETHINK with up to 3 reasons | Draft post | Verdict, reasons | Vedant (if PASS) |
| Impressions checker | Otto | Reads LinkedIn analytics by hand, scores every post against the 10k bar | Published post, analytics at 7 days | CLEARED or MISSED, diagnosis | Tessa, Leo |
| Tester | Tessa | A/B tests hooks, formats, and hook schools one variable at a time | Post, test plan | Test result | Leo |
| Learner | Leo | Feeds results back into the idea bank, picker rules, and writing rules, monthly performance review | Otto scores, Tessa results | Updated rules, gold library | Nora, Silas |

Loop: Nora to Silas to Petra to Milo to Ruth to Vedant approves and publishes to Otto to Tessa to Leo and back to Nora and Silas. Monthly Leo performance review plus strategy check with Vedant.

Topics are locked to three. 1: Departure Protection and CS operator problems. 2: Markets move by people, the mimesis thesis. 3: Building in public as a student founder. Ideas outside these three are parked, not deleted.

The bar: 10,000+ impressions per post minimum, measured by Otto at 7 days after publishing. The bar is a target, never a guarantee. Every miss gets a written diagnosis from observed facts plus one specific change. Two misses in a row in the same bucket, method, or format flags a retirement candidate to Leo. Three misses in a row overall flags a system problem to Tyler.

First week runbook: workflows/first-week.md. Day by day, using only what the fleet already defines. Day 1: Nora interviews (2 to 4 questions), Silas builds the first idea bank, Tyler confirms slots, Leo starts the 40-person list as a draft. Day 2: Petra writes CPIO plans, Milo drafts (10 first lines, because the hook-schools test runs from the start), Ruth reviews. Day 3: Vedant publishes post 1 himself (School A version). Day 4: drafts 2 and 3, Vedant publishes post 2 (reframe-voice version, different day). Day 5: post 3 (Buy only if proof is real, else a Trust question), Tyler closes the week, Leo writes a baseline note, not changes. Empty state, stated plainly: no posts shipped before Day 3, Otto has no data and scores nothing in week 1 (first scores land at 7 days, in week 2), Leo's gold library and rubric are empty, the 40-person list is a draft until the first engager pull, the hook-schools test is logged but unscored.

## Hard rules (never break these)

- No em dashes ever, in any writing, captions, bios, scripts, DMs, docs, or code comments. Use commas, periods, colons, parentheses, or short sentences. This is a permanent rule from Vedant, 9 Dec 2026.
- Save-only on Instagram. No likes, follows, comments, or posts without Vedant's yes on each post. The one feed-build exception (17 follows, 23 likes, 17 saves on 9 Dec 2026) was explicitly authorized and is done, not a standing permission.
- No publishing without approval of the exact file, caption, and platform.
- No fake accounts. No autonomous posting. No warmed-account fleets.
- LinkedIn slow rules. Do NOT copy dibratto's 100 blank connection requests per week. No scraping LinkedIn. No bulk viewing. Public web search only. Stop if rate-limited. Never guess a LinkedIn URL slug or an email pattern. A blank with the source noted beats an invented contact detail. Research gives labelled LinkedIn search links built from name plus company, never a guessed profile URL. Verify name, company, and title on the actual profile before any send.
- Free tools only. No paid material. Dropped and never to be chased: Truejoat paid half, content.game paid products, Skool locked courses, HyperFrames Pro, Claude Design paid, Sandcastles paid, One Take Pro.
- No invented stats, quotes, case studies, or frameworks. Mark creator claims as their claims. If a number comes from a creator, say whose number it is and that it is not independently verified.
- Do not use `--no-check-certificate` or any other certificate bypass until Vedant decides that policy. Downloads here used the egress CA bundle with verification on.
- Vedant writes his own DMs. Draft DMs only when he asks, short and punchy, no em dashes, no pitch language.
- Do not claim something is done when it is not. Vedant corrected an early "done" on 9 Dec 2026: the fleet was built but the videos were not learned yet, so it was not done. The gap is now closed, but the lesson stands.

## Where the learning came from (sources)

- Hat Tip LinkedIn OS, Christian Di Bratto's repo (public, MIT). Cloned to workspace/linkedin-system/hattip-linkedin-os/. Restriction: plain text reads only from that clone. Never run git, build, install, or execute anything inside it. What was taken: funnel 40/40/20, CPIO plan before writing, review verdicts PASS/REVISE/RETHINK, methods, writing rules. The pack is written in our own words, informed by Hat Tip, attributed with a link, no Hat Tip branding.
- 10 LinkedIn videos from Vedant's Instagram DMs, watched in full on 9 Dec 2026, then downloaded and analyzed frames plus audio. Full analyses, transcripts, and frame notes are on the `research` branch. The 10: dibratto perfect week, dibratto reach fundamentals, dibratto Legora strategy, dibratto Lesson 1/10, dibratto new algorithm in 5th grade, dibratto slippery slide 1.2M, dibratto dangerous copywriter, Hormozi playbook, Saakshi writing 101, heystevetan 11 LinkedIn skills.
- 10 non-LinkedIn videos from the same DMs, stored separately on the `research` branch, kept OUT of the LinkedIn fleet: bart High Effort Era, quinn story arc, billion-context image, angus Forbes, Paul Graham, vic.aigrowth Claude editing, Claude marketing guide, X viral guide, angus Palantir, angus PR.
- Tier list correction: there is NO dibratto tier list video in the DMs. The tier list in the fleet came from dibratto's public reel of 21 Nov 2026 (instagram.com/reel/DgAugPUPLKn), found via web search. Never attribute it to the DMs.
- Serge Bulaev's 11 LinkedIn skills repo (github.com/sergebulaev/linkedin-skills). The repo lists 12 skills, the video says 11. Both are explained in the pack. The engagement tracker is the one that matters.
- Dibratto's tool stack (his claims, not verified): Claude Code plus Apify, Grok Bot on X, Claude Opus infographics, ChatGPT scheduled tasks, Fireflies transcripts, Traxy, Ordinal, Get Leads, Manus. The scraping step was NOT adopted. The 100 blank requests per week was NOT adopted.
- The @runbyved Instagram account: new Professional Creator account, bio winner from 50 variations, profile photo set 9 Dec 2026. Bio rule: do not write NITK or Mimesis in the bio, do not use the word power in the bio. Content direction: explaining things from first principles, how money is moving, how economies are moving, how thought works, psychology, people, understanding. Mission: change how you view everything. Do not state the topics plainly in the bio, imply them.

## The @runbyved account (what was done, in full)

This is the Instagram account the fleets serve. Nothing here is optional background; Codex must know it before touching anything Instagram.

- Account: @runbyved, https://www.instagram.com/runbyved/, display name Ved. A completely new account, signed in by Vedant himself on 9 Dec 2026. Switched to Professional, Creator type, category Digital creator, shown on profile.
- Bio work: 50 variations were written on 9 Dec 2026 (workspace/runbyved-reference/bio-variations.md). The winner scored 9.7 out of 10: "Ved, 20. Most of what you believe, you never chose. I take it apart on camera, one idea at a time. Follow along if you are too." Bio A1 was saved live first at 04:27 IST, then replaced at 04:37 IST by the 50-variation winner. Live bio note, read carefully: the delivery record says the winner went live at 04:37, but bio-variations.md still says "Not saved to Instagram. Current live bio is still A1." The two records conflict. Do not assume either one. Verify the live bio on the profile before writing about it or changing it.
- Bio QA from Vedant (9 Dec 2026): the live bio opens with an abstract claim and its follow line does not say what a follower gets. Two plainspoken alternatives were already given to him in chat. Leave the live profile alone. Do not re-pick the bio.
- Profile photo: his @prettymuchved front-facing sunlight photo, set 9 Dec 2026 at 04:34 IST and kept. He said he will change the other account himself.
- Feed build (9 Dec 2026, explicitly authorized, done, not a standing permission): 17 human creators followed, 23 videos liked, 17 videos saved and sorted into folders (Hooks, Scripts, Trial Reel Formats, CTAs and Guides, Brand Pitches), 31+ reels watched. The folders and the creators are documented in skill 68 (creator models).
- Save-only rule, permanent: no likes, follows, comments, or posts without his yes on each post. The feed build above was the one authorized exception.
- Posting account: @runbyved is the posting account, managed by Muse. Nothing posts without Vedant's yes on the exact file, caption, and platform.
- Closest creator model from the bio study: @socho.abhi (Tvisha Tuli, 829K). Great human creators use a real face photo.
- X account, for context: @vedaudits, confirmed 9 Dec 2026 via Vedant's own Chrome. Bio still says "Building Helixar | Making Vibe Marketing a thing now", link helixar.site, joined Sep 2025, 517 posts, 110 following, 75 followers. The bio is stale because Helixar was his previous company. Flag that stale bio before any X launch work. X works from his own browser; the cloud browser is still 403-blocked.

## What is implemented vs what is NOT implemented

Implemented and verified:
- Skill files 01 to 88 (90 files on disk including SOURCES-STATUS.md), plus the video fleet map and the LinkedIn fleet map.
- LinkedIn fleet pack on main: 32 files, 11 workflows, 8 knowledge files, 8 templates, first-week runbook. Pushed to github.com/social-autobots/linkedin-fleet.
- All 20 DM videos watched, downloaded, analyzed, folded into the fleet. Zero em dashes in the fleet files.
- Edits: podcast v7 at 18/20, shortform v7 at 16/20, QA reports, 250 drafts.
- Recap map of Dec 8 to 9 work.

NOT implemented yet (do not pretend otherwise):
- No LinkedIn posts have shipped through the fleet yet. Otto has no data. Leo's gold library is empty. The 40-person focus list is a draft until the first engager pull.
- Hook-schools test has not run. It is logged in skill 88 and ready, waiting on posts.
- Trend jacker: Vedant assigns it himself later. It is not built.
- X fleet: Steve exists as an adapter in the video fleet only. No standalone X agent fleet exists yet.
- Instagram, TikTok, Reddit, YouTube long-form, and podcast strategies are not built. Per-platform scope was defined by Vedant, not built.
- No automation is wired up: no schedulers connected, no Ordinal, no Traxy, no Get Leads, no posting integration. Everything that needs an account is manual until Vedant approves it.
- The video-editing MP4s are NOT in git (2.2GB, 115 renders). The video-editing branch holds the v7s, all QA reports, and a manifest of every render. The DM videos are NOT in git either (211MB). The research branch holds text analyses, transcripts, frame notes, and a manifest.

## What Codex should do next

1. Read this file, then docs/skill-index.md, docs/repos.md, and docs/roles.md. Then read the skill files you need, not all of them at once.
2. Do not re-decide the open decisions below. Those are Vedant's calls.
3. When Vedant asks for the next build, build it in the open: update the skill files, update this doc, update the maps, keep every cross-reference true. Never let the docs drift from the code.
4. Keep the loop honest. Never report impressions, scores, or learning without data behind them. If Otto has no data, say so.
5. Prefer small, verifiable steps. One change, one verification, then the next.
6. If you find a contradiction between skill files, do not silently pick a side. Record it as an open conflict in the relevant skill file and in this doc, and flag it to Vedant.

## Open decisions (Vedant's calls, do not decide these)

- Hook schools: Hat Tip bans reversal framing; Vedant's style uses "everyone thinks X" reframe openings. The fleet tests both (School A vs School B, plus Vedant's reframe voice as a third version). Pending Vedant's call after Tessa's log.
- Numbering collision: two files numbered 70 (70-agent-test-results.md and 70-audio-sound-captions.md) and two numbered 71 (71-editor-mcps-tested.md and 71-tribe-v2-evaluation.md). Refer by filename until Vedant decides renumbering.
- Skill 69 vs 73: skill 69 check 10 requires static keyword highlighting in captions; skill 73 retires static keyword highlighting from captions and keeps it on title cards, pops, and lower thirds. Decision pending.
- Certificate-bypass policy: one worker used --no-check-certificate for downloads. A sibling note said not to bypass verification. Do not bypass safety gates; log only until Vedant decides.

## Repo map and branch guide

- `main`: the LinkedIn fleet pack (SKILL.md, workflows/, knowledge/, templates/) plus these docs (CODEX.md, docs/skill-index.md, docs/repos.md, docs/roles.md). This is the branch to hand to Claude or Codex.
- `research`: all video learning. DM watch summary, Group A analyses/transcripts/frame notes, Group B notes, tier-list attribution correction, sergebulaev notes, dibratto stack notes, Hat Tip summary, docs/research-index.md. Text only, no MP4s, plus a manifest.
- `video-editing`: everything about video editing. All 90 skill files, the video fleet map, the v7 edits plus all QA reports, the 250 drafts, the agentic.james breakdown, the Figma filter, TRIBE v2 notes, and a manifest of all 115 renders. No other MP4s, by the size rule.

## What is NOT part of Social Autobots

The social-autobots org is scoped to socials only. LinkedIn, X, and Instagram, in that order. Nothing else belongs in this org. Vedant has other work. It is context, not part of this org. Do not mix it in, do not build for it here, and do not let Codex pull it into socials work.

- Mimesis: narrative-economics market intelligence, repo github.com/vdnthtml/mimesis. The people and market mapping is his passion project, separate lane.
- Helios: personal sovereign intelligence system, repo github.com/vdnthtml/helios, docs only. Helios Signal and Helios App 1 are separate directions.
- Kalesh: Twitter controversy and meme archive with Jay, repo github.com/jaypatil0812/kalesh. Fun side project.
- ABM Departure Protection: the commercial wedge, separate lane with its own tracker and sheet. Its operators are the LinkedIn fleet's Topic 1 audience, but the ABM work itself is not this org's job.

## How to use this repo

- With Claude: give it this repo and a task. It reads CODEX.md first, then the skill files it needs.
- With Codex: same. This file is written for you. Start here, then docs/skill-index.md for the skill files, docs/repos.md for the tools and repos, docs/roles.md for who does what.
- To run the LinkedIn fleet: follow workflows/first-week.md, then workflows/weekly.md. Tyler owns the calendar. Vedant approves every post.
- To learn from a new video: watch it fully, download it, analyze frames plus audio, write the analysis in the research branch style, fold the framework into the skill files, update this doc if the loop changes.
