# Social Autobots: LinkedIn Fleet

Social Autobots is Vedant's org for the agents that run his social media. LinkedIn first, then X, then Instagram. This repo holds the LinkedIn fleet: a portable Claude and Codex skill pack that turns real buyer stories into drafted LinkedIn posts, reviews them, measures them against a 10k impressions bar, tests hooks and formats, and learns from the results.

For Vedant Swami, building mimesis. LinkedIn is his main channel for reaching Departure Protection buyers: CS operators at B2B SaaS, martech, and fintech startups, and founders.

Start with CODEX.md. It is the master brief for any AI that works in this repo. Then docs/skill-index.md (every skill file explained), docs/repos.md (every repo and tool, with honest implementation status), and docs/roles.md (every role, with responsibilities and handoffs).

## Branches

- `main`: this pack plus the docs. The branch to hand to Claude or Codex.
- `research`: all video learning. DM watch summary, Group A analyses, transcripts, and frame notes, Group B notes, tier-list attribution correction, sergebulaev notes, dibratto stack notes, Hat Tip summary, docs/research-index.md. Text only, no MP4s, plus a manifest.
- `video-editing`: everything about video editing. All 90 skill files, the video fleet map, the v7 edits plus all QA reports, the 250 drafts, the agentic.james breakdown, the Figma filter, TRIBE v2 notes, and a manifest of all 115 renders. No other MP4s, by the size rule (the full render set is 2.2GB).

## What it is

Nine named agents, one loop, one bar.

- Tyler, LinkedIn lead. Owns the system, routine, calendar, and final call on what ships.
- Nora, Writer. Interviews Vedant and mines call transcripts and interviews for real stories in buyers' own words.
- Silas, Strategist and Builder. Funnel 40/40/20, buckets, 20 idea bank, monthly calendar.
- Petra, Framework Picker. Picks the method plus tier list format and writes the CPIO plan per post.
- Milo, Post Maker. Drafts from the CPIO plan plus source only.
- Ruth, Checker. Reviews every draft: PASS, REVISE, or RETHINK.
- Otto, Impressions Checker. Measures every published post by hand from LinkedIn's own built in analytics.
- Tessa, Tester. A/B tests hooks, formats, and the two hook schools, one variable at a time.
- Leo, Learner. Feeds results back into the bank, the picker rules, and the writing rules.

## The loop (weekly)

Nora (interview and harvest stories) to Silas (ideas and calendar) to Petra (CPIO per post) to Milo (draft) to Ruth (review) to Vedant approves to Vedant publishes to Otto (measure against 10k) to Tessa (test) to Leo (learn, update bank, frameworks, and rules) and back to Nora and Silas.

Monthly: Leo's performance review plus strategy check with Vedant.

## The bar

10k plus impressions per post minimum. Measured by Otto on every post at 7 days after publishing. A miss gets a written diagnosis plus one specific change for the next post. Never promised as a guarantee. The loop is the mechanism to climb there.

Starting point: about 3,746 LinkedIn followers (Nov 9, 2026), so 10k means reaching beyond followers through the interest graph. The system is designed for that: 2 to 3 topics only for Topic Authority, and saves, comments, and dwell as the signals.

Vedant's LinkedIn topics (only these 3):

1. Departure Protection and CS operator problems.
2. Markets move by people (mimesis thesis: PERSON to BELIEF to CONTENT to PROPAGATION to ACTION to MARKET to OUTCOME).
3. Building in public as a student founder.

## How to install

### Claude

Claude Code reads skills from a skills directory. Copy the whole `linkedin-fleet-skill` folder into your Claude skills directory, then restart Claude Code if it is running.

Example, on a Mac or Linux machine:

```bash
cp -r linkedin-fleet-skill ~/.claude/skills/linkedin-fleet
```

Then invoke it by name (`linkedin-fleet`) or ask Claude to use the LinkedIn fleet skill for LinkedIn planning, drafting, review, measurement, testing, or learning.

### Codex

Codex reads skills in the same layout. Copy the whole `linkedin-fleet-skill` folder into your Codex skills directory.

Example:

```bash
cp -r linkedin-fleet-skill ~/.codex/skills/linkedin-fleet
```

Then invoke it by name (`linkedin-fleet`) in a Codex session.

Check your own Claude or Codex version for the exact skills path if the paths above do not match. Do not rename SKILL.md, and keep the workflows, knowledge, and templates folders beside it.

