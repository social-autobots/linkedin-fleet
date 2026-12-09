# More repos — verified catalogue (plain-English, one line each)

Class: System skill — the verified repo catalogue for the video pipeline: what each repo does + why we use it. Every repo here was opened on its github.com page on 8 Dec 2026 unless marked search-found only.
Source: research 8 Dec 2026 (video pipeline lane). Repos already in SKILL.md's engine map are NOT repeated here — this file is the new additions only. Full detail (stars, licence, install, limits) lives in skills 58, 59, 60.
Owner agents: Alex (short-form — owns the catalogue) → Vera (Checker — re-verifies a repo before first use).
Date: 8 Dec 2026. Free-only; nothing installed.

## Captions — verified

- `m-bain/whisperX` — fast transcription with accurate word-level timestamps, so captions can highlight word by word — use it for word-by-word captions (BSD-2-Clause; diarization needs a Hugging Face token).
- `SYSTRAN/faster-whisper` — Whisper reimplemented to run up to 4× faster with less memory, on CPU or GPU — use it as the Whisper engine on this VM (no GPU), with small/tiny models (MIT).
- `m1guelpf/auto-subtitle` — one-command CLI that transcribes with Whisper and burns subtitles onto a video with ffmpeg — use it for fast line-level captions (MIT; line-level, not word-by-word).

## Cutting — verified

- `WyattBlue/auto-editor` — auto-cuts silence, motion, and black frames, and exports to Premiere, DaVinci, Final Cut, ShotCut, Kdenlive — use it for the rough cut (The Unlicense; does NOT do beat-synced cutting — librosa still owns beats).

## Clipping — verified

- `zhouxiaoka/autoclip` — open-source OpusClip alternative, local-first, finds best moments, speaker-tracked 9:16 crop, burned captions, covers, titles, post text, plus an MCP server — use it for long-form → shorts (MIT; solo maintainer; desktop builds unsigned; style-cloning feature raises reuse/IP care).

## Upscaling — verified

- `xinntao/Real-ESRGAN` — upscales low-res images and video, including an anime model — use it to rescue low-res footage (BSD-3-Clause; GPU-heavy; do not use face-enhance on anime).

## Sound — verified (detail in skill 58)

- `facebookresearch/audiocraft` — text-to-music and text-to-sound generation — use it for free music/SFX (MIT code, weights CC-BY-NC — non-commercial).
- `Stability-AI/stable-audio-tools` — text-to-audio/music/SFX up to 47s — use it for longer music beds (MIT code; weights gated licence).
- `Rikorose/DeepFilterNet` — real-time speech denoise on CPU — use it first on every voiceover (MIT/Apache-2.0).
- `timsainb/noisereduce` — lightweight denoise with no model download — use it when DeepFilterNet is overkill (MIT).
- `csteinmetz1/pyloudnorm` — loudness meter + normalisation to a LUFS target — use it last so clips match (MIT).
- `Anjok07/ultimatevocalremovergui` — separates vocals from instruments with several engines — use it to isolate vocals or remove music bleed (MIT; GPU recommended).
- `facebookresearch/demucs` — splits songs into drums/bass/vocals/other — use only with care: **upstream archived, not maintained** (MIT).
- `RVC-Project/Retrieval-based-Voice-Conversion-WebUI` — voice conversion from ≤10 min of voice — use only with the speaker's own voice and consent (MIT; voice-cloning risk).

## Art styles + animation — verified (detail in skill 59)

- `TachibanaYoshino/AnimeGANv3` — turns photos/video into anime looks — use it for a stylised anime look (non-commercial only).
- `Doubiiu/ToonCrafter` — animates between two cartoon keyframes — use it for cartoon in-betweening, not as a general filter (Apache-2.0 code; checkpoint CC BY-NC per secondary source; GPU-heavy).
- `Comfy-Org/ComfyUI` — node-graph hub for diffusion models: style transfer, upscaling, interpolation, segmentation — use it as the stylisation hub (GPL-3.0; GPU-heavy; core free offline).
- `motion-canvas/motion-canvas` — programmatic vector animations synced to voiceovers — use it for explainer diagrams, kinetic type, animated charts (MIT; no GPU needed).
- `greensock/GSAP` — JavaScript animation library for CSS/SVG/canvas/motion paths — use it as the motion engine behind Remotion/HTML renders (free including bonus plugins; needs a browser render for video).

