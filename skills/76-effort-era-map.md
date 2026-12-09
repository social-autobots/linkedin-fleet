# Effort Era Map — Kane / Sandcastles skill, adapted free-only

Class: System skill — places our videos and our niche on the Effort Era spectrums (format effort, layout polish, formula crowding), renders the Effort Map, and recommends the next 5 formulas to shift up the premium stack.
Source: `/tmp/effort-era-map/effort-era-map/SKILL.md`, the full Effort Era Map skill (Kane / Sandcastles), filed 9 Dec 2026 from a file Vedant sent. The skill file is the companion to the Effort Era lead magnet ("We're entering the Effort Era: lazy copy/paste formats are hitting oversupply; premium formats are rewarded disproportionately in trust and buying").
Owner agents: Vera (Checker, owns the map and the scoring) → Wren (Writer, picks only formulas the map says are open) → Alex (short-form, executes the layout).
Date: 9 Dec 2026. Free-only rule stands.

## FREE-ONLY ADAPTATION — READ FIRST

Sandcastles is a PAID tool (credits per video analysis, paid account). Vedant dropped all paid tools on 8 Dec 2026. Every Sandcastles-dependent step in the original skill is therefore **DROPPED** and marked below. Nothing in this file costs money or credits.

- DROPPED: `channel_recap`, `search_my_videos`, `search_all_videos`, `analyze_video` (1 credit per video), `get_video_details`, `top_formats`, `top_topics`, `discover_channels`, `list_workspaces` / `switch_workspace`, the Sandcastles watchlist, and the xlsx/HTML report that depends on Sandcastles payloads.
- FREE ROUTE (replaces all of the above): classify by hand from title, hook, thumbnail, and transcript. The transcript comes from faster-whisper (already on the VM). The thumbnail is a frame grabbed with ffmpeg. The niche is not a Sandcastles watchlist, it is the 17 followed creators plus the saved reference reels in `~/workspace/runbyved-reference/` — real videos we have already watched, liked, and saved. No credits needed, ever.
- What survives untouched: the thesis, both scoring tables, the stack score formula, the four quadrants, the Next 5 method, the "map is the payoff" rule, and the editable-classification rule. Those are the skill. The Sandcastles API was only the plumbing.
- Relationship to skills 26/27/28: those hold the same tables from the Figma Lego Bricks board. This file is the working skill that turns the tables into a map and a decision. Skill 39 (Sandcastles outlier strategy) is the paid sibling — its credit-based steps are dropped under the same rule; its outlier thinking survives in skill 42.

## The thesis

Every video is two decisions. A **format** is how the information is explained (listicle, breakdown, case study). A **visual layout** is how it is shown (yap, greenscreen, split screen, clone). Green screen is not a format. Listicle is not a layout. A **content formula** = topic + format + layout. Cheap formats on raw layouts are where everyone piles in (oversupplied, decaying); high-effort formats on premium layouts are where the lane is still open. The move is to **shift up the premium stack**.

## Operating rules (non-negotiable)

- **The map is the payoff.** Never substitute prose for the visualization. A table of scores without the 2x2 map is not the deliverable.
- **Classify from evidence, present as editable.** Format and layout calls are a best read of the title, hook, summary, and thumbnail. Show them in a table Vedant can correct before any conclusions are drawn. Never present a classification as a verdict.
- **Effort does not equal good, raw does not equal bad.** A raw layout still works when the format or the words carry the video. The claim is narrower: *low-effort format + raw layout* is the crowded corner. Say it that way.
- **Their niche = their follows + saved reels.** Competitors come from the 17 followed creators and the saved reference reels. Never add a channel to the niche set without an explicit go-ahead.
- **No jargon without translation.** "How much this video beat your usual numbers" before you ever say "outlier score".
- **Small samples get flagged.** Always surface `n` next to any pattern.

## The reference data (the scoring engine)

### Formats — effort score (Kane's ranking question: *how long from zero to done on one video?*)

Educational formats only. Storytelling formats are classified but not scored on this spectrum (see below).

| Format | Effort | Why |
|---|---|---|
| Yap | 1.0 | Point camera, talk. No prep, no assets. |
| Listicle | 2.0 | Pick a number, list the items. Minutes to script. |
| Q&A | 2.5 | One question, one answer, pulled from comments/DMs. |
| Common Trap / Mistake | 3.0 | Name the mistake, give the fix. Light structure. |
| Reaction | 3.5 | Needs a clip to react to + a real take on it. |
| Problem → Solution | 4.0 | Frame a pain, then walk the fix. Some structure to script. |
| A vs B Comparison | 4.5 | Two sides to research and stage; contrasts must be real. |
| Levels | 5.0 | 3+ tiers of the same thing, each shown, escalating setups. |
| Ranking / Tier List | 5.5 | Many items to evaluate + a defensible ordering. |
| Breakdown / Explainer | 6.5 | Research a thing deeply, then simplify it with visuals. |
| Tutorial | 7.0 | Every step has to be shown and actually work on camera. |
| Scenario | 7.5 | Invent a fictional situation, then act or build it out. |
| Case Study | 8.5 | Go find the facts, verify them, document the proof. |
| Challenge | 10.0 | Actually go do the thing, on camera, start to finish. |

