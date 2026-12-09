# Topic hunt — GitHub video-editing repos, 9 Dec 2026

Class: System skill — the full record of the 9 Dec 2026 GitHub topic hunt for the video-editing rebuild (v1 edits were plain clips with no graphics/taste; v2 needs motion, captions with style, and clip intelligence). Research only; nothing installed, nothing rendered, free only.
Source: GitHub topic pages + GitHub API search + web search of github.com pages, 9 Dec 2026. Verified repos also appended to skill 61. SKILL.md NOT edited — engine-map proposals are at the end of this file for the parent to merge.
Owner agents: Alex (short-form — owns the catalogue) → Vera (Checker — re-verifies a repo before first use).

## Method — read this before trusting a number

- **Topic pages strip repo names in text fetch.** Opening `github.com/topics/<name>` returns descriptions but (mostly) no `owner/repo` paths. Workaround used throughout: GitHub API search (`api.github.com/search/repositories?q=topic:<name>`) + web search of the github.com pages, which returns the crawled page text with stars/licence. Where a number comes from a secondary listicle, the date is stated — never presented as today's live count.
- **Two repos hit api.github.com 403s** (`MakeMyClip/editor`, `aegeavaz/trailvideocut`) and were NOT re-fetched through any other route. They are filed as search-seen only, not verified.
- **One API cache was stale:** `mutonby/openshorts` via api.github.com showed a March 2026 snapshot (155 stars, a fork). The fresh search crawl of the github.com page (Dec 2026) shows 10,333 stars — the fresh crawl wins, and the staleness is noted on the entry.
- **VM verdicts** assume our machine: no GPU, ~782 MB RAM free, ffmpeg 8.1.2, Python 3.12, CPU only. RUNS HERE = CPU-runnable as-is (small models, ffmpeg, Python/Node). API-KEY-REQUIRED = free code, but a core step needs a paid/free-tier LLM or service key — do not adopt as "working" until the key exists. MANUAL-USE ONLY = desktop/browser editor, not a pipeline tool. DO NOT USE = ToS/red-line or cracked-clone risk.
- **Never guess a path.** Anything whose `owner/repo` could not be recovered is in "Topic-page leads" with no path invented.

## Topics searched

Assigned (all six covered): viral-clips, automated-video-editing, video-editor, viral-video, reels-editor, video-automation.
Extra (all covered): short-form-video, auto-caption, video-clipping, opus-clip alternatives, shorts-generator, tiktok-automation, subtitle-generator, beat-sync, face-tracking, auto-zoom, video-transcription (via the subtitle-generator search, not a separate topic pull), silence-removal.

## Repos found per topic

### viral-clips (20 repos on the topic page)

- `Anil-matcha/AI-Youtube-Shorts-Generator` — 6,748★ MIT — VERIFIED (page opened). Opus Clip alternative, local mode CPU-runs except the highlight LLM.
- `beyondtahir/beyondgtaclips` — 176★ Other — VERIFIED (API). GTA 6 streams only — skip.
- `SamurAIGPT/ai-clipping-generator` — 134★ MIT — VERIFIED (API). Next.js SaaS starter, not a tool.
- `Anil-matcha/ai-clipping-comfyui` — 57★ MIT — VERIFIED (API). ComfyUI nodes, muapi.ai pay-per-use server-side.
- `samolubukun/NovaClip` — Rust AI video suite — seen on topic page, stars/licence n/c, not pursued (suite, not a focused tool).
- `mutonby/openshorts` — 10,333★ MIT — VERIFIED (fresh page crawl). Also surfaced here via search.
- `openclaw-easy/ViralMint` — 224★ AGPL-3.0 — VERIFIED (page crawl). Local-first editor + MCP, own keys.
- `NiL4gh/clip-factory-public` — 3-pass LLM, YuNet face-track — SEARCH-SEEN ONLY.
- `Shaarav4795/ClippedAI` — 253★ NO licence — VERIFIED (page crawl). Groq key required.
- `xniperbuilds/ripclips` — 0★ MIT — VERIFIED (API). No-key pipeline, 0 stars, untouched since Jul 2026.
- Rest of the 20: LeMontage-style YAML pipeline (name not recovered), Klap deployment-pipeline repo (not a tool), Clip Finder CLI (name not recovered), Turkish stream-clipper (name not recovered), Whop/Vyro clipping agent (name not recovered) — all filed as unrecovered leads, none adopted.

