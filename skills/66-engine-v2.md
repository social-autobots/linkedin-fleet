# Engine v2 — the rebuilt pipeline (reverse-engineer first, edit with graphics/motion/sound, QA on taste)

Class: System skill — the rebuilt editing pipeline, replacing the v1 pipeline (skill 57) that produced plain clips. V1 cut and captioned; v2 reverse-engineers a working style first, scripts to it, edits with graphics/motion/sound, and fails drafts on taste before Vedant sees them.
Source: rebuild pass 9 Dec 2026 — skills 01, 02, 08, 26–32, 36, 46, 57, 58, 59, 64 (taste), 65 (reverse-engineering tools). Nothing here was installed or rendered; the pipeline is a plan the edit rebuild is judged against.
Owner agents: Alex (short-form — owns the pipeline) → Bella (long-form) → Carol (clipping) → Vera (Checker — QA gate, skill 69). Wren writes the script before any edit step starts.
Date: 9 Dec 2026. Free-only rule stands (8 Dec 2026, Vedant): no paid tiers, paid software, paid courses, or paid API plans. Gemini is NOT used — test with Muse's own model only.

## What changed from v1 (skill 57)

| v1 (skill 57) | v2 (this file) |
|---|---|
| Transcript first, then rough cut | **Reverse-engineer first** — a working style is broken down (skill 65) before a single cut is made |
| Cuts + captions = the edit | **Graphics + motion + sound are the edit** — cuts and captions are the floor, not the ceiling |
| QA was a short checklist at the end | **QA is the taste checklist (skill 64)** — pass/fail, and a draft that fails hook, grounding, "not a plain clip", or Effort Map does not ship |
| No taste bar | **Taste bar defined (skill 64)** — subject grounding, caption craft, motion, sound, colour, title cards, lower thirds, pattern interrupts every 3–5s |
| Tools picked per step, no style source | **Every edit starts from a style.json + VIDEO.md + shot list** — the style is measured, not guessed |

## The pipeline — 6 stages

### Stage 0 — Reverse-engineer (NEW, before anything else)

Pick ONE target video that already works in the style we want. Run the combined workflow from skill 65, in order:

1. **rea-video** → VIDEO.md + report.html — the full breakdown (how each shot was made, captions, cuts, sound, grade). Runs on this VM.
2. **video-remake-kit, breakdown stage only** → breakdown.json — shot list, first/last frames, aligned transcript. Runs on this VM. `--dry-run` only; never `--execute` (paid API, blocked).
3. **reverse-video** → teardown.md + style.json + pacing map — the measured style bible. **Test on one short clip first — RAM risk on this VM (~782 MB free, ~3 GB models).** If it fails, do the numbers by hand from steps 1–2.
4. **Vera writes the template** — structure, pacing numbers, caption style, sound pattern, hook formula — from the three outputs, in our own words, for our own footage. Filed in one folder per target video (shot list, transcript, frames, VIDEO.md, style.json, template).

**video-reverse-engineering does NOT run in this stage** — it needs Python 3.13+ (VM has 3.12), a Gemini API key (blocked: no Gemini, free-only), and a GPU for Demucs. Its job is covered by steps 1–2 above. Revisit only if it is reworked to run without Gemini.

### Stage 1 — Script (Wren)

- **Structure:** Kallaway (skill 08, supersedes 02) — Hook → Lock-in Zone → Body 1 → Rehook 1 → Body 2 → Rehook 2 → optional Body 3 → CTA as a value ramp. Ideal 45–90 seconds.
- **Hook:** Triple Hook (skill 01: Context → Pull/Mirror → Whiplash) in the first 3 seconds, three channels aligned (skill 29 + skill 09 Triple Hook Method: text/visual/spoken say the same thing; Sound Off Test on every video).
- **Editor pass:** Hook Retain Reward (skill 36) — prompts 2 (hook) → 3 (middle) → 4 (ending) → 5 (too boring), or prompt 1 (rebuild) if the script is too far gone. Style file with the three best posts pasted in full.
- **Formula line:** Topic + Format + Layout written on one line (skill 26), scored on the Effort Map (crowded/open, effort 1–10). No line, no video.
- **Novelty check:** Illusion of Novelty (skill 03) — new reveal, contrast, clock, bullseye proof with a checkable source — and the FBD filter (skill 09): First, Better, or Different, named in one line.

