# AI UGC factory — teardown to finished ad

Class: Structure — an end-to-end production pipeline (with reverse-engineering at the front).
Source post: https://x.com/EXM7777/status/2130026585709576278
Creator: Machina (@EXM7777) on X, 7 Dec 2026. He open-sourced the system as 4 agent skills, from teardown to montage.
GitHub repo: https://github.com/aferist777/ugc-app — "UGC Studio", open-source desktop app for AI UGC video.
Owner agents: Alex (short-form, owns it) → Carol (clips / highlights) → Wren (scripts) → Vera (checks the output against competitors).

## What it is, in one line

UGC Studio is a free desktop app that turns an idea into a finished AI-creator ad video — characters, script, talking head, B-roll, captions and edit, all in one window.

## The pipeline, in my own words

Run every AI-UGC ad through these 6 stages, in order. Do not skip stage 1 — it is the whole edge.

1. **Teardown the winners.** Collect winning TikTok / Instagram ads in the niche and analyse why each one converts — hook, claim, proof, pace — before writing anything.
2. **Build the creator from a reference.** Make prompts from reference images to generate a hyper-realistic AI creator: one consistent face (4K character sheet: front, side, back), outfits that keep the same person, places they stand in, and an ElevenLabs voice bound to them.
3. **Write the script in a proven voice.** Direct-response scripts matched to a proven competitor style, not invented from scratch. Hooks in forty kinds. A narrator can be built from a reference (a YouTube video or a text) so scripts take that person's style and delivery.
4. **Lock consistency across clips.** Same character, same voice, same look in every clip. If a line changes, only that line is re-made — never the whole video.
5. **Shoot it two ways.** Talking head: script becomes video line by line (mood + voice, frames, clips, timeline with captions). Voiceover + B-roll: script read aloud, stock B-roll laid under every sentence automatically, swap any piece in one click.
6. **Edit and ship 9:16.** Timeline editor (video / audio / subtitle / text lanes, cut silence in one key, 47 effects, captions with TikTok / Shorts / Instagram safe zones), then render a ready-to-post vertical ad.

Bonus stage — **Highlights:** a long video (podcast, interview, lecture, stream) becomes up to 20 vertical shorts. The AI finds the moments worth a short, the 9:16 frame follows faces / the speaker, punch-ins on key lines, captions in your style, music by mood.

## Costs (from the repo README, autumn 2026 prices)

- The app itself is free. You pay the AI services directly, and it shows the price before every paid press.
- Roughly: a picture $0.02–0.09; a second of video $0.012–0.79; a second of talking head $0.04–0.08; transcription $0.11/hour (or free with local Whisper). A 30-second talking head at 720p costs about $1.20 for clips plus a few cents for frames.
- Editing, cutting, captions, effects, face tracking and rendering are free — they run on your computer.

## How it works per platform

- Instagram Reels / TikTok (Alex, main use): full pipeline, 9:16, talking head or voiceover + B-roll. One winning teardown → one creator → many ads.
- YouTube Shorts (Alex / Carol): same ads, plus Highlights to cut long videos into Shorts.
- YouTube long (Bella): Highlights is the bridge — long video in, 20 shorts out, each pointing back.
- X (Steve): talking-head clips cut from the same session; keep them shorter and punchier than the Reels version.
- LinkedIn (Tyler): use the voiceover + B-roll route, not the AI-creator talking head — a synthetic face reads as an ad on LinkedIn. Keep the script, drop the fake person.

## Checks before using

- Did stage 1 produce a written teardown (hook / claim / proof / pace) before any generation? If not, stop.
- Is the same character recognisable across all clips? If the face drifts, the ad dies.
- Is every claim in the script true about the product? AI creators do not make a false claim okay.
- Did a human watch the final render before it ships? Yes, always.

## What to ignore / what was NOT verified

- Licence mismatch: a summary of the launch called it MIT; the repo itself says AGPL-3.0. Treat it as AGPL-3.0 until checked — that affects how we can reuse or ship it.
- The poster's claims (165K X followers, $1M earned) are his claims, not verified here. Use the pipeline because it is testable, not because of the numbers.
- Version 0.9, Windows only, still in development. No Mac/Linux build yet.
- "Scrape winning ads" — only study ads and content you have a right to reference. Never clone a real creator's face or voice without their consent.
- The README says the app turns the models' own safety checkers off wherever a model allows it. What we generate and publish is our responsibility — follow the terms of the services and the law where we live.
- The X post itself was read via a mirror (x.com is blocked here) plus the repo README; the video in the post was not watched.