### automated-video-editing (12 repos on the topic page)

- Page text gave descriptions only; no owner paths recoverable. Notable descriptions: local AI editor with Ollama/Qwen/Whisper/ffmpeg (faceless-video production); FastAPI + ffmpeg + faster-whisper auto-render pipeline (transcribe → silence/filler detect → tightened cut); educational-video auto-editor with cuts/zooms/captions/SFX/music; long-talk → Reels pipeline (AssemblyAI + GPT-5 + Remotion); Cineloop-resp clipping pipeline; Zvid bulk-render example. **Yield: nothing adoptable** — no verifiable repo came out of this topic; the patterns duplicate tools already catalogued (auto-editor, faster-whisper, autoclip).

### video-editor (2,428 repos on the topic page)

- `heygen-com/hyperframes` — already catalogued (skill 60).
- `mifi/lossless-cut` — ∼46k★ GPL-2.0 — VERIFIED (listicles). Lossless trim GUI.
- `OpenCut-app/OpenCut` — ∼97–100k★ MIT — VERIFIED (listicles). Browser CapCut alternative.
- `mifi/editly` — declarative CLI video editing + API — VERIFIED owner (listicle), stars/licence n/c.
- `olive-editor/olive` — 9.1k★ GPL-3.0 — VERIFIED (listicle). Alpha, last update Dec 2024.
- `mltframework/shotcut` — ∼15.6–15.9k★ GPL-3.0 — VERIFIED (listicle).
- `KDE/kdenlive` — ∼6k★ GPL-3.0 — VERIFIED (listicle).
- `OpenShot/openshot-qt` — ∼6.7–6.9k★ GPL-3.0 — VERIFIED (listicle).
- `NatronGitHub/Natron` — 5.6k★ GPL-2.0 — VERIFIED (listicle). Compositing.
- `Augani/openreel-video` — 6.7k★ MIT — VERIFIED (listicle).
- `Concat` / `WolfCut` — both 25.3k★ in different listicles, owners NOT recovered — unresolved, do not adopt.
- `FableCut` (844★ MIT), `tscaps` (146★ AGPL-3.0) — owners NOT recovered.
- Rest: FilmCraft (Rust NLE), macOS AI editor (Swift), CapCut-style web editors, screen recorders — descriptions only, no paths recovered, none adopted.

### viral-video (33 repos on the topic page)

- `openclaw-easy/ViralMint` — 224★ AGPL-3.0 — VERIFIED (see viral-clips).
- `harry0703/MoneyPrinterTurbo` — ∼137,900★ MIT — VERIFIED (dev.to GitHub-API check 3 Nov 2026).
- Leads with owners NOT recovered: `viral-video-remake-skill` (remake skill — reverse-engineering relevant), `riffsheet` (shot-by-shot breakdown for coding agents — reverse-engineering relevant), `viral-video-cloner` (IP care), n8n Whisper+Gemini+ffmpeg+yt-dlp clip workflow, autonomous AI-influencer pipeline (skip), VEO3 tools (skip — paid generation).
- **Yield: mostly faceless/VEO3/AI-generation, not editing tools.** The two reverse-engineering leads (remake-skill, riffsheet) are the real finds here — resolve their owners next hunt.

### reels-editor (23 repos on the topic page)