## Editor MCPs — verified (detail in skill 60)

- `ahujasid/blender-mcp` (now `mcp-for-blender`) — drives Blender 3D scenes, materials, camera moves from a language model — use it for 3D (GPL-3.0; core free; AI features Premium/paid).
- `samuelgursky/davinci-resolve-mcp` — drives DaVinci Resolve: editing, media pool, render, grading, Fusion, Fairlight — use it if Resolve Studio is available (MIT; full scripting Studio-gated).
- `leancoderkavy/premiere-pro-mcp` — drives Premiere Pro: 453 tools across timeline, effects, colour, captions, export — use it if Premiere is already paid for (MIT; needs a paid Premiere install).
- `bchenner/capcut-mcp` — writes CapCut draft files directly — experimental only, 2 stars / 2 commits (MIT; cannot export itself).

## Search-found only — NOT verified, do not use as confirmed

BeatNet, madmom, Essentia (beat/tempo), stable-ts (Whisper timestamp stabiliser — secondary source says development paused), ffmpeg-gl-transition + gl-transitions (GLSL transitions — heavy setup), clipyyy, oneclip, openshorts.io, ai-clipping-comfyui (paid server-side — flag), Doubiiu/MotionCanvas (different project from motion-canvas), motion-design-skills, Gainmotion, kingjamesch/davinci-resolve-mcp, datacg/davinci-resolve-mcp-plus, compimprove/adobe-premiere-mcp, antipaster/Adobe-Premiere-Pro-MCP, ayushozha/AdobePremiereProMCP, AJSMonty/adobe-mcp, LogicCuteGuy/capcut-mcp, AiPersonacademy/capcut-mcp, JmsLdrn/capcut-mcp, adefossez/demucs (fork, unverified).

## Not checked in this session

Coqui TTS, buzz, Aegisub, jumpcutter, Lottie, Rive, p5.js, theatre.js, EbSynth, video2x, upscayl, OpenColorIO, any standalone ffmpeg MCP, After Effects MCP as a standalone repo.

## Previously known dead — do not use

`heygen-com/hyperframe` (without s) = 404 — use `heygen-com/hyperframes`. `WangWilly/gaze-correction` = 0 stars / empty-looking — do not use.

## Rule for adding to this catalogue

Open the repo page first. Record: exact path, URL, stars, licence, one-line what + why, install requirements, free/paid parts, limits. If the page 404s or cannot be confirmed, it goes in "search-found only" — never in the verified list.

---

## Topic hunt — 9 Dec 2026

New verified finds from GitHub topics (viral-clips, automated-video-editing, video-editor, viral-video, reels-editor, video-automation) + extra topics (short-form-video, auto-caption, video-clipping, opus-clip alternatives, shorts-generator, tiktok-automation, subtitle-generator, beat-sync, face-tracking, auto-zoom, video-transcription, silence-removal). Full hunt, per-topic lists, top 10 and v2 notes live in skill 67. Method note: GitHub topic pages strip repo names in text fetch, so names/stars/licences were recovered via GitHub API search + web search of the github.com pages; two repos hit api.github.com 403s and are filed as search-seen only, not verified. Nothing here was installed.

### Clipping — verified