Storytelling formats (About Me, Day In The Life, Episodic Series / Social Show, Hero's Journey, Interview Clips, Personal Learning / Epiphany, Personal Update, Skit / Humor): tag them `storytelling`, give them a **provisional** effort score if they need plotting (About Me 3, Personal Update 2, Personal Learning 3.5, Q&A-style Interview Clips 3, Day In The Life 5, Skit/Humor 6, Episodic Series 7, Hero's Journey 8) and mark those dots hollow in the map. Say plainly they are provisional.

### Visual layouts — polish score (Kane's question: *to a non-editor scrolling past, how polished does this look, 0 raw to 10 premium?*)

Grouped by family. 31 layouts.

| Family | Layout | Polish |
|---|---|---|
| Studio / Set | Car Yap | 1.0 |
| Studio / Set | Office / Room Yap | 1.5 |
| Studio / Set | Podcast Clips | 3.5 |
| Studio / Set | Whiteboard | 4.0 |
| Studio / Set | Comparison / Clone | 5.5 |
| Studio / Set | Split Screen | 6.0 |
| Studio / Set | Full Screen / Hybrid | 7.0 |
| Greenscreen | Notes / Article Greenscreen | 2.0 |
| Greenscreen | Reaction Greenscreen | 3.0 |
| Greenscreen | Visual Greenscreen | 5.0 |
| Faceless | Text Conversation | 2.5 |
| Faceless | Gameplay Narration | 3.0 |
| Faceless | Reaction Explainer | 3.5 |
| Faceless | Clipping (Movie / TV / Podcast) | 5.0 |
| Faceless | Physical Explainer | 6.0 |
| Faceless | Visual Explainer | 7.0 |
| Faceless | Animation | 8.5 |
| In-World (Vlog) | Man on Street (Single) | 3.5 |
| In-World (Vlog) | Vlog POV (no spoken audio) | 4.0 |
| In-World (Vlog) | Man on Street (Multiple) | 4.5 |
| In-World (Vlog) | Vlog Music (no spoken audio) | 5.0 |
| In-World (Vlog) | Vlog Interactive (direct to camera) | 5.5 |
| In-World (Vlog) | Vlog Timelapse | 6.0 |
| In-World (Vlog) | Vlog Reflective (voiceover only) | 7.0 |
| In-World (Vlog) | Vlog Hybrid (direct + voiceover) | 8.0 |
| In-World (Skit) | Skit (Lip-Sync) | 1.5 |
| In-World (Skit) | Skit (Solo) | 4.0 |
| In-World (Skit) | Transformation Reveal | 5.0 |
| In-World (Skit) | Group Skit | 7.5 |
| Other | Stop-Motion | 9.0 |

### Derived numbers (used everywhere below)

- **Stack score** = (format effort + layout polish) / 2, 0–10. This is the cell shade on the Effort Map grid.
- **Quadrant** (split at 5 on each axis): effort < 5 and polish < 5 → **Crowded Corner**; effort < 5 and polish ≥ 5 → **Carried by the Edit**; effort ≥ 5 and polish < 5 → **Carried by the Research**; both ≥ 5 → **Premium Stack**.

### How to classify a video without Sandcastles (free route)

Apply in this order of precedence:

1. **Exact/near name match** on what the video plainly is: `listicle` → Listicle, `tutorial` → Tutorial, `comparison` / `a_vs_b` → A vs B Comparison, `tier_list` / `ranking` → Ranking / Tier List, `case_study` → Case Study, `challenge` → Challenge, `explainer` / `breakdown` → Breakdown / Explainer, `mistake` / `common_trap` → Common Trap / Mistake, `problem_solution` → Problem → Solution, `qa` / `question_answer` → Q&A, `levels` → Levels, `scenario` / `hypothetical` → Scenario, `reaction` → Reaction, `yap` / `talking_head_opinion` → Yap; `day_in_the_life`, `skit_humor`, `heros_journey`, `about_me`, `personal_update`, `epiphany`, `episodic`, `interview` → the storytelling set.
2. **Layout descriptor match** from watching the video or its frames (family keywords): `car` → Car Yap; `talking head`/`studio`/`room` with no b-roll → Office / Room Yap; `podcast`/`mic` → Podcast Clips; `whiteboard`/`pen and paper` → Whiteboard; `clone`/`two versions of the creator` → Comparison / Clone; `split screen`/`stacked` → Split Screen; `full-screen b-roll cut to a-roll` → Full Screen / Hybrid; `green screen` + `notes`/`article`/`screenshot` → Notes / Article Greenscreen; `green screen` + `reacting to a video` → Reaction Greenscreen; `green screen` (other) → Visual Greenscreen; `text messages`/`chat` → Text Conversation; `gameplay` → Gameplay Narration; `faceless` + `reacting`/`screenshots of posts` → Reaction Explainer; `movie`/`tv`/`podcast clips` → Clipping; `hands`/`physical objects`/`overhead` → Physical Explainer; `faceless` + `b-roll` → Visual Explainer; `animation`/`motion graphics only` → Animation; `street interview` (one/many) → Man on Street (Single/Multiple); `POV`/`first person` → Vlog POV; `music only` → Vlog Music; `walking and talking to camera in world` → Vlog Interactive; `timelapse` → Vlog Timelapse; `voiceover over in-world footage` → Vlog Reflective; `in-world direct + voiceover` → Vlog Hybrid; `lip sync` → Skit (Lip-Sync); `skit` + one person → Skit (Solo); `before/after`/`transformation` → Transformation Reveal; `skit` + multiple people → Group Skit; `stop motion` → Stop-Motion.
3. **Judgment fallback** from title + hook + summary + thumbnail when the video itself cannot be watched. Mark those rows `confidence: low` in the table.

Any video that fails all three stays `unclassified` and is excluded from scoring, never guessed silently.

## Stage 0 — Silent triage (free version)

- **Whose videos?** Ours (@runbyved edits) or a reference creator's. If unclear, ask once.
- **Window.** Default 90 days. Only ask if Vedant hints at something else.
- **Video data supplied** (CSV / pasted titles + views / a folder of mp4s)? Use it. A folder of reference reels in `~/workspace/runbyved-reference/` counts as supplied data.
- **No Sandcastles workspace step.** There is no workspace to switch. Skip it entirely.

## Stage 1 — Pull our videos (free version)

1. List the videos to score: our finished edits (v2/v3 files in `~/workspace/video-edits/`) plus any published @runbyved posts, with title + views where known.
2. **No analysis gate, no credits.** There is nothing to pay for. Transcribe with faster-whisper if a transcript is needed, grab a thumbnail frame with ffmpeg.
3. For each video keep: title, source file or URL, thumbnail, view count (if known), published date (if known), topic, spoken hook (first line of transcript), format, layout. Write `user_videos.json` in the run folder.
4. CSV/paste fallback: accept any columns; the minimum is title + views. Compute a stand-in outlier as views divided by the median views of our own set.

## Stage 2 — Classify and score every video

For each video produce: `format, format_effort, layout, layout_polish, stack_score, quadrant, confidence, topic`.

**Show the table before drawing anything** — title (truncated), format, layout, the two scores, quadrant, confidence — sorted by views desc. One line: "These are my reads from the titles, hooks, and thumbnails. Anything wrong? I'll fix it before I plot." Apply corrections, then proceed. If Vedant says "looks right" or does not object after one prompt, continue.

Compute our aggregates:

- `n` per quadrant and share of videos per quadrant
- **Performance by quadrant**: median outlier score and median views per quadrant (the headline: does our premium work actually beat our crowded-corner work?)
- **Effort-weighted centroid**: views-weighted mean of (format_effort, layout_polish) — the single dot that says "you are here"
- **Formula list**: distinct (topic bucket, format, layout) triples with n, median outlier

Topic bucket: collapse topics into 4–8 buckets by keyword clustering. For @runbyved the buckets start as the 5 mission pillars (Money, GTM, AI, Worldview, New concepts). Show the buckets and let Vedant rename them.

## Stage 3 — Place the niche on the same spectrums (free version)

The niche is the **17 followed creators plus the saved reference reels**. No Sandcastles pull; instead:

- For each saved reel in `~/workspace/runbyved-reference/`, classify format + layout by watching it (or from its README line), note its creator, views/likes if known, and its formula triple.
- For each followed creator, note their dominant formulas from the reels of theirs we have watched (skill 68 holds the per-creator models).
- Exclude our own channel from the niche set. Compute per creator: centroid (format_effort, layout_polish), n, median outlier (where views are known). Compute per (format, layout) cell: **crowding** = number of niche videos in the cell divided by total niche videos, and **reward** = median outlier of niche videos in the cell (only when n ≥ 3).
- Layout reads from thumbnails alone get `confidence: low`. Say so in the report, once.
- If the niche set is thin (fewer than ~20 videos classified), say the niche layer is thin and the map is a first pass, not a verdict.