### Stage 2 — Rough cut (Alex)

- Ingest: copy raw to `~/workspace/`, never edit the original. Check duration, resolution, audio (ffprobe).
- Transcript: word-level timestamps — faster-whisper (CPU, tiny/small) or whisperX (skill 61).
- Cut false starts, pauses, dead air, repeated takes, on word timings — auto-editor (silence/motion cut) + ffmpeg; rough-cut skill only after a small test (skill 57).
- **Re-time captions at every cut.** A caption must never span a cut it does not belong to (v1 failure).

### Stage 3 — Edit with graphics, motion, and sound (Alex) — the stage v1 skipped

- **Storyboard first:** motion graphics planned as reviewable static frames; Vedant accepts/revises/rejects each frame before animating (skill 57 step 4).
- **Title card + lower third + takeaway card + CTA (skill 69 checks 3, 4, 19):** title card in the first 3 seconds (same promise as the spoken hook); lower third on first introduction (skill 64 §8). Text starts at y240 or lower on 1080×1920; graphics above the head, never over it. **Takeaway card is mandatory, not optional:** one final card, one sentence, the whole idea in the viewer's words. **CTA is mandatory:** one clear next step, on screen and spoken, matching the topic. A one-word comment gate counts only if the thing traded for it already exists. A draft with no takeaway card or no CTA fails skill 69 checks 4 and 19 and does not ship.
- **Graphics where they explain:** Manim for exact diagrams, Motion Canvas for vector/kinetic type, GSAP via Remotion/HTML for motion paths, pixelfx for punchy transitions (skill 59). One graphic per point, on screen at the moment it is said.
- **Motion:** pattern interrupt every 3–5 seconds (new shot, punch-in, graphic, B-roll, text pop); zoom punch on key lines, whip pan (max one per video unless the format is built on it), speed ramp on the beat; motion principles (skill 34) on every animation — stagger 2–4 frames, overshoot, arc, exits ~40% faster, hold still to read. One effect per moment, from the 40 in skill 47. **Measure the gaps:** list every interrupt timestamp, compute the gaps, longest gap must be 5 seconds or less (skill 69 check 8). A rule stated without the measurement does not enforce itself; v2 failed check 8 with a 13.6s gap while following this stage.
- **Source sharpness and background (skill 69 checks 6, 7):** source footage must be at least 1080 wide, or the layout must be designed so softness never shows (proof visual carries the frame, face is not the whole picture). A 480p source upscaled to 1080 and shown full screen is a fail. **Never use a blurred copy of the same frame as background filler.** If the source does not fill 9:16, re-frame with a designed layout or pick a source that fills the frame.
- **B-roll:** cover cuts where the picture adds meaning; free stock with licence check + source link per clip (skill 57 step 5).
- **Art style as a step, not the whole video (skill 59):** one style per video; if the style hides the idea, cut the style. CPU-safe on this VM: Motion Canvas, GSAP, Manim, pixelfx, ffmpeg filters, AnimeGANv3 tiny ONNX. GPU-gated (ComfyUI, ToonCrafter, Real-ESRGAN video) is filed, not used here.
- **Sound (skill 58, in order):** denoise first (noisereduce on this VM) → separate only if needed → generate music/SFX only where needed (AudioCraft/Stable Audio are GPU-heavy and CC-BY-NC — flag; prefer free-licence tracks) → mix with voice clear above music, music ducked −12 dB → normalise last (pyloudnorm, −14 LUFS). One whoosh per rehook at most; 0.5s silence before a key line.
- **Beat-sync:** librosa tempo/onsets first, cuts on the beat and on word boundaries, watch once through (skill 57 step 9).

