# Reverse-engineering tools — verified catalogue + combined workflow

Class: System skill — the tools that take a video apart before we edit in its style. Every repo here was opened on its github.com page on 9 Dec 2026. Nothing is listed as working unless the page says so.
Source: verification pass 9 Dec 2026 — github.com/topics/reverse-engineer-anything, JuneYaooo/rea-video, kelano86/reverse-video, TheEvanX/video-remake-kit, AndrewPopesku/video-reverse-engineering. Builds on skills 04 (100-reel breakdown), 50 (watch/listen), 51 (saved reels auto), 57 (pipeline step: reverse-engineer before you copy a style).
Owner agents: Vera (Checker — owns reverse-engineering, runs the tools) → Wren (turns the breakdown into a script) → Alex (edits to the template, never to the original's footage).
Date: 9 Dec 2026. Free-only rule stands (8 Dec 2026, Vedant): no paid tiers, paid software, paid courses, or paid API plans. Gemini is NOT used — test with Muse's own model only. Nothing installed here yet; do not install without Vedant's yes.

## The topic page — what it actually is

- **https://github.com/topics/reverse-engineer-anything** — 24 public repos, opened 9 Dec 2026. It is mostly **software** reverse engineering (binaries, APKs, firmware, decompilers, Ghidra/IDA/Hopper bridges, the REA agent-skill family). It is NOT a video topic. For video, a GitHub search for `topic:reverse-engineer-anything video` returns exactly **1 result: TheEvanX/video-remake-kit**. The video tools below were verified individually, not because the topic page lists them.
- Best picks from the topic for **video** work: (1) TheEvanX/video-remake-kit — the only video repo on the topic; (2) JuneYaooo/rea-video — the video counterpart of REA, referenced by video-remake-kit as complementary; (3) the REA family itself (morluto/rea and the awesome-reverse-engineer-anything case list) — useful only as the idea behind the family, not as a video tool. Do not go to this topic looking for more video tools; there are none there as of 9 Dec 2026.

## Verified catalogue — one plain-English line each

### 1. JuneYaooo/rea-video — the breakdown engine (VERIFIED, runs on this VM for breakdowns)

- **What it does + why we use it:** reverse-engineers any video shot by shot — filmed, AI-generated, or coded — and tells you how to remake it, output as a layered VIDEO.md breakdown plus a readable report.
- **Repo:** https://github.com/JuneYaooo/rea-video — 17,210 stars, Apache-2.0, created 29 Oct 2026, 271 commits, not archived. The biggest and most actively maintained tool in this file by a wide margin.
- **What a breakdown covers:** per shot — how it was made (live footage / AI / 3D / code), camera positions and moves, lighting, colour grade; captions and styled text with start/end times (exports SRT/ASS); stickers, emoji, picture-in-picture; cut timing and whether cuts hit the beat; audio — human or AI voice, music BPM, where each SFX lands; and the material you must supply yourself (screen recordings, photos).
- **Needs:** ffmpeg + Python 3.10+. Install as a Claude Code / Codex / Antigravity plugin, or run the CLI. A video-capable model (Gemini or Doubao) is **optional** — it makes the live/AI/3D calls more accurate and adds a reverse-engineered prompt per shot; it works fine without one, and the agent checks uncertain shots visually instead.
- **Free or not:** free and open source (Apache-2.0). The remake plans default to MiniMax H3 specs — that is a **paid video model**, not used under the free-only rule. The breakdown itself costs nothing.
- **Runs on this VM?** YES for breakdowns — ffmpeg 8.1.2 is installed, Python 3.12.3 is installed. The optional vision-model step is not used (no Gemini, no paid key). Do not install the plugin without Vedant's yes.
- **Accuracy (their numbers, from the README eval):** tools-only 98.3% (tuning set) / 99.6% (holdout) on original files; platform-recompressed videos drop to 88.6% tools-only and need a visual check to get back above 99%. Shot boundaries: 95% recall, 94% precision on nine hand-labelled clips. Treat these as their claims, not ours.
- **Limits:** sample videos in the repo are re-compressed, so running them yourself gives different results from the published reports; use original downloads. Remake plans are for AI video generation — we use the breakdown, not the remake, unless Vedant asks for a remake.

### 2. kelano86/reverse-video — the style bible (VERIFIED, free + local, heavy on this VM)

- **What it does + why we use it:** a free Claude Code skill that takes any video apart and writes a style bible — teardown.md (12 sections) + style.json (the same as data, for a template or another agent) + pacing map and one frame per shot — so we can rebuild the *style* with our own footage and words.
- **Repo:** https://github.com/kelano86/reverse-video — 58 stars, MIT, created 9 Nov 2026, 3 commits. Small and very new — treat it as promising, not proven.
- **What it measures:** every cut and its kind (jump cut, punch-in, new shot, transition) via OpenCV frame differences; shot lengths and cuts per minute; camera moves (push-ins, snap zooms, handheld/locked); face size, position, eyeline, time on screen (YuNet face detector); words per minute, pauses, hook words in first 3s, where cuts land against speech (faster-whisper, word timestamps); on-screen text and frame-accurate captions (RapidOCR); palette and grade (k-means in Lab colour); voice loudness, music bed level, tempo, SFX timing (ffmpeg EBU R128, Demucs voice/music split); what each sound is (AST + CLAP); animation easing and duration in frames; title, views, likes, chapters, most-replayed curve (yt-dlp metadata). Give it 3–5 videos from one creator and it separates their **style** (what stays the same) from each video's **content** (what changes).
- **Needs:** Claude Code (or another agent that reads SKILL.md skills and can look at images), git, uv, ffmpeg, node, Python 3.12. About **3 GB of models** downloaded on the first run (faster-whisper medium, RapidOCR, OpenCV/YuNet, AST, CLAP, Demucs, PyTorch CPU). A 2-minute Short takes about 5 minutes on a recent desktop, longer on a laptop, longer still the first time.
- **Free or not:** free — everything runs on your computer, no accounts, no API keys. MIT.
- **Runs on this VM?** UNPROVEN, likely too heavy as-is. The VM has ffmpeg 8.1.2 and Python 3.12.3, and 148 GB of disk free, so the 3 GB of models fit — but only ~782 MB of RAM was free at the last check, and this tool runs PyTorch CPU + Demucs + AST + CLAP + Whisper medium together. Expect it to be slow and at risk of running out of memory on a full teardown. Test on ONE short clip first, one job at a time, and watch memory. If it OOMs, the fallback is rea-video (lighter) plus manual measurement. Do not claim it runs here until that test passes.
- **Limits (from its own README):** dissolves and slow wipes are not detected as cuts; a screen changing page counts as a cut, so cut counts are an upper bound; low-frame-rate footage inside a 60 fps file can hide jump cuts; audio models say what a sound is like, not whether it was added in the edit; very short quiet effects under music can be missed; fonts are matched by eye ("closest free match"), never confirmed. Every claim in its teardown is tagged measured / heard / seen / inferred — trust the first three, treat "inferred" as a hypothesis.
- **Fair use (from its README):** study the style, then make your own — structure, rhythm, layouts and techniques are fair to learn; someone's footage, music, characters, logos and lines are not. The `work/` folder (their video and transcript) stays on your computer.

### 3. TheEvanX/video-remake-kit — the shot list + generation jobs (VERIFIED, breakdown runs on this VM; generation is paid, NOT used)

- **What it does + why we use it:** turns a video link or local file into a shot-by-shot breakdown (shot list, first/last frames, aligned transcript) and then into per-shot AI video generation jobs — with an evidence gate and a zero-cost dry-run before any paid call. We use the **breakdown half**; the generation half is out of scope under the free-only rule.
- **Repo:** https://github.com/TheEvanX/video-remake-kit — 4 stars, MIT, created 11 Nov 2026, 2 commits. Tiny and very new — treat it as an experiment, not a pipeline dependency.
- **What it produces:** an auditable chain — `source.json` → `breakdown.json` → `manifest.json` → `jobs.json` → per-shot MP4 results. Scripts are stdlib-only Python: fetch_source.py, build_breakdown.py, promotion_gate.py, build_recreation_manifest.py, build_recreation_jobs.py, video_api.py, doctor.py. 75 offline tests.
- **Needs:** Python 3.10+, ffmpeg/ffprobe in PATH (required), yt-dlp optional for URL intake. A video API account **only if you actually run `--execute`** (Volcengine Ark / Seedance-style APIs, or any JSON API you describe). API keys are read from the environment or a hidden prompt, never written to disk.
- **Free or not:** the breakdown and dry-run are free (stdlib + ffmpeg, no keys). The generation step is **paid** (Volcengine Ark / Seedance) — NOT used. `--dry-run` makes zero network calls, so no paid job is submitted by accident.
- **Runs on this VM?** YES for the breakdown stage — Python 3.12.3 + ffmpeg 8.1.2 already installed, stdlib only, no models to download, no GPU. This is the lightest tool in this file. The `--execute` stage does NOT run here (paid API, free-only rule blocks it) — use `--dry-run` only.
- **Limits (from its README):** scene detection is coarse — gradient/dissolve transitions need human cut points; non-standard aspect ratios are blocked, not silently cropped; WeChat Channels and login-gated / paid / private content are not fetched; it does NOT assemble the final video (per-shot clips + results.json only); it consumes transcripts (SRT/VTT/JSONL) but never transcribes speech itself; transcript text never enters a "reviewed" prompt — human review is still required; the gate deliberately does NOT decide whether a shot is suitable for AI regeneration (real footage, screen recordings and UI text need a human).

### 4. AndrewPopesku/video-reverse-engineering — the pipeline (VERIFIED to exist, does NOT run on this VM as-is)

- **What it does + why we use it:** a Python pipeline that reverse-engineers any video into structured insights in one call — scene detection, transcription, visual analysis, named entities, topics, embeddings, semantic search — and exports an OTIO/FCP XML timeline. In theory it is the most complete single pipeline here.
- **Repo:** https://github.com/AndrewPopesku/video-reverse-engineering — 5 stars, MIT, created 26 Mar 2026, 3 commits. Tiny and very new — treat it as unproven.
- **What the pipeline does:** download (yt-dlp) → scene detection (PySceneDetect) → keyframe extraction → audio extraction + stem separation (Demucs) → transcription (Whisper) → visual analysis (Gemini) → transcript analysis (Gemini) → audio event classification (Gemini) → timeline export (OTIO → FCP XML). Output: insights.json, subtitles.srt, timeline.xml, keyframes/, audio.wav. Optional embedding search + clustering with Gemini Embedding 2.
- **Needs:** **Python 3.13+ and uv** — the VM has Python 3.12.3, so the stated requirement is NOT met. A **Gemini API key** in `.env` — Gemini is NOT used (Vedant's rule) and paid API plans are out under the free-only rule. Demucs via pip, "may need a working PyTorch/CUDA setup for GPU acceleration" — the VM has no GPU.
- **Free or not:** code is MIT, but the pipeline as written **requires a paid Gemini API key** for its visual, transcript, and audio analysis steps. Not free to run as designed.
- **Runs on this VM?** NO, as-is — three blockers: Python 3.13+ required (VM has 3.12), Gemini API key required (blocked by the no-Gemini + free-only rules), GPU recommended for Demucs (VM has none). The non-Gemini parts (PySceneDetect, Whisper, OTIO export) could in principle run separately, but the pipeline is not built to run without Gemini, and no one has tested that here. **Do not list it as a working step in the engine until someone reworks it to run without Gemini or a GPU machine is available.**
- **What to use instead, today:** rea-video for the breakdown + video-remake-kit for the shot list and frames. Revisit this repo only if the Gemini requirement is removed or a GPU machine appears.

## Combined workflow — the four tools together, in order, for what

Use them in this order on one target video. Each tool's output feeds the next step. Never reuse the target's footage, audio, or exact script — the output is a template, not a copy.

| Order | Tool | Input → Output | What it is for |
|---|---|---|---|
| 1 | **rea-video** | video file/link → VIDEO.md + report.html | The full breakdown: how each shot was made, captions, cuts, sound, grade. The base document everything else hangs off. Runs on this VM. |
| 2 | **video-remake-kit** (breakdown stage only) | same video → breakdown.json (shot list, first/last frames, aligned transcript) | The shot list with first/last frames, machine-readable. The evidence gate checks the breakdown is complete before anything downstream. Runs on this VM. `--dry-run` only — never `--execute`. |
| 3 | **reverse-video** | same video (or 3–5 from one creator) → teardown.md + style.json + pacing map + frames | The style bible: measured numbers (cuts/min, words/min, face position, palette, SFX timing) + style.json for the editor. Separates a creator's style from one video's content. **Test on one short clip first — RAM risk on this VM (see above).** If it fails, skip to step 4 and do the numbers by hand from steps 1–2. |
| 4 | **Manual pass (skills 04 + 64)** | VIDEO.md + breakdown.json + style.json → template | Vera reads the three outputs and writes the reusable template: structure, pacing numbers, caption style, sound pattern, hook formula — with our own footage, words, and audio. Checked against the taste checklist (skill 64). |

**Where video-reverse-engineering fits:** nowhere in the working chain today — it is blocked (Python 3.13+, Gemini key, GPU). If it is ever reworked to run without Gemini, it would slot in at step 1.5 as the scene/OTIO timeline source. Until then, its job is covered by steps 1–2.

**Where the generation half of video-remake-kit fits:** nowhere under the free-only rule. The per-shot generation jobs (`jobs.json`, `--execute`, Volcengine Ark/Seedance) are paid API calls. The dry-run is the end of the line for us — it proves the jobs are well-formed, nothing more.

## Rules for every reverse-engineering job

- **One target video only.** Watch it through once for feeling, then break it down shot by shot (SKILL.md).
- **Measure, do not guess timing.** Extract frames with ffmpeg at cut points and read them. Transcribe with timestamps. Analyse tempo/beats with librosa. Do not guess timing from memory.
- **Template, not copy.** The structure, pacing numbers, caption style, and sound pattern are reusable. The footage, audio, exact script, music, characters, and logos are not. Never re-upload their video.
- **Keep every breakdown in one folder per target video** — shot list, transcript, frames, VIDEO.md, style.json, template — so a style can be reused without re-watching the original.
- **Compare the draft to the target on the same checklist** (skill 64): hook strength, cut pace, caption readability, sound sync, whether the one idea lands. Fix the weakest one first.
- **Do not install anything without Vedant's yes.** rea-video (plugin/CLI), reverse-video (3 GB models), video-remake-kit (clone) all need his go-ahead first, even though they are free.

## Checks before using

- Re-check each repo's README before first install — all four are weeks old and moving fast (rea-video had 271 commits by 9 Dec 2026).
- Star counts are as of 9 Dec 2026: rea-video 17,210; reverse-video 58; video-remake-kit 4; video-reverse-engineering 5. Small repos can disappear or change direction; verify before relying on them.
- If a repo 404s or its README contradicts this file, this file is wrong — update it from the live page.
- The topic page (reverse-engineer-anything) is mostly software REA — do not cite it as a video source list.