- Leads with owners NOT recovered: `VerticalX` (16:9→9:16 engine), `segue` (auto subtitles + auto-zoom + branding, local), `video-effect-reel` (123 ffmpeg effect recipes, MIT), Hop Studio 56 video effects (face tracking), local Russian AI clipper (whisper.cpp + face-track + auto-crop + subtitles), `CaptionPro` (auto-caption generator).
- DO NOT USE (seen here): `capcut-pro-lebelin` / `capcut-pro-banorin` (cracked-CapCut clones), `tiktok-creator-scraper` (scraping).
- `kurbaitaev/ghost-editor` — found via search, not this page — SEARCH-SEEN ONLY (see below).
- **Yield: no verified repo; five leads to resolve, three red flags.**

### video-automation (592 repos on the topic page)

- Leads with owners NOT recovered: `Clips Kitty` / `clips-studio` (Ollama-local clipping, ∼$0.11/2-hr VOD on OpenRouter), `Orkas-VideoStudio` (AI editor for coding agents), `kinocut` (ffmpeg + HyperFrames MCP server), `shorts-kit` (Remotion narrated shorts, 9+ agent skills), 74 HTML explainer boards (Whisper-synced), topic→Short MIT no-key tool, `cutcli` cookbook (CapCut draft CLI), CapCut/Jianying automation toolkit.
- Premiere Pro MCP forks (alternates to catalogued `leancoderkavy/premiere-pro-mcp`) — owners not recovered.
- Skip: "account warming" workbench (red line), faceless factories, omnimux e-commerce studio.
- **Yield: no verified repo; the MCP-server leads (kinocut, Orkas) are the ones to resolve next.**

### short-form-video / video-clipping / opus-clip alternatives / shorts-generator

- `mutonby/openshorts`, `Anil-matcha/AI-Youtube-Shorts-Generator`, `harry0703/MoneyPrinterTurbo`, `RayVentura/ShortGPT` (∼8,100★ MIT, last push Feb 2025 — stale), `FujiwaraChoki/MoneyPrinterV2` (∼32,300★ AGPL-3.0), `xniperbuilds/ripclips`, `hector-ai-91/video-podcast-clipper` (SEARCH-SEEN ONLY), `aminedrif/ai-shorts-generator` (SEARCH-SEEN ONLY), `skullmanhell1/Clipping-Tool` (SEARCH-SEEN ONLY), `Herringbonepatternblackhumor707/bridgeclip` (MIT, Windows-only — VERIFIED, NOT RUNNABLE HERE).

### auto-caption / subtitle-generator / video-transcription

- `sebetancurch/auto-caption` — 16★ MIT — VERIFIED (page opened).
- `muneebkhan08/Capite` — 23★ MIT — VERIFIED (page opened).
- `tehendri/ai-video-captions` — SEARCH-SEEN ONLY (owner mismatch: clone URL says `nicolaigaina/ai-video-captions`).
- `tainguyen07/whisper-subtitle` — MIT — VERIFIED (README crawl; stars n/c; clone URL says `tainguyen/whisper-subtitle` — owner mismatch).
- `Bansheetroyield/ai-subtitle-generator` — MIT — VERIFIED (README crawl; stars n/c; Windows .exe).
- `m1guelpf/auto-subtitle` — already catalogued (skill 61).

### beat-sync

- `aegeavaz/trailvideocut` — SEARCH-SEEN ONLY (API 403). Librosa beat-sync cutter, CLI + GUI, PyPI.
- `niahjo/AI560-AI-Beat-Sync-Video-Editor` — student project, GPU, FCPXML — low value, not pursued.
- `vibegameengine/video-motion-craft` beat-sync reference — method doc, not a tool: fit a least-squares beat grid to librosa's beat sequence (scalar tempo can be off 2%+), residual ≤ ±15 ms = trustworthy grid; classify kick/snare/hat hits; cuts on the grid. Steal the method, not a repo.
- `gooseworks-ai/goose-skills` beat-sync-reel — skill for product-image reels, librosa + ffmpeg, free — reference only.
- BeatNet / madmom / Essentia — already in skill 61 search-found-only; still unverified, no change.