## Stage 4 — Build the report

Produce a single self-contained HTML file (inline CSS/JS; no external assets; SVG for the charts) and deliver it. Sections, in order:

1. **Header + verdict line.** "You're in the [quadrant] — [x]% of your videos, but [y]% of your top-quartile views come from the [quadrant]." One sentence, from the numbers.
2. **Spectrum 1 — Formats by effort.** Horizontal axis 0–10. The 14 educational formats as ticks. Our videos as dots on the axis (jittered vertically), sized by views, colored by quadrant; a bar under each format showing niche crowding.
3. **Spectrum 2 — Layouts raw → premium.** Same treatment, grouped by family (six thin swimlanes).
4. **The Effort Map (the payoff).** 2×2 scatter: x = format effort, y = layout polish; the four quadrants shaded (Premium Stack tinted orange); quadrant names in the corners; our videos as filled dots sized by views (hover: title, format, layout, views, outlier; click: opens the source URL in a new tab); our centroid as a large ringed dot labeled "you"; each niche creator's centroid as a small grey dot labeled with their handle; optional toggle to show all niche videos. Storytelling-format dots hollow.
5. **Formulas, crowded → open.** Horizontal axis. Every (topic bucket + format + layout) triple seen in ours + niche, positioned by crowding (left = most crowded), dot color = niche reward (grey → orange by median outlier), our own formulas outlined in blue. One-line caption: "the more of a content type that exists, the less it performs — novelty → adoption → saturation → decay."
6. **The Read.** Four short paragraphs: (a) where our views actually come from by quadrant, with n; (b) what the niche is piling into (top 3 crowded cells) and whether those cells still reward (median outlier); (c) open cells that reward — high stack score, low crowding, n ≥ 3 in niche; (d) the honest caveats: sample sizes, low-confidence layout reads, provisional storytelling scores.
7. **Next 5 formulas.** See Stage 5.
8. **Method note.** Two lines: the two ranking questions, the split at 5, and that scores are Kane's team's judgment calls, editable.

Also write a scored spreadsheet (xlsx or csv) with sheets: `your_videos` (every field + scores), `niche_videos`, `cells` (format × layout: our n, niche n, crowding, reward, stack score), `formulas`.

## Stage 5 — Recommend: the Next 5

Every recommendation is a **one-step shift** from something that already works for us — never a leap to the far corner. Generate candidates and rank:

1. Start from our top-performing formulas (by median outlier, n ≥ 2) and our effort-weighted centroid.
2. For each, generate neighbours: same topic + same format + the next layout up in polish (within the same family first, then any family); same topic + same layout + the next format up in effort; and both moves together.
3. Score each candidate = `stack_gain` (candidate stack score − source stack score, capped at 3) × `open` (1 − niche crowding in that cell) × `reward` (niche median outlier in that cell, normalised 0–1, default 0.5 when n < 3) × `feasibility` (1.0 if we have already used that layout family or format, 0.7 otherwise).
4. Pick the top 5 with at most two per source formula. For each, output: the formula as `Topic + Format + Layout`, the move in plain words ("Same A vs B format, film it as a clone instead of pointing"), the numbers behind it (stack score before → after, niche crowding, niche reward, n), and one example video from the niche or saved reels that does it.
5. Close with **one** sentence naming the single biggest lever (usually either "your layouts are fine, your formats are cheap" or the reverse).

If our best work is *already* in the Premium Stack, say so and shift the advice to consistency and topic breadth rather than manufacturing an effort gap.

## Output shape (in chat)

Lead with the verdict line. Then the classification table (Stage 2) if not yet confirmed. Then deliver the HTML report and the spreadsheet, then the Next 5 as a short numbered list, then the one-sentence lever. Keep chat prose tight — the report carries the detail.

## Edge cases

- **Few videos (< 8):** run it, flag that the quadrant read firms up with more posts.
- **Everything classifies to one layout** (common: all Office Yap): that *is* the finding — the map is a vertical line; say it plainly and make the Next 5 about layouts.
- **No views yet (@runbyved has 0 posts):** the map runs on formulas and crowding only, no performance read. Say so. The first performance read comes after the first posts.
- **No analysis credits / user declines:** not applicable here. There are no credits. Classify by judgment from title + thumbnail, mark every row low-confidence, and say the report is a first pass.
- **Lead-magnet context:** if Vedant arrived from the Effort Era post, the example videos behind every tick on the spectrums live in skills 26–32 (Figma board) and skill 68 (creator models), not behind a Sandcastles paywall.

## What this file does NOT do

- It does not call Sandcastles, spend credits, or need any account.
- It does not invent a niche. If the follows + saved reels are thin, the map says so.
- It does not score storytelling formats on the effort spectrum. Provisional scores only, hollow dots, labeled as such.
