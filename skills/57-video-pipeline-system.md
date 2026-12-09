# Video pipeline system — ingest to export, with the free-only tool per step

Class: System skill — the full editing pipeline: ingest → transcript → rough cut → storyboard → B-roll → motion → sound design → beat-sync → colour → export → QA. One shared pipeline for Alex (short), Bella (long), Carol (clips).
Source: research 8 Dec 2026 — verified repos in skills 58–61, plus existing skills 35, 37, 41, 46, 48. Builds on the pipeline in SKILL.md — this file adds sound design, art styles, MCP steps, and the free-only choice per step. Nothing here was installed or rendered; the dry-run below is a plan on paper.
Owner agents: Alex (short-form — owns the pipeline) → Bella (long-form) → Carol (clipping) → Vera (Checker — QA gate). Wren writes the script before any step starts.
Date: 8 Dec 2026. Free-only rule (Vedant, 8 Dec 2026): no paid tiers, no paid software. Gemini is NOT used — test with Muse's own model only.

## The pipeline — 12 steps, one tool per step

| Step | What happens | Free-only tool | Paid alternative — NOT used |
|---|---|---|---|
| 1. Ingest | Copy raw file to `~/workspace/`, never edit the original. Check duration, resolution, audio. | ffmpeg (`ffprobe`) — already installed | — |
| 2. Transcript | Word-level transcript with timestamps. | faster-whisper (CPU, small/tiny model) — skill 61 | Whisper large on GPU |
| 3. Rough cut | Cut false starts, pauses, dead air, repeated takes, on word timings. | auto-editor (silence/motion cut) + ffmpeg-skill; rough-cut skill only after a small test | Ghost Editor (Mac-only) |
| 4. Storyboard | Motion graphics planned as reviewable static frames; Vedant accepts/revises/rejects each frame before animating. | storyboard skill (skill 48 list) / Motion Canvas editor | — |
| 5. B-roll | Cover cuts where the picture adds meaning; free stock with licence check + source link per clip. | free-b-roll skill (Pixabay/Pexels/Unsplash); Collage B-Roll | Stock subscriptions |
| 6. Motion graphics | Only where they explain or emphasise. | Manim (diagrams) / Motion Canvas (vector + kinetic type) / GSAP (via Remotion/HTML) / pixelfx (transitions) / Lemo Opuscar (stylised film) / Video ShotCraft (product promo) | HyperFrames Pro (Reverse Any Video) |
| 7. Art styles | Stylised looks applied as a step, not as the whole video. | AnimeGANv3 (anime look, non-commercial) / ComfyUI (style transfer, GPU-gated) / ffmpeg filters (VHS/retro/grain) — skill 59 | Paid style models |
| 8. Sound design | Clean voice, music, SFX, loudness. | DeepFilterNet or noisereduce (denoise) → pyloudnorm (LUFS) → MMAudio (SFX, ≤8s, non-commercial) / AudioCraft (music/SFX, weights non-commercial) — skill 58 | Paid music libraries |
| 9. Beat-sync | Tempo + onsets first, cuts on the beat, watch once through. | librosa (tempo/onsets) + BeatNet/madmom (search-found, verify before use) | — |
| 10. Colour + grade | Consistent look, exposure fix, upscale if needed. | ffmpeg filters / OpenColorIO (not yet checked — verify before use); Real-ESRGAN (upscale, GPU-heavy) | DaVinci Studio colour tools |
| 11. Export | One file per platform from the same master cut; reframe, never re-edit the master. | ffmpeg / Remotion / HyperFrames (free tier) | Premiere Pro (paid install) |
| 12. QA | Vera's checklist before Vedant sees it (below). | — | — |

## Editor MCPs in the pipeline (skill 60)

- **DaVinci Resolve MCP** (`samuelgursky/davinci-resolve-mcp`, verified): steps 3/10/11 can run inside Resolve — but full scripting needs Resolve Studio (paid). Free edition: in-app bridge on 21.0.x only, treat as limited until measured.
- **Premiere Pro MCP** (`leancoderkavy/premiere-pro-mcp`, verified): 453 tools across timeline, effects, colour, captions, export — but needs a paid Premiere install on the same machine. MCP is free; the editor is not.
- **Blender MCP** (`ahujasid/blender-mcp`, now renamed `mcp-for-blender`, verified): 3D scenes, materials, camera moves — core free; AI 3D/image/video generation is Premium (paid, not used).
- **CapCut MCP** (`bchenner/capcut-mcp`, verified but 2 stars / 2 commits): experimental only — writes CapCut draft files, cannot export; draft format is undocumented and can break.
- **Rule:** MCPs drive software Vedant already has. They do not remove the software's cost. On this VM, none of Premiere/DaVinci/Blender is installed — the code/ffmpeg path (Remotion, HyperFrames, Manim, ffmpeg) is the working path until an editor is installed with Vedant's yes.

## QA checklist (Vera, before Vedant sees a draft)

Superseded by skill 69 (20-point checklist, Vera-owned). This 8-point list stays as the short record only.