### face-tracking / auto-zoom

- Covered inside the clippers above (ripclips OpenCV face-track + podcast rotating crop; AI-Youtube-Shorts-Generator local OpenCV face-track; video-podcast-clipper MediaPipe 468-point mesh; aminedrif OpenCV smart crop / speaker pan / split screen; Clipping-Tool mediapipe + OpenCV + CPU diarisation).
- `segue` (auto-zoom, owner NOT recovered) — the only standalone auto-zoom lead.
- Punch-in/zoom inside talking-head editors: `MakeMyClip/editor` (punch-ins), `OpenOrbitLabs/Vedit` (jump-cut masking punch-ins), `ronaldtsecf/reel-auto-cut` (auto punch-ins, Cantonese-only) — all SEARCH-SEEN ONLY.

### tiktok-automation

- `davidmosiah/tiktok-agent-publisher` — MIT — VERIFIED (listing). Official TikTok Content Posting API, dry-run safe. The only legit route.
- `makiisthenes/TiktokAutoUploader` — unofficial web-upload endpoint, login cookies — DO NOT USE.
- `masterFuf/taktik-bot` — GPL-3.0 — VERIFIED (page crawl). Likes/follows/DMs/scraping — DO NOT USE.
- `haziq-exe/tiktokautouploader` — fork of the above family (bot-detection evasion, captcha solving) — DO NOT USE.

### silence-removal

- `social-media-skills/video-editing-skill` — MIT — SEARCH-SEEN ONLY. Silence/ums/retakes, punch-ins, −14 LUFS, SRT + chapters.
- `6missedcalls/video-editing-skill` — SEARCH-SEEN ONLY. Bash + ffmpeg + Whisper.
- `w8explorer/kdenlive-ai-video-toolkit` — SEARCH-SEEN ONLY. Silence sped up 4×, chunked OOM-safe processing.
- `WyattBlue/auto-editor` — already catalogued (skill 61). Still the verified silence-cut tool.

## Top 10 finds — ranked for OUR pipeline on THIS VM