### Stage 4 — QA against the taste checklist (Vera, skill 64)

- Run the full 20-point pass/fail checklist in skill 69. **Fail = fix before showing. A draft that fails any NO-SHIP check (1, 2, 5, 8, 17) does not ship, no exceptions.**
- Fix the weakest item first. Watch the draft once through on a phone-sized preview; check the head (first frame = hook frame, no black frames) and the tail (last 2 seconds frame by frame — the render must end after the audio ends; v1 lost the last ~0.17s).
- Compare the draft to the target video from Stage 0 on the same checklist: hook strength, cut pace, caption readability, sound sync, whether the one idea lands.

### Stage 5 — Export + approval (Alex → Vedant)

- One file per platform from the same master cut; reframe, never re-edit the master. 1080×1920, 9:16, 30fps, H.264 + AAC, captions burned in (Reels/TikTok/Shorts).
- Show Vedant the draft video, the caption, the thumbnail, and the platform — and wait for a clear yes. Never publish, post, schedule, or send without him approving the exact file, caption, and platform first.
- Keep the finished export + transcript + caption + thumbnail + style.json + template together in one folder per video, so a later re-export never needs a rebuild.

## Per-step tool table

| Step | Repo / tool | What it does (one line) | Free? | Runs on this VM? |
|---|---|---|---|---|
| 0.1 Breakdown | `JuneYaooo/rea-video` | Breaks a video down shot by shot into a VIDEO.md + report — how each shot was made, captions, cuts, sound, grade. | Free (Apache-2.0); remake plans default to paid MiniMax H3 — not used | **Yes** — ffmpeg + Python 3.10+ already here; vision model optional, not used |
| 0.2 Shot list | `TheEvanX/video-remake-kit` (breakdown stage) | Turns a video into a shot list with first/last frames + aligned transcript, with an evidence gate. | Free (MIT); generation stage is paid API — not used | **Yes** — stdlib-only Python + ffmpeg; `--dry-run` only |
| 0.3 Style bible | `kelano86/reverse-video` | Measures a video (cuts, face, captions, palette, SFX) and writes a style bible — teardown.md + style.json + pacing map. | Free (MIT); local, no API keys | **Unproven — test first** — needs ~3 GB models + PyTorch CPU; ~782 MB RAM free is the risk |
| 0.4 Template | Manual (skills 04 + 64) | Vera turns the three outputs into a reusable template with our own footage/words/audio. | Free | Yes |
| 1. Script | Skills 01 / 02 / 08 / 36 | Triple Hook + Kallaway structure + Hook Retain Reward editor pass. | Free | Yes |
| 1. Formula | Skills 26–32 (Figma Lego Bricks) | Topic + Format + Layout, scored on the 420-cell Effort Map. | Free | Yes |
| 2. Transcript | `SYSTRAN/faster-whisper` / `m-bain/whisperX` | Word-level transcript with timestamps for captions and cuts. | Free (MIT / BSD-2-Clause) | Yes — CPU, tiny/small models |
| 2. Rough cut | `WyattBlue/auto-editor` + ffmpeg | Auto-cuts silence/motion/black frames; ffmpeg does the rest. | Free (Unlicense) | Yes |
| 3. Graphics | Manim / Motion Canvas / GSAP / pixelfx | Diagrams, kinetic type, motion paths, punchy transitions. | Free | Yes — CPU |
| 3. Motion | Remotion / HyperFrames (free tier) | Code-built video: titles, cards, effects, rendered to MP4. | Free tier; HyperFrames Pro ($25/mo) NOT used | Yes — Node + ffmpeg (install needs Vedant's yes) |
| 3. Sound | noisereduce → pyloudnorm (+ librosa for beats) | Denoise, loudness to −14 LUFS, tempo/onsets for beat-synced cuts. | Free (MIT) | Yes — CPU |
| 3. Sound (filed, not on VM) | DeepFilterNet / MMAudio / AudioCraft / Stable Audio | Better denoise, SFX/music generation. | Free code; MMAudio + AudioCraft weights CC-BY-NC (non-commercial) | **No — GPU-heavy**; filed for a GPU machine |
| 3. Style (filed, not on VM) | ComfyUI / ToonCrafter / Real-ESRGAN video | Style transfer, cartoon in-betweening, upscaling. | Free code; some weights non-commercial | **No — GPU-heavy**; filed for a GPU machine |
| 3. Clipping | `zhouxiaoka/autoclip` | Long-form → shorts: best moments, speaker-tracked 9:16 crop, burned captions. | Free (MIT) | Not yet tested on this VM — test one clip first |
| 4. QA | Skill 69 checklist (Vera owns it) | 20-point pass/fail: hook, reframe, takeaway card, grounding, sharpness, no-blur background, interrupt cadence, captions, motion, sound, beats, Effort Map, no AI-slop, CTA, reward. | Free | Yes |
| 5. Export | ffmpeg | One file per platform from the master cut. | Free | Yes — ffmpeg 8.1.2 installed |
| NOT in the engine | `AndrewPopesku/video-reverse-engineering` | Full pipeline (scenes, Whisper, Gemini analysis, OTIO/FCP XML export). | Code MIT, but **requires a paid Gemini API key** | **No** — needs Python 3.13+ (VM has 3.12), Gemini key (blocked), GPU for Demucs. Revisit only if reworked without Gemini. |
| NOT in the engine | `TheEvanX/video-remake-kit --execute` | Per-shot AI video generation via Volcengine Ark / Seedance. | **Paid API** | No — blocked by the free-only rule. `--dry-run` only. |

## VM reality check (9 Dec 2026)

ffmpeg 8.1.2, Python 3.12.3, Node 24.22.1 installed; Whisper, yt-dlp, Blender, Manim, librosa, ImageMagick NOT installed; no NVIDIA GPU; ~782 MB RAM free at last check. CPU-safe path: ffmpeg + faster-whisper (tiny/small) + auto-editor + librosa + noisereduce + pyloudnorm + Motion Canvas/GSAP/Manim + Remotion/HyperFrames + rea-video + video-remake-kit (breakdown). GPU-heavy tools (ComfyUI, Stable Audio, AudioCraft medium, Real-ESRGAN video, ToonCrafter, UVR GPU mode, Demucs GPU mode) are **not runnable on this VM as-is** — filed for a GPU machine, not claimed as working here. reverse-video is the one open question: test on one short clip first, one job at a time, watch memory. Run one heavy job at a time and check memory before any model download.

## Rules that do not change

- Never start motion (Stage 3) before the storyboard is approved. Animating first and fixing later wastes the most time.
- Never use a paid tier, paid model, paid API key, or paid editor without Vedant's yes — free-only rule.
- Never reuse another creator's footage, audio, or exact script. The template is the structure and the numbers, not their material.
- Never install Whisper, yt-dlp, Blender, Manim, librosa, PyTorch, or any package without Vedant's yes.
- Never publish, post, schedule, or send without Vedant approving the exact file, caption, and platform first.
- Skill 57 stays as the v1 pipeline record — this file supersedes it as the working pipeline. Skill 57's QA checklist is replaced by skill 64's (longer, pass/fail, Vera-owned).

## Checks before using

- Re-check each repo's README before first install — rea-video, reverse-video, video-remake-kit, and video-reverse-engineering are all weeks old and moving fast.
- If reverse-video fails the one-clip RAM test, the engine still works: rea-video + video-remake-kit + manual measurement cover Stage 0. Note the failure in the file and move on.
- If a step's tool is GPU-gated and no GPU is available, use the CPU fallback in the table — do not claim the GPU step worked.