1. Hook in first 3 seconds, visual + captioned. 2. One idea lands — can you say it in one sentence? 3. Captions readable on a phone, no text over the face, text starts at y240 or lower. 4. Cuts land on beats/words, no dead air. 5. Voice clear above music/SFX; loudness consistent. 6. No AI-slop tells (default font, purple-cyan gradient, 4-card grid, perfect symmetry). 7. Export spec matches the platform (skill: Export per platform). 8. Music/B-roll licences checked, source links kept. Fix the weakest item first; do not ship a draft that fails 1, 3, or 5.

## VM reality check (8 Dec 2026)

ffmpeg 8.1.2, Python 3.12.3, Node 24.22.1 installed; Whisper, yt-dlp, Blender, Manim, librosa, ImageMagick NOT installed; no NVIDIA GPU; ~782 MB RAM free at check. GPU-heavy tools (ComfyUI, Stable Audio, AudioCraft medium, Real-ESRGAN video, ToonCrafter) are **not runnable on this VM as-is** — they are filed for when a GPU machine is available, not claimed as working here. CPU-safe path: ffmpeg + faster-whisper (tiny/small) + auto-editor + librosa + noisereduce + pyloudnorm + Motion Canvas/GSAP/Manim (CPU) + Remotion/HyperFrames.

## Dry-run — a real 30-sec reel plan, on paper (NOT rendered)

**This is a plan, not a video.** No file was rendered, no tool installed. It proves the pipeline produces a complete, shootable plan from the existing frameworks.

- **Topic (Vedant to define later — placeholder used here):** "What actually happens when a champion leaves a customer" — Departure Protection, one idea.
- **Structure (skill 02 Kallaway):** Hook 0–3s → Lock-in 3–8s → Body 1 (8–16s) → Rehook (16–18s) → Body 2 (18–26s) → Closing + CTA (26–30s).
- **Hook (skill 01 Triple Hook):** Context — talking head, office, "Your best customer just lost their champion." Pull/Mirror — "You know the exact moment — the reply-all that goes quiet." Whiplash — "The deal isn't dead. The map is."
- **Format/Layout (Figma skills 27/28):** Format = Breakdown (effort 6.5); Layout = Split Screen (polish 6) — talking head left, whiteboard map right. Hook (skill 29): Point To Visual + Text Slide In, three channels aligned (spoken "the map is", visual = hand pointing at the stakeholder map, text = "THE MAP IS DEAD" on screen).
- **Script (30 sec, ~75 words, Wren draft — Vedant to rewrite in his voice):**
  - 0–3s (Hook): "Your best customer just lost their champion."
  - 3–8s (Lock-in): "You know the moment. The reply-all goes quiet. Nobody owns the account anymore."
  - 8–16s (Body 1): "Three things break in the first week: the context leaves, the intro paths die, the renewal has no owner."
  - 16–18s (Rehook): "And here's the part nobody tracks —"
  - 18–26s (Body 2): "The leaver joins a new company in 90 days. That's your next champion — if you tracked them."
  - 26–30s (Closing + CTA): "We built the map for that. Comment MAP and I'll send it."
- **Shot list:** 1. Talking head, medium shot, office (0–8s). 2. Split screen — head left, whiteboard stakeholder map right (8–18s). 3. Close-up, map with one node circled in red (18–26s). 4. Talking head, direct to camera (26–30s). Cut every 2–3 seconds; new shot on each beat (skill 43: aim for a new shot every 2–3 seconds).
- **Captions:** word-by-word, burned in, white bold with black outline, bottom third, never over the face; key words ("champion", "map", "90 days") in brand colour.
- **Sound cues:** voice clean (DeepFilterNet denoise → pyloudnorm −14 LUFS); one low music bed under Body 1–2, ducked −12 dB under voice; a single soft "whoosh" on the Rehook (16s); silence for 0.5s before "The deal isn't dead" — silence is the loudest cue.
- **Motion graphics:** stakeholder map drawn in Manim (nodes = people, edges = relationships, one node fades out at 8s); red circle drawn around the leaver node at 18s (Motion Canvas, stagger 2–4 frames, skill 34).
- **Export spec:** 1080×1920, 9:16, 30fps, H.264 + AAC, captions burned in. Thumbnail: 1080×1920 frame at 0–3s with the text "THE MAP IS DEAD".
- **QA (Vera):** hook in 3s ✓ (planned), one idea ✓, captions ✓ (planned), beat-sync ✓ (cuts on words), loudness ✓ (planned), licences ✓ (music bed must be a free-licence track — not yet chosen; do not use an unlicensed track).
- **What this dry-run does NOT prove:** that the tools render this on this VM (they are not installed), that the music bed exists, or that the script works in Vedant's voice. It proves the plan is complete enough to shoot and edit from.

## Checks before using

- Never start step 6 (motion) before step 4 (storyboard) is approved. Animating first and fixing later wastes the most time.
- Never use a paid tier, paid model, or paid editor without Vedant's yes — free-only rule.
- Never reuse another creator's footage, audio, or exact script. The dry-run script above is original, written for this file.
- If a step's tool is GPU-gated and no GPU is available, use the CPU fallback in the table — do not claim the GPU step worked.