- `mutonby/openshorts` — AI clip generator: finds moments, face-tracked 9:16 reframe, subtitles, dubbing, MCP server — use it as the reference clipper for Carol (10,333 stars, MIT; API-KEY-REQUIRED: Gemini picks the moments, optional fal.ai/ElevenLabs; Docker self-host, heavy on this VM).
- `Anil-matcha/AI-Youtube-Shorts-Generator` — Opus Clip alternative: LLM-ranked highlights with score + hook + reason, dedupe, auto vertical crop — use it for long-form → shorts (6,748 stars, MIT; API-KEY-REQUIRED: OpenAI/Gemini key for highlight ranking, MuAPI key for API mode; local mode CPU-runs on faster-whisper + OpenCV face-track).
- `harry0703/MoneyPrinterTurbo` — topic in, finished short out: script, stock footage, voiceover, subtitles, music, HD render — use it for B-roll-matched faceless shorts (∼137,900 stars, MIT, GitHub-API check 3 Nov 2026; API-KEY-REQUIRED for the LLM, Edge TTS free).
- `FujiwaraChoki/MoneyPrinterV2` — faceless short-video factory, same family as Turbo — use it only if Turbo doesn't fit (∼32,300 stars, AGPL-3.0, 3 Nov 2026; API-KEY-REQUIRED).
- `RayVentura/ShortGPT` — experimental Shorts/TikTok automation framework: script, voiceover, footage, captions, render — use it for reference only, last push Feb 2025, stale (∼8,100 stars, MIT, 3 Nov 2026; API-KEY-REQUIRED).
- `xniperbuilds/ripclips` — agent-driven yt-dlp + ffmpeg pipeline: transcript → best moments → cut → face-tracked reframe → burned captions, podcast two-speaker rotating crop — use it as Carol's reference design, the only no-key end-to-end clipper found (0 stars, MIT; RUNS HERE; untouched since Jul 2026, unproven — verify output before trusting it).
- `Shaarav4795/ClippedAI` — OpusClip alternative: transcription, clip detection, viral titles — use it only if a Groq key is available (253 stars, NO licence; API-KEY-REQUIRED: Groq).
- `openclaw-easy/ViralMint` — local-first AI video editor: clip long video into captioned shorts, script-to-video, trend scouting, motion graphics, MCP — use it for reference (224 stars, AGPL-3.0; API-KEY-REQUIRED: runs on your own keys).
- `SamurAIGPT/ai-clipping-generator` — production-ready Next.js SaaS starter for AI clipping with Stripe billing — NOT an editing tool, a SaaS boilerplate; do not adopt for the pipeline (134 stars, MIT; PAID-adjacent).
- `Anil-matcha/ai-clipping-comfyui` — ComfyUI nodes for AI clipping: ranked clips, face-tracked crop — PROMOTED from search-found-only: verified 57 stars, MIT, but server-side via muapi.ai pay-per-use (PAID/API-KEY-REQUIRED; ComfyUI GPU-gated anyway).
- `asaadbalum2/ViralShorts-Factory` — autonomous "Would You Rather" Shorts generator, zero-cost stack — faceless lane only (MIT; API-KEY-REQUIRED: Groq/Gemini free-tier keys; stars n/c).
- `felipeinoue0/viral-short-videos-ai` — AI-assisted studio for original 2D/2.5D/3D animated shorts, characters that talk/blink/lip-sync — use it for animated shorts, not for editing real footage (MIT; RUNS HERE via Docker, RAM-tight on this VM; stars n/c).
- `beyondtahir/beyondgtaclips` — turns GTA 6 streams into 9:16 reels — niche, skip (176 stars, Other licence).

### Captions — verified

- `sebetancurch/auto-caption` — free local CapCut-style karaoke captions: faster-whisper word times → animated .ass → ffmpeg burn-in, GUI + CLI, pop/karaoke styles — use it for word-pop captions in v2, the exact thing v1 lacked (16 stars, MIT; RUNS HERE, CPU-safe, small.en model).
- `muneebkhan08/Capite` — self-hosted caption studio: 27 viral caption styles (Hormozi, MrBeast, Submagic…), word-level transcript editor, re-render without re-transcribing — use it for the caption style library in v2 (23 stars, MIT; RUNS HERE backend-only — Flask + faster-whisper + ffmpeg; full Next.js + Docker stack heavy on this VM).
- `tainguyen07/whisper-subtitle` — subtitle generator on faster-whisper + Silero VAD: word timestamps, SRT/VTT/ASS export, CLI + web UI — use it for tighter word times in step 2 (MIT; RUNS HERE; stars n/c; README clone URL says `tainguyen/whisper-subtitle` — owner mismatch, use the `tainguyen07` path).
- `Bansheetroyield/ai-subtitle-generator` — offline subtitle generator: Whisper ASR + diarisation, SRT/VTT/ASS, no cloud — Windows .exe only, NOT RUNNABLE HERE as a binary (MIT; stars n/c).