## How to use it

Start with Tyler's first-week workflow: `workflows/first-week.md`. It sets the fleet up, ships the first 3 posts, and ends with an honest empty state (nothing scored yet, Otto scores at 7 days). Then run the weekly loop in `workflows/weekly.md`. It routes each step to the right agent, workflow, knowledge file, and template.

Use the blank templates in `templates/` for onboarding, strategy, the idea bank, the calendar, idea cards, post drafts, post reviews, and performance reviews. They contain field headings and placeholders only, no invented example content.

## Hard rules

- LinkedIn only.
- Free tools only. No paid tool, no paid plan, no purchase.
- The fleet drafts only. No publishing, posting, liking, following, commenting, DMing, scheduling, or contacting anyone. Vedant approves the exact post, caption, and format, and publishes it himself.
- No invented stats, quotes, case studies, frameworks, or reference URLs. Every number traces to a source. If evidence is missing, mark the gap.
- No scraping LinkedIn or X. No automated comments, no pods, no generic AI posts.
- Do NOT copy Di Bratto's 100 blank connection requests per week. Vedant's slow LinkedIn rules stand: 5 minute buffer between sends, verify name plus company plus title before each send, skip if unverifiable, stop at any warning.
- Vedant writes DMs himself. Muse drafts a DM only when he asks.
- No em dash character anywhere in this pack.

## Sources and attribution

This pack is written in our own words. It does not copy any source text verbatim.

- Hat Tip LinkedIn OS, Christian Di Bratto, free MIT repo: https://github.com/ChristianDiBratto25/hattip-linkedin-os . Informs the system (interview, strategy, 20 ideas, CPIO, PASS, REVISE, RETHINK, weekly interview, performance review). No Hat Tip branding, no Calendly link.
- Di Bratto's 7 LinkedIn writing principles: Curiosity Gap, Authority Anchor, Slippery Slide, Four-Line Rule, Dwell Anchor, Payoff Contract, Read-Aloud Test.
- Di Bratto's perfect week for B2B tech founders (Mon top, Tue middle, Wed top, Thu middle, Fri bottom).
- Di Bratto's tier list, from his claims from 6,000 posts and 100M plus impressions, not independently verified. See knowledge/tier-list.md. The tier list came from his public reel of 21 Nov 2026, not from the DMs.
- The 9 methods: Strategic Tag, Industry Prediction, Borrowed Authority Teardown, Tech Stack, Unique Mechanism, Tweet Screenshot, News Headline, Bad Tactic Callout, "If I Were".
- CPIO: Convey, Package, Information, Order.
- Funnel: 40 percent top (Discover), 40 percent middle (Trust), 20 percent bottom (Buy).
- Melanie Goodman hook study (3,417 posts): personal story and confession openers win with one concrete detail; numbers in line 2 to 3; announcements and benefit led lines lose; questions as openers are weak, as closers they convert.
- Mike Bruce: 30 min per day routine, Mon POV, Tue how to, Wed framework, Thu proof, Fri question; comments 5 to 10 per day as distribution.
- Diana Felkina: 5 component system (strategy, craft, branding, outreach, engagement); every post has one job: attract, nurture, or convert.
- Buffer: carousels lead engagement, video leads reach, text leads dwell; links in body cost reach; hashtags demoted (0 to 3 max).
- LinkedIn Engineering Mar 2026 (via secondary sources): feed is LLM retrieval plus generative recommender, 1,000 plus past interactions as a sequence; dwell and skip are ranking signals; interest graph (only about 31 percent of feed from 1st degree connections); AI slop demoted.
- Di Bratto's stack, for context, not to copy blindly: the fleet uses free tiers and built in analytics only. Paid tiers are NOT adopted without Vedant's yes. The scraping step is replaced by manual public reads (no LinkedIn scraping).

Claims that are the creator's own (6,000 plus posts for 50 plus founders, 100M plus impressions, 1,061,491 impressions on the perfect week reel) are his claims, not verified. Say so wherever they are used.

## Pushing to GitHub

This repo lives in the Social Autobots org at https://github.com/social-autobots/linkedin-fleet. The `gh` CLI is logged in as vdnthtml. See PUSH.md for the original push steps. Normal workflow: commit on a branch, push to origin, open a PR if the change needs Vedant's review. Do not push to main without checking the docs still match the code.

## License

MIT. See LICENSE. Copyright Vedant Swami 2026.