1. **`sebetancurch/auto-caption` — 16★, MIT, RUNS HERE.** Free local CapCut-style karaoke captions: faster-whisper word times → animated .ass → ffmpeg burn-in, GUI + CLI, pop/karaoke styles, DaVinci SRT export. Why it matters: v1's captions were plain burned text; this is the exact word-pop caption layer v2 needs, and it runs on CPU with the small model. Small (16 stars, 8 commits) but complete and exactly on-point — judge it by the code, not the star count.
2. **`muneebkhan08/Capite` — 23★, MIT, RUNS HERE (backend-only).** 27 viral caption styles (Hormozi, MrBeast, Submagic Storyteller…), word-level transcript editor, re-render without re-transcribing, MP4/SRT/VTT/ASS export. Why it matters: the style library is v2's taste upgrade — instead of inventing caption looks, pick from 27 proven ones and borrow the ASS presets. Full Docker stack is heavy for 782 MB RAM; run the Flask backend + ffmpeg alone.
3. **`Anil-matcha/AI-Youtube-Shorts-Generator` — 6,748★, MIT, API-KEY-REQUIRED.** Ranked highlights with viral score + hook + reason, dedupe, OpenCV face-tracked 9:16 crop, JSON output, batch mode. Why it matters: the best long→short engine found — it beats autoclip on transparency (editable virality framework, machine-readable JSON out). Local mode CPU-runs; only the highlight-ranking LLM needs an OpenAI/Gemini key.
4. **`mutonby/openshorts` — 10,333★, MIT, API-KEY-REQUIRED.** Moment detection + face-track reframe + subtitles + dubbing + title/thumbnail tools + MCP server. Why it matters: the most complete clipper in the hunt and the only one with an MCP server (agent-drivable). Needs a Gemini key for moment-picking; Docker self-host is heavy here — use the clip logic, not the whole stack, until a bigger machine exists.
5. **`xniperbuilds/ripclips` — 0★, MIT, RUNS HERE.** The only no-API-key end-to-end pipeline found: yt-dlp → transcript → best moments → cut → face-tracked reframe → burned captions, with a podcast mode that rotates the crop between two auto-detected speakers. Why it matters: its architecture IS our pipeline (skill 57 steps 1–3 + 11), so it is the best reference design for Carol — but 0 stars and untouched since Jul 2026 means verify its output on a real clip before trusting it.
6. **`harry0703/MoneyPrinterTurbo` — ∼137,900★, MIT, API-KEY-REQUIRED.** Topic → script → matched stock footage → voiceover → subtitles → music → HD video. Why it matters: it fills skill 57 step 5 (B-roll) with footage matched to the spoken sentence — the one step our pipeline has no tool for. Needs an LLM key; Edge TTS is free.
7. **`tainguyen07/whisper-subtitle` — MIT, RUNS HERE.** faster-whisper + Silero VAD pre-segmentation + word-level timestamp alignment → SRT/VTT/ASS, CLI + web UI, 91% test coverage, reproducible outputs. Why it matters: it upgrades step 2 over raw faster-whisper — VAD chunking + re-anchored word times means tighter captions and fewer drift errors. Stars n/c — verify the count on the page before quoting it.
8. **`OpenCut-app/OpenCut` — ∼97–100k★, MIT, MANUAL-USE ONLY.** Browser-based CapCut-style editor: timeline, text, effects, no watermark, no install. Why it matters: not a pipeline tool, but the manual fallback — when the agent pipeline can't make a human-taste call, Vedant finishes the cut here instead of in paid CapCut.
9. **`mifi/lossless-cut` — ∼46k★, GPL-2.0, MANUAL-USE ONLY.** Lossless trim/split/merge with no re-encoding. Why it matters: the fastest prep step — cutting raw footage down to the usable takes takes seconds, not a re-encode, before the pipeline ever runs.
10. **`Viprasol-Tech/claude-video-editing-skills` — 52★, MIT, RUNS HERE (as skills).** 95 Claude Code skills: auto cuts, captions (Hindi/Devanagari too), motion graphics, designed scene sequences, colour, sound mix, QC. Why it matters: a pattern library to steal from — especially scene-per-phrase sequences (the look v1 lacked) and Hindi caption support for Vedant's audience. It is skill files, not a binary — read and adapt, don't "install and hope".

## Which of these would actually improve the v2 edits — by pipeline step

- **Step 2 Transcript → `tainguyen07/whisper-subtitle`.** Adds VAD chunking + aligned word timestamps over raw faster-whisper. V2 gain: captions land on the word instead of drifting.
- **Step 3 Rough cut → `MakeMyClip/editor` (VERIFY FIRST) + `social-media-skills/video-editing-skill` (VERIFY FIRST).** Both add what auto-editor doesn't: repeated-take removal (keep the last take), filler-word removal, and punch-ins that mask jump cuts. V2 gain: the cut stops looking like a jumpy webcam recording. Neither is verified yet — the 403s blocked them, so this is the first re-check.
- **Step 6 Motion graphics → `Viprasol-Tech/claude-video-editing-skills` (scene sequences) + `muneebkhan08/Capite` (27 caption styles).** V2 gain: scenes that change every phrase and captions with a real style instead of default white text — the two most visible differences between v1's plain clips and a reel that looks designed.
- **Step 9 Beat-sync → `aegeavaz/trailvideocut` (VERIFY FIRST).** Currently step 9 is "librosa + unverified BeatNet/madmom". TrailVideoCut is a working librosa beat-sync cutter (beats/downbeats/structure → cut points → ffmpeg render). V2 gain: cuts that land on the beat instead of on arbitrary word boundaries. Blocked by the 403 — re-verify before adopting.
- **Step 11 Export / Carol's lane → `Anil-matcha/AI-Youtube-Shorts-Generator` (local mode) or `mutonby/openshorts`.** Both add ranked moment-picking with reasons + face-tracked 9:16 reframe. V2 gain: Carol stops cutting at arbitrary timestamps and starts cutting at scored moments with a hook line attached. Both need an LLM key for the picking step — the key is the only blocker.
- **Step 5 B-roll → `harry0703/MoneyPrinterTurbo`.** Adds sentence-matched stock footage. V2 gain: cover cuts where the picture adds meaning, without hand-searching stock sites.
- **Step 1 Ingest → `mifi/lossless-cut` (manual).** V2 gain: raw footage prepped in seconds, lossless, before the pipeline runs.
- **Publishing → `davidmosiah/tiktok-agent-publisher` (official API only).** The only legit auto-publish route found. Still needs Vedant's yes per post — the tool doesn't change the approval rule.

