# Sandcastles content strategy — reverse-engineer any creator from data

Class: Checking skill — reverse-engineer any creator's winning content strategy inside Claude using the Sandcastles connector, instead of guessing from scrolling.
Source: Skool Applied AI, Free Resources, guide 8 — "Sandcastles Content Strategy" (Max Johnson, 9 pp.). Read as PDF 8 Dec 2026. No videos watched.
Owner agents: Vera (Checker — runs the analysis, owns the weekly workflow) → Wren (turns patterns into video ideas).

## Needs

A paid Claude plan and a Sandcastles account. Neither is set up here.

## The problem, in my own words

"Most creators spend hours scrolling through their niche, trying to reverse-engineer what's working. Then they guess. And most of the time, they guess wrong." Manual research can't keep pace with the volume of data that explains performance — you can watch twenty videos and miss the pattern hiding across two hundred. The real signal is buried in aggregate data: which hook types are driving views across an entire channel, which formats consistently outperform, which topics are resonating in your niche right now.

"Content creation without data becomes reactive. You copy what competitors just did, post on schedule because it's Tuesday, and wonder why nothing compounds. Systematic research replaces guesswork with repeatable decisions."

Sandcastles: 100K+ creators using it, 1 to 2hrs saved daily on research tasks, 3 platforms tracked (Instagram, TikTok, YouTube). It tracks any channel, scores every video by outlier performance, and gives full transcripts with in-depth analysis of hooks, storytelling structures and formats.

## How Sandcastles works — four core features

1. **Channel tracking and watchlists** — add any creator or channel across all three platforms; Sandcastles monitors their output continuously and ranks videos by outlier score, so you always see what's performing, not just what's recent.
2. **Outlier score ranking** — every video gets an outlier score: how much it over-performed relative to the channel's baseline; sort by outlier score over any timeframe (14, 40, 90 days) to find the true standouts, not just the most viewed.
3. **Full transcript and deep analysis** — every outlier video comes with a full transcript plus a detailed breakdown of its hook type, storytelling structure, format and style — what tells you why a video worked, not just that it did.
4. **Hook Engine and script tools** — once you know what's working, Sandcastles generates hook variations using proven templates that have driven millions of views; these feed directly into its scriptwriting tools or export into Claude.

The Claude connection: Sandcastles exports analysis directly into Claude via its MCP connector, so Claude gets structured data it can reason over.

## Setup — the connector (MCP, a live data bridge)

1. Create a Sandcastles account.
2. Inside Sandcastles, add the channels you want to analyse (competitors, top creators in your niche, or your own channel).
3. In Claude, go to Settings, then Connectors; search for Sandcastles or add it as a custom connector using the MCP server URL from your Sandcastles account settings; authorise via OAuth when prompted.
4. Click the + button at the bottom of any Claude chat, select Connectors, and toggle Sandcastles on.
5. Paste a channel link or name a creator from your watchlist — Claude pulls their top performing videos, scores them by outlier performance, and begins the analysis automatically.

Availability: Claude Pro, Max, Team and Enterprise; accessible via claude.ai, Claude Desktop and the mobile apps once connected. Note: the exact first step of the connector setup was only partially visible in the guide PDF — the five steps above are as captured; re-check Sandcastles' own settings page when setting it up.

## The three analysis prompts

- **Prompt 1 (your own channel):** "Analyse my channel from the last 40 days. Show me the top outlier videos, why they performed, and which hook type is working best. Tell me which videos I should remake."
- **Prompt 2 (competitor analysis):** ask for the competitor's top outliers, their hook types, formats and topics, ending "...and topics. Give me a content strategy I can use this week."
- **Prompt 3 (best vs worst):** "Compare my top 5 outliers with my 5 worst performers. What's different about the hook, the opening 3 seconds, and the storytelling structure?"

Pattern analysis → actionable output table: which hook types drive views → videos to remake or expand; repeating topic formats → hook templates to replicate; storytelling structures used → topics with proven demand; optimal video length patterns → angles your competitors missed; titles and thumbnail styles → a ranked content priority list.

"How Max uses this: Running this on his own channel for the last 40 days surfaced one specific hook type that was outperforming every other format by a significant margin. Claude identified it automatically from the outlier data. That kind of insight changes which videos get made next."

## Weekly workflow (3 steps)

1. **Run the channel recap** — pull the top outliers for your channel or a competitor's; set the timeframe to whatever gives a meaningful sample (40 days is a good default for most active channels).
2. **Extract the repeating patterns** — ask Claude to identify what's consistent across the top performers: hook type, opening format, topic category, video length; the pattern that appears across multiple outliers is the signal worth building on.
3. **Generate your video ideas from the signal** — give Claude your niche, your voice, and the patterns it found; ask it to generate five to ten video ideas using the hook types and formats that are proven to outperform — these are not guesses, they're built on what is already working in your space.

"This workflow replaces hours of manual research with a structured, data-backed process you can repeat every week. Instead of guessing what content works, you pull the answer straight from the data."

Closing (from the guide): "Stop guessing. Pull the data. The content strategy of any creator on Instagram, TikTok, or YouTube is now readable. Their hook types, their best formats, their outlier patterns. All of it is in the data. Connect Sandcastles to Claude and you stop guessing what to make next. You ask, and the answer comes back from the data."

Links: sandcastles.ai; Claude Connectors at claude.ai/settings.

## Checks before using

- Needs a paid Claude plan + a Sandcastles account. Neither bought here; do not buy without Vedant's yes.
- This is the paid, data-backed version of skill 04 (100-reel breakdown) and skill 42 (viral outliers). Use it when the free manual version is too slow, not instead of it.
- Outlier score is relative to a channel's own baseline — a 5x outlier on a small account is not the same as a 5x outlier on a big one.