### Talking-head / agent editors — verified (skill files + tools)

- `Viprasol-Tech/claude-video-editing-skills` — 95 Claude Code skills: auto cuts, captions (Hindi/Devanagari too), motion graphics, scene sequences, colour, sound mix, QC — use it as a pattern library, especially scene-per-phrase sequences (52 stars, MIT; RUNS HERE as skill files, laptop CPU, no GPU).

### Desktop / browser editors — verified, manual use only (not pipeline tools)

- `OpenCut-app/OpenCut` — browser CapCut alternative: timeline, text, effects, no watermark — use it when Vedant hand-finishes a cut (∼97–100k stars, MIT, listicles Nov/Dec 2026; MANUAL-USE ONLY).
- `mifi/lossless-cut` — lossless trim/split/merge with no re-encoding, seconds not minutes — use it to prep raw footage fast (∼45.6–46.8k stars, GPL-2.0; MANUAL-USE ONLY).
- `mltframework/shotcut` — cross-platform NLE on the MLT framework — manual fallback editor (∼15.6–15.9k stars, GPL-3.0; MANUAL-USE ONLY).
- `KDE/kdenlive` — full multi-track NLE, proxy editing, motion tracking — manual fallback editor (∼6k stars, GPL-3.0; MANUAL-USE ONLY).
- `OpenShot/openshot-qt` — beginner-friendly cross-platform NLE — manual fallback editor (∼6.7–6.9k stars, GPL-3.0; MANUAL-USE ONLY).
- `olive-editor/olive` — NLE with node-based compositor — alpha, last update Dec 2024, stale, watch only (9.1k stars, GPL-3.0; MANUAL-USE ONLY).
- `NatronGitHub/Natron` — node-based compositing for VFX/keying/rotoscoping — use it for VFX reference, not editing (5.6k stars, GPL-2.0; MANUAL-USE ONLY).
- `Augani/openreel-video` — web/desktop/mobile video editor — manual fallback (6.7k stars, MIT; MANUAL-USE ONLY).
- `mifi/editly` — declarative command-line video editing + API ("slick, declarative CLI video editing") — use it for scripted simple edits from code (owner confirmed via allreposhere kit; stars/licence n/c; RUNS HERE, Node — verify before first use).

### Publishing — verified, legit route only

- `davidmosiah/tiktok-agent-publisher` — TikTok posting via TikTok's official Content Posting API, dry-run safe, MCP + CLI — the only legit auto-publish route found; use it only with Vedant's yes per post (MIT; API-KEY-REQUIRED: TikTok OAuth creds; stars n/c).

### Do NOT use — verified and flagged

- `masterFuf/taktik-bot` — Instagram/TikTok automation on real Android devices: likes, follows, DMs, scraping — DO NOT USE (engagement automation + scraping = red line; GPL-3.0).
- `makiisthenes/TiktokAutoUploader` — TikTok upload CLI via TikTok's unofficial web endpoint with saved login cookies — DO NOT USE for auto-posting (ToS risk; stars/licence n/c).
- `capcut-pro-lebelin` / `capcut-pro-banorin` (reels-editor topic) — look like cracked-CapCut clones — DO NOT USE.
- `tiktok-creator-scraper` (reels-editor topic) — TikTok scraping — DO NOT USE.

### Corrections to the existing catalogue