## What did NOT make it, and why

- **Desktop NLEs (Shotcut, Kdenlive, OpenShot, Olive, Natron, OpenReel):** verified and free, but manual editors — they don't move the agent pipeline. Filed for Vedant's manual use.
- **`SamurAIGPT/ai-clipping-generator`:** a SaaS billing boilerplate, not an editing tool.
- **`RayVentura/ShortGPT`:** stale (last push Feb 2025), docs incomplete.
- **`Shaarav4795/ClippedAI`:** no licence + Groq key required — the no-licence alone keeps it out of the top 10.
- **`openclaw-easy/ViralMint`:** capable but AGPL-3.0 + own-keys + only 224 stars; openshorts does the same job with 10k stars and MIT.
- **Faceless factories (MoneyPrinterV2, ViralShorts-Factory, viral-short-videos-ai):** real tools, wrong lane — they generate faceless content, they don't edit Vedant's footage.
- **Windows-only (bridgeclip, ai-subtitle-generator .exe):** can't run on this VM.
- **TiktokAutoUploader / taktik-bot / scrapers / cracked-CapCut clones:** red line — automation, scraping, or piracy. Flagged, never adopted.

## Topics that yielded nothing useful

- **automated-video-editing (12 repos):** descriptions only, no recoverable owner paths; the substance duplicates already-catalogued tools. Nothing adoptable.
- **viral-video (33 repos):** mostly faceless/VEO3/AI-generation and SaaS pitches, not editing tools. Only the two reverse-engineering leads (remake-skill, riffsheet) matter — owners unrecovered.
- **reels-editor (23 repos):** mostly spam (cracked-CapCut clones), scrapers, and portfolio pages. Five leads to resolve, three red flags, zero verified repos.
- **video-automation (592 repos):** huge but noisy — faceless factories, SaaS boilerplates, and MCP servers whose owners weren't recoverable from page text. The kinocut/Orkas MCP leads are worth resolving next hunt.
- **video-transcription as a standalone topic:** not pulled separately — covered by the subtitle-generator search (whisper-subtitle, ai-subtitle-generator). No separate transcription-only tool surfaced beyond faster-whisper/WhisperX, already catalogued.

## Counts

