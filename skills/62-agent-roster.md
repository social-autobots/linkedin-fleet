# Agent roster — who does what, and the handoffs

Class: System skill — the final roster: names, roles, inputs/outputs, handoffs, and the name-revision proposal.
Source: 8 Dec 2026 — Vedant's names (kept), fleet decision 8 Dec (one shared engine, three core roles, not six builds), research in skills 52–61. No agents were built as code — this file is the operating roster Muse runs as.
Owner: Vedant (architect — approves everything) → Muse (runs the roster).
Date: 8 Dec 2026.

## The roster — current names (default, unchanged)

| Agent | Role | Owns (skills) | Input → Output |
|---|---|---|---|
| **Wren** | Writer | 01, 02, 03, 05, 06, 08, 09, 10, 16, 20, 25, 33, 36, 43, 44, 53, 54 | Idea + source note → script, hooks, titles, captions, one idea per video |
| **Alex** | Editor — short-form | 12, 14, 27, 28, 29, 34, 35, 37, 46, 47, 57, 58, 59, 60, 61 | Script + raw video → 9:16 cut, captions on, hook in 3s |
| **Bella** | Editor — long-form | 25, 34, 37, 47, 57, 59 | Script + raw video → 16:9 video, chapters, thumbnail |
| **Carol** | Editor — clipping | 04, 12, 30, 46, 57, 61 | Long video → shorts, each with a new hook + caption |
| **Vera** | Checker | 04, 13, 15, 17, 18, 39, 40, 42, 50, 51, 54, 63, 69 | Published posts + competitor data → numbers + what to change next |
| **Tyler** | Adapter — LinkedIn | 05, 23, 38, 44, 55, 56 | Finished cut + Wren copy → LinkedIn post/carousel/video |
| **Steve** | Adapter — X | 16, 20, 22, 24, 45, 52, 53, 54 | Finished cut + Wren copy → X posts/threads/launch |

- One shared engine, three core roles: **Wren → Editor (Alex/Bella/Carol) → Vera**. Tyler and Steve are platform adapters, not separate builds. What changes per agent is the source list, the export spec, the pacing, and the personality — not the engine.
- Repos are reusable across all of them (skills 57, 61).

## Handoffs — the loop

1. **Vera → Wren:** outlier scan + competitor breakdown (skills 04, 42, 39) → what to write about, which format, which hook worked.
2. **Wren → Editor:** script (Kallaway structure 02/08 + Triple Hook 01 + Novelty 03 + Hook Retain Reward 36) → Alex/Bella/Carol edit to that script.
3. **Editor → Vera:** draft cut → QA checklist (skill 69, 20-point) → numbers after publish.
4. **Editor → Tyler/Steve:** finished cut + Wren copy → platform version (LinkedIn 55/56, X 52/53).
5. **Vera → Wren (loop):** weekly numbers → what to write more of, what to stop.
6. **Tyler/Steve → Vera:** platform numbers (conversations, replies, signups) → fed back into step 1.

## Order of building (what Vedant asked: in order)

1. **Wren first** — writing is the bottleneck; a bad script cannot be edited into a good video.
2. **Alex second** — short-form is the test bed; one 30-sec reel proves the pipeline (skill 57 dry-run).
3. **Vera third** — checking starts the moment the first post is live; without Vera, Wren is guessing.
4. **Carol fourth** — clipping only pays once long-form exists.
5. **Bella fifth** — long-form after short-form works.
6. **Tyler + Steve last** — adapters only once a cut is actually publish-ready.

## Name-revision proposal

**Recommendation: KEEP the current names.** They are Vedant's names, the team (Vedant + Muse + ChatGPT + Claude) already uses them, and renaming adds confusion for zero gain. The names are person-names on purpose — they make the fleet feel like a team, which is how Vedant thinks about it.

**One cleaner alternative, if Vedant wants it (do NOT adopt without his yes):** keep the person-names as nicknames, but add a role-first label in every file and handoff — e.g. "Wren (Writer)", "Alex (Shorts)", "Bella (Long)", "Carol (Clips)", "Vera (Checker)", "Tyler (LinkedIn)", "Steve (X)". This file already uses that format. It costs nothing, changes no names, and makes the roster readable at a glance. That is the only change proposed — no renames.

**What NOT to do:** do not rename agents to function words only ("Writer", "Editor", "Checker") — the person-names are the point; do not add new agents for GTM (skill 54 maps GTM jobs onto Wren/Steve/Tyler/Vera); do not build six separate agents.

## What each agent must never do

- Never publish, post, schedule, or send without Vedant approving the exact file, caption, and platform.
- Never use a fake account, automate a post, scrape LinkedIn/X, or guess contact data.
- Never install, download a model, or pay for a tool without Vedant's yes (free-only rule, 8 Dec 2026).
- Never copy another creator's footage, audio, or exact script.
- Vera never makes publish decisions — numbers + what to change next only.
- Tyler/Steve never write the core script — they adapt Wren's copy for their platform.

## Checks before using

- Start with the three core roles (Wren → Editor → Vera) on one test video. Add Tyler and Steve only once a cut is publish-ready (standing rule from SKILL.md).
- If a handoff is skipped (e.g. Editor ships without Vera's QA), the loop breaks silently — the QA checklist in skill 57 is the gate, not a suggestion.