- `Anil-matcha/ai-clipping-comfyui`: promoted from "search-found only" to verified (57 stars, MIT) — still flagged paid server-side (muapi.ai pay-per-use).
- Ghost Editor: skill 57 lists it as a "paid alternative (Mac-only)" — wrong. `kurbaitaev/ghost-editor` is free/open-source, 19 styles, talking-head → reel — but Mac Apple-silicon-gated and needs a paid Claude Code plan. Correct the label when skill 57 is next edited. (Search-seen only: page open blocked, stars/licence n/c.)

## Search-seen only — 9 Dec 2026, NOT verified, do not use as confirmed

Page opens for these hit api.github.com 403s on 9 Dec 2026, so stars/licences could not be confirmed firsthand. Existence + description come from search crawls of their github.com pages. Re-verify by opening the repo page before first use.

- `MakeMyClip/editor` — local no-key AI video editor (MIT per snippet): silence + repeated-take removal, transcript editing with local whisper.cpp, captions, punch-ins, FCP/DaVinci/Premiere export, CLI + MCP + browser timeline — strongest talking-head candidate after auto-caption; re-verify first.
- `aegeavaz/trailvideocut` — beat-synced auto-cutter: librosa beats/downbeats/structure, clip scoring by optical flow/colour, ffmpeg render, CLI + GUI, on PyPI — strongest beat-sync candidate for step 9; re-verify first.
- `hector-ai-91/video-podcast-clipper` — podcast → vertical clips (MIT per snippet): MediaPipe face-tracked crop, 8-dimension moment scoring, animated captions, zero API costs, faster-whisper + mediapipe + opencv — re-verify first.
- `aminedrif/ai-shorts-generator` — Whisper + LLM virality scoring + OpenCV face framing + karaoke subtitles, 9:16/1:1, smart_crop/speaker_pan/split_screen — re-verify first.
- `skullmanhell1/Clipping-Tool` — v0.12.4 clipper: LLM moments with virality score, face-tracked reframe, CPU-only speaker diarisation + multi-speaker reframe, captions + effects (zoom, hook title, progress bar, auto-emoji), auto-publish — re-verify first.
- `NiL4gh/clip-factory-public` — 3-pass LLM highlight extraction, YuNet face-tracked, captioned, ffmpeg render, Windows EXE + FastAPI/Next.js studio — needs LLM keys; re-verify first.
- `social-media-skills/video-editing-skill` — agent skill (MIT per README): cut silences/ums/retakes, punch-ins, clean audio to −14 LUFS, SRT + chapters, local faster-whisper or Groq/OpenAI key — re-verify first.
- `6missedcalls/video-editing-skill` — pure Bash + ffmpeg + Whisper: trim, jump cut, caption (Hormozi/standard/minimal), overlay, speed — re-verify first.
- `OpenOrbitLabs/Vedit` — smart cuts (dead air, fillers, bad takes), jump-cut masking punch-ins, captions, face-aware reframe, Ken Burns, speed ramps, multi-format export — re-verify first; README clone URL says `onetwothird/vedit` — owner mismatch, resolve before use.
- `artemisln/edit-reel` — Claude skills (MIT per listing): talking head → finished 9:16 reel, karaoke subtitles any language, silence/retake cuts, zooms, SFX, image overlays — re-verify first.
- `nicolapocock/claude-reel-editor` — reel editor driven by a brand file (colours, fonts, caption style, sounds, CTA), HyperFrames render, ElevenLabs Scribe optional — re-verify first.
- `kurbaitaev/ghost-editor` — 19 styles, talking-head → reel, Mac Apple silicon (Windows port untested since v0.3.0), needs Claude Code paid plan — re-verify first.
- `yubraaj11/ffmpeg-mcp` — ffmpeg MCP server: captions, beat-sync montages, punch-in zooms, speed ramps, colour, ducked music, one-call reel production — re-verify first.
- `w8explorer/kdenlive-ai-video-toolkit` — smart jump-cut + silence removal (speeds silence 4×), AI redaction, transcription, Kdenlive/ffmpeg — re-verify first.
- `ronaldtsecf/reel-auto-cut` — Cantonese-only talking-head auto-editor, punch-ins, Mac best-tested — low value (language-locked); re-verify first.
- `carlosmassaa/AI-Multimedia-Automation-Toolkit` — Whisper + Gemini + Piper TTS + CLIP/FAISS footage retrieval, kinetic subtitles, GPU encoders with CPU fallback — re-verify first.
- `tehendri/ai-video-captions` — 6 caption styles (Hormozi, MrBeast…), faster-whisper, Docker, Next.js + Flask — re-verify first; clone URL says `nicolaigaina/ai-video-captions` — owner mismatch, resolve before use.

