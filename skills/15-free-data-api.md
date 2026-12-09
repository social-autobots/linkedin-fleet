# Free Social API — free data for trend and creator research

Class: Checking — a free data source Vera uses to find what is working before Wren writes anything.
Source post: https://x.com/shengkunye/status/2130008191815864408
Creator: Shengkun Ye (@shengkunye, Monid), 7 Dec 2026. The post launched the "Free Social API" at freeapi.so.
Owner agents: Vera (owns it — research and checking) → Wren (turns findings into hooks and topics) → Steve (X trends) and Tyler (LinkedIn angles).

## What it is, in one line

One free key that lets an agent read public Reddit, TikTok and YouTube data — search, posts, comments, users, videos and transcripts — without a subscription.

## The framework, in my own words

1. **One key, three platforms.** Reddit, TikTok and YouTube through a single Monid key. Endpoints cover search, posts, comments, profiles, videos and transcripts.
2. **Free inside a cap.** 50 calls per hour, 200 per day, free. Past the daily cap there are paid endpoints — so design every research run to fit inside 200 calls.
3. **Three jobs it does for us.**
   - Find and vet creators, scored by @typesafeai Jev — small creators with outsized engagement, not just big follower counts.
   - Track mentions of us and our competitors.
   - Spot trending posts and hooks — what format is breaking out right now, before it saturates.
4. **Budget calls like money.** One research run = one question. Example: "top 20 breakout hooks in AI TikTok this week" is one run; do not burn calls re-pulling the same data.
5. **Store what you pull.** Save the transcript / post / numbers with the date. A hook spotted on Monday is evidence; a hook remembered on Friday is a guess.

## How it works per platform

- TikTok (Vera → Alex): spot outlier formats and hooks; feed the winners to Alex as "make a better version of this".
- YouTube (Vera → Bella): pull transcripts of breakout videos to study structure, not to copy words.
- Reddit (Vera → Wren): find the exact language people use about a problem — that language becomes hooks.
- Instagram / X / LinkedIn: NOT covered by the free tier. Monid's paid API covers them (from $0.0015/request). Do not assume free access there.
- Instagram / TikTok / YouTube content (Alex / Carol): use the API to find the format, then make our own version. Never re-upload someone else's clip.

## Checks before using

- Is the question written down before the first call? If not, the cap gets burned on wandering.
- Is the data public (posts, comments, transcripts)? Yes — that is what this is for. Never use it to pull private or logged-in data.
- Did we save the source link and date with every finding? If not, it cannot go in a skill file.

## What to ignore / what was NOT verified

- "100% free" means free inside 50/hour and 200/day. It is not unlimited, and the cap can change without notice — check freeapi.so before building anything on it.
- "We just killed Apify" is marketing. Apify still exists; this is a cheaper, narrower alternative, not a replacement for everything.
- The data comes through unofficial routes, not the platforms' own APIs. That is a ToS grey area: fine for public research, but do not build a product on it, do not republish scraped content as ours, and expect it to break or get rate-limited.
- The X post itself was read via mirrors and secondary coverage (x.com is blocked here); the post text matches across three independent sources, but the video/diagram in it was not watched.
- Creator scores "by Jev" are that system's scores, not verified here. Treat them as a shortlist filter, not a verdict.