- **Verified in this hunt: 31 repos.** RUNS HERE: 7 (ripclips, auto-caption, Capite-backend, whisper-subtitle, editly, Viprasol skills, viral-short-videos-ai via Docker, RAM-tight). API-KEY-REQUIRED: 10 (openshorts, AI-Youtube-Shorts-Generator, MoneyPrinterTurbo, MoneyPrinterV2, ShortGPT, ClippedAI, ViralMint, ViralShorts-Factory, tiktok-agent-publisher, ai-clipping-comfyui). MANUAL-USE ONLY: 8 (OpenCut, lossless-cut, shotcut, kdenlive, openshot-qt, olive, Natron, openreel-video). NOT RUNNABLE HERE: 2 (bridgeclip, ai-subtitle-generator .exe). DO NOT USE: 2 verified (taktik-bot, TiktokAutoUploader). PAID-adjacent: 1 (ai-clipping-generator SaaS starter). Niche/skip: 1 (beyondgtaclips).
- **Search-seen only (not verified): 17 repos** — listed in skill 61. Re-verify by opening the repo page before first use. Priority re-checks: MakeMyClip/editor, trailvideocut, video-podcast-clipper.
- **Topic-page leads (owner path not recovered): ~20 items** — listed in skill 61. Priority resolves: riffsheet, viral-video-remake-skill, kinocut, Orkas-VideoStudio, Clips Kitty, segue, VerticalX.
- **Duplicates avoided:** autoclip, whisperX, faster-whisper, auto-subtitle, auto-editor, Real-ESRGAN, audiocraft, stable-audio-tools, DeepFilterNet, noisereduce, pyloudnorm, demucs, RVC, AnimeGANv3, ToonCrafter, ComfyUI, motion-canvas, GSAP, blender-mcp, davinci-resolve-mcp, premiere-pro-mcp, capcut-mcp (all already in skill 61 / SKILL.md). `openshorts.io` was already in skill 61's search-found-only list as a name only — now verified as `mutonby/openshorts`.

## Proposed SKILL.md engine-map additions (for the parent to merge — SKILL.md NOT edited here)

- Captions: `sebetancurch/auto-caption` — free local CapCut-style karaoke captions (faster-whisper word times + animated .ass + ffmpeg burn-in) — use it for word-pop captions in v2 (RUNS HERE).
- Captions: `muneebkhan08/Capite` — 27 viral caption styles + word-level transcript editor — use it for the caption style library in v2 (RUNS HERE, backend-only on this VM).
- Clipping: `Anil-matcha/AI-Youtube-Shorts-Generator` — ranked highlights + face-tracked 9:16 crop — use it for Carol's long→short step, local mode (API-KEY-REQUIRED for the highlight LLM).
- Clipping: `mutonby/openshorts` — moment detection + face-track reframe + subtitles + MCP server — use it as the reference clipper (API-KEY-REQUIRED: Gemini).
- Clipping: `xniperbuilds/ripclips` — no-key yt-dlp→transcript→cut→reframe→captions pipeline with podcast two-speaker crop — use it as the reference design for Carol (RUNS HERE, 0 stars, unproven).
- Transcript: `tainguyen07/whisper-subtitle` — faster-whisper + Silero VAD, word timestamps, SRT/VTT/ASS — use it for tighter word times in step 2 (RUNS HERE).
- B-roll/faceless: `harry0703/MoneyPrinterTurbo` — topic→script→stock footage→voiceover→subtitles→music — use it for B-roll matching in step 5 (API-KEY-REQUIRED for LLM).
- Rough cut: `mifi/lossless-cut` — lossless trim/split/merge with no re-encoding — use it to prep raw footage fast, manual (MANUAL-USE ONLY).
- Manual finish: `OpenCut-app/OpenCut` — browser CapCut-style editor — use it when Vedant hand-finishes a cut (MANUAL-USE ONLY).
- Beat-sync: `aegeavaz/trailvideocut` — librosa beat-synced cutter, CLI+GUI — VERIFY FIRST (page open blocked 403; search-seen only), candidate for step 9.
- Talking-head: `MakeMyClip/editor` — local no-key editor: silence+retakes+captions+punch-ins, FCP/DaVinci/Premiere export — VERIFY FIRST (page open blocked 403; search-seen only), candidate for steps 3+6.
- Publishing (legit only): `davidmosiah/tiktok-agent-publisher` — official TikTok Content Posting API, dry-run safe — use it for TikTok posting when Vedant approves (API-KEY-REQUIRED: TikTok OAuth).