## Topic-page leads — owner path NOT recovered, do not guess, do not use until found + verified

Seen as descriptions on the viral-video / reels-editor / video-automation topic pages (which strip repo names in text fetch). Listed so the next hunt can resolve them; none of these is verified.

- `viral-video-remake-skill` — remake skill: break a working short into hook/beats/CTA, rebuild around your own subject — directly relevant to the reverse-engineering lane.
- `riffsheet` — video breakdown for coding agents: shot-by-shot analysis on your own machine, cut/caption/loudness/word times measured — directly relevant to the reverse-engineering lane.
- `viral-video-cloner` — "recreate viral videos with your AI agent, keep the moves/camera/cuts" — IP care: template, never copy footage/audio/script.
- n8n workflow (owner unknown) — Whisper + Gemini + ffmpeg + yt-dlp → vertical clips with a browser editor for human review.
- `VerticalX` — open-source 16:9 → 9:16 reframing engine for TikTok/Reels/Shorts.
- `segue` — free open-source AI editor for talk clips: auto subtitles, auto-zoom, branding; keynotes/webinars/interviews → LinkedIn/Reels/TikTok/Shorts, runs locally.
- `video-effect-reel` — Claude Code plugin + toolkit: 123 video-editing effect recipes, ffmpeg recipes, MIT.
- Hop Studio 56 video effects — talking-head clip in, `/effects orbit`, face tracking, behind-your-head layers.
- Local Russian AI clipper (owner unknown) — whisper.cpp transcription, emotion-based moment search, face tracking, auto-crop, highlighted subtitles, fully self-hosted.
- `CaptionPro` — AI auto-caption generator for Shorts/Reels, dynamic text animations.
- `Clips Kitty` / `clips-studio` — free open-source AI clipper, local Opus Clip alternative: Ollama + Whisper local, no fees; or OpenRouter at ∼$0.11 per 2-hour VOD; auto-posts 24/7 (auto-posting needs Vedant's yes per post).
- `Orkas-VideoStudio` — AI video editor for coding agents: footage edit, motion graphics, narration, captions, checked MP4 render.
- `kinocut` — guardrailed video-editing MCP server: ffmpeg, HyperFrames, repurposing tools, Python client + CLI, local, free.
- `shorts-kit` — narrated vertical shorts with a coding agent + Remotion: 9+ agent skills, 20+ story flows, fact ledger, CC0 SFX.
- 74 animated HTML explainer boards (owner unknown) — charts/diagrams/Venn/timeline/heatmap synced to voice with Whisper, Chrome + ffmpeg export.
- Topic → finished Short (owner unknown) — script, free/CC0 images, voice-over, subtitles, thumbnail, runs locally, no key needed, MIT.
- `cutcli` cookbook — CapCut/Jianying draft CLI: editable video drafts from code/Claude/Cursor/MCP.
- CapCut/Jianying automation toolkit (owner unknown) — open-source CapCut draft-file automation.
- `Concat` / `WolfCut` — both listed at 25.3k stars in different listicles (AGPL-3.0 vs MPL-2.0), owner paths not confirmed — same star count suggests one repo double-listed or a data error; DO NOT adopt until resolved.
- `FableCut` (844 stars, MIT), `tscaps` (146 stars, AGPL-3.0) — browser editors, owner paths not confirmed.
