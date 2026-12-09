# 70 — Viral Audio, Sound Engineering, Caption Training

Research round, 9 Dec 2026. Owner: Alex (Editor). Used by: Vera (Checker), Wren, Carol, Bella.
Free-only rule applies throughout: no paid tiers, no paid API plans. Anything marked paid below is listed so it can be recognised and avoided, not used.

## 1. Viral audio — where to find trending sounds, legally

### The rule that matters most
A trending song on TikTok or Instagram is NOT free to use in a commercial/brand video. Business accounts only see the Commercial Music Library (about 1M pre-cleared tracks); general-library sounds are not pre-cleared for commercial content. @runbyved is a creator account, not a business account, but the day it monetises or runs ads this flips. Two safe lanes:
- Lane A (safest, always usable): free licensed music/SFX libraries (below).
- Lane B (trend-riding): use a trending sound inside the platform's own editor/audio picker, where the platform's licence covers the post. Never download a trending song from a third-party site and burn it into an edit.

### Free trending-sound trackers (no login needed for the basics)
- **TikTok Creative Center, Trends → Songs** (ads.tiktok.com/business/creativecenter): TikTok's own free chart. Ranks songs by country and time period (7/30/120 days). Filters: "New to top 100" (the closest thing to an early warning), "Approved for business use". Shows rank, popularity curve, video count. Covers songs, not spoken meme audio. Check weekly; jump on a rising sound within 24–72 hours, while it is rising, not after it peaks.
- **Tokchart** (tokchart.com): tracks which sounds are used in new videos, with % growth, a 1–1000 score, avg videos/day over 7 days, countries. Top 25 free preview; full is paid ($14.99/mo), do not pay.
- **TokConnect** (tokconnect.com): lists sounds for any keyword with video counts; re-run days later to see growth. Free with credit link.
- **InsightTok AI**: free account scan, no signup; Pro is $9.99/mo, do not pay.
- **In the apps (free, fastest signal):** TikTok + → Add sound (recommended tracks); tap the spinning record on any video to open its sound page and see how many videos use it. Instagram: trending section in the audio library, and the Reels feed itself. The feed is the trend detector: if you keep hearing a sound, it is trending.
- **Virlo** (Virlo-AI/Virlo-Agent-Plugin, GitHub): MCP server + skills for Claude Code/Cursor/Codex. Tools include get_breakout_sounds, get_trending_sounds, lookup_sound, search_sounds, get_sound_usage_history, plus trending videos, hooks, creators. Built on the Virlo API; the MCP/skills are free to install but the underlying API is metered — check pricing before running research jobs, and do not run it without Vedant's yes on any spend.

### Free music libraries (commercial-safe, the default lane)
- **Mixkit** (mixkit.co): free music + SFX, free for commercial use, no attribution. Already used: "Upbeat Jazz" by Francisco Alvear (item 644) in v1/v2. Keep a local library of 10–20 pre-cleared tracks, tagged by mood/tempo.
- **Pixabay Music** (pixabay.com/music): Pixabay Content Licence, free commercial, no attribution.
- **YouTube Audio Library** (studio.youtube.com → Audio Library): free tracks + SFX, each labelled attribution-required or not.
- **Free Music Archive** (freemusicarchive.org): curated, explicit CC licence per track.
- **Freesound** (freesound.org): best source for individual SFX (whooshes, impacts, UI sounds). Mixed licences, stated per file — check each one.
- **Incompetech** (incompetech.com): Kevin MacLeod catalogue, CC-BY (attribution required). Enormously overused — pick the less obvious tracks.
- **Uppbeat / Zapsplat**: free tiers with varying attribution rules; read each one's terms.
- **TikTok Commercial Music Library**: 1M+ pre-cleared songs for business accounts; check the "Approved for business use" filter in Creative Center.

### Audio virality signals (from Yash-Kavaiya/viral-video-editor-skill, VIRAL_PATTERNS.md)
- Confident speech pace: 130–160 words per minute.
- Dynamic range: mix of loud and soft moments; no dead air, every second has sound.
- Trending audio: using a platform-trending sound increases reach 3–5x (their claim, not independently verified).
- Sync cuts to beat drops; match energy levels to music; use sound as a hook element; always have a sound-off alternative (captions carry it).

## 2. Sound engineering for viral videos

### The mix hierarchy (never changes)
Voiceover is dominant, SFX punctuate, the bed is felt, not heard. Mix levels used in v2 and kept: music at 0.10 volume, sidechain-ducked under speech; final loudness −14 to −16 LUFS, true peak under −1 dBTP. Voice first, everything else under it.

### Free tools that run on this VM (no GPU, ~782 MB free RAM)
- **ffmpeg** (installed, 8.1.2): the whole mix chain. `sidechaincompress` (not `sidechaincompressor`) for ducking; `loudnorm` + limiter for LUFS; `asplit` when audio feeds two consumers; fades before concat. Already proven in v1/v2.
- **pyloudnorm** (csteinmetz1/pyloudnorm): measure and normalise loudness to a LUFS target. Use it last.
- **librosa** (librosa/librosa): tempo, beats, onsets — place cuts on the beat. Python only, no GPU.
- **DeepFilterNet** (Rikorose/DeepFilterNet): denoise speech in real time on CPU. Denoise every voiceover first.
- **noisereduce** (timsainb/noisereduce): lightweight denoise, no model download.
- **Ultimate Vocal Remover** (Anjok07/ultimatevocalremovergui): separate vocals from instruments; GPU recommended, use sparingly.
- **ffmpeg-skill MCP** (kajisho5/ffmpeg-skill, ~15K stars): 41 FFmpeg tools with an MCP server for Claude Code/Cursor/Codex — cut, captions, reframe, loudness, platform exports. No cloud, no API keys. Free, self-hosted. This is the closest thing to an agent-driving-ffmpeg timeline, and it runs on this VM. Install: `npx ffmpeg-skill`.

### Procedural SFX — generate your own, no licence risk
- **Reh1t/reel-pipeline** (MIT, created 30 Nov 2026): $0, 100% local AI video pipeline, JSON script → 1080×1920 reel, with procedural SFX (`whoosh`, `pop`, `click`, `key`, `stamp`, `chime`) generated offline in `sfx.py`, speech-ducked music bed, Remotion motion graphics, 15 motion scenes, masters to −16 LUFS. Full local build needs CUDA GPU (tested RTX 3070 Ti) for Chatterbox TTS; the 60-second visual preview needs no GPU. SFX generator is the part to steal: procedural whooshes/pops need no licence and no download.
- **Meta AudioCraft** (facebookresearch/audiocraft, MIT code, ~23.9K stars): MusicGen (text → music) + AudioGen (text → SFX/environmental audio) + EnCodec. Weights are CC-BY-NC 4.0, non-commercial only. MusicGen-small is 300M params, ~4 GB VRAM; medium 1.5B needs ~8 GB; large 3.3B needs ~16 GB. CPU fallback is very slow (10–30 min for 8 seconds of audio). Verdict: GPU-machine only, non-commercial weights — do NOT use its output in monetised @runbyved videos. Keep it as a research tool.
- **ElevenLabs SFX v2** (cloud, needs API key, paid): best quality, 48 kHz, up to 30 s, seamless loops. About 1/3 of generations come back near-silent — audit every file with `ffmpeg volumedetect` and reject anything peaking below the threshold. Paid, so NOT used under free-only; listed because the mrpaidsocial sound-design skill documents the audit loop, which applies to any generated SFX.

### SFX craft rules (from mrpaidsocial sound-design + anymotion motion-audio)
- Fewer, better cues. One considered impact beats ten UI blips. Sound everything and it becomes a slot machine.
- Sync to the visual accent, not near it. The ear detects audio-visual misalignment at ~20–40 ms. When in doubt, place the sound 1–2 frames early; audio leading video is far less noticeable than audio lagging.
- Frequency carries meaning: low frequencies read as weight and arrival; high frequencies as precision and small detail. A large panel sliding in wants a low whoosh with body; a checkbox tick wants a short, bright click.
- Layer for impact: a convincing impact is three sounds — a transient (click), a body (thump), a tail (reverb/decay). Any one alone sounds thin.
- Whooshes are a taste risk: one reviewer killed every whoosh as "cheesy". Default to silence or a soft pop; reserve whooshes for section cuts.
- Match sound semantics to on-screen motion: a counter draining to zero gets a falling pitch, never a rising tick.
- Design for silence first: the visual must read silent, then audio rewards unmuting. Cutting on the beat is the single strongest free thing you can do to make a film feel professional.
- Build a local SFX library once: whoosh, pop, click, stamp, chime, riser, sub-drop, impact. Procedural (reel-pipeline sfx.py) or Freesound/Mixkit, all licence-checked, tagged by use.

## 3. Caption training — word-by-word, karaoke-style, on CPU

### The stack that works on this VM (proven in v2, upgrade path below)
- **faster-whisper** (SYSTRAN/faster-whisper): Whisper up to 4× faster, less memory, CPU or GPU. Already installed in ~/workspace/video-edits/.venv/ (av pinned to 12.3.0 — av 19 breaks faster-whisper, do not upgrade). Use `small` model on CPU; `tiny` drops words, never use it for captions. Word-level timestamps on.
- **WhisperX** (m-bain/whisperX): faster-whisper + wav2vec2 forced alignment, word times to <100 ms. Use when the pop drifts off the word. Needs a model download; test one clip first.
- **libass + ffmpeg**: burn styled captions into the video. v2 used PIL graphics + libass; v2 flaw was captions crossing cuts — re-time captions at every cut (skill 66, Stage 2).

### Best free caption tool found: sebetancurch/auto-caption
- **What it is:** free, local, CapCut-style karaoke captions for shorts and reels. No subscriptions, no watermarks, no uploads. Feed it a video → transcribes locally with faster-whisper (word-level timestamps) → groups words into short lines tuned for 9:16 → generates an .ass subtitle file with per-word karaoke animations → burns captions in with ffmpeg, and always saves the subtitle files too.
- **Use:** `autocaption clip.mp4` → clip.captioned.mp4 + clip.ass + clip.davinci.srt. Styles: pop, karaoke. Flags: --style, --highlight-color, --position, --words-per-line (default 4), --max-chars (18), --model (auto: medium.en on GPU, small.en on CPU), --device cpu. `--words-per-line 1` gives the big one-word-at-a-time style. GUI (AutoCaption.bat/.command) or CLI; first launch installs everything, first transcription downloads a Whisper model (~500 MB, one time).
- **Verdict:** the top caption candidate to install and test (needs Vedant's yes for install). It replaces the hand-rolled v2 caption code with a tested karaoke engine.
- Related skill: SebDuffy whisper-caption-burn (faster-whisper/WhisperX → animated .ass → burn or soft-mux, active word pops + accent colour, TikTok/Reels style). Same stack, different wrapper.

### Caption craft rules (from the caption skills + v2 lessons)
- Caption the EXACT rendered clip, not the raw footage. If the video was cut, transcribe the cut (its own timeline) or every caption drifts out of sync. One WhisperX/faster-whisper pass per clip.
- Bottom-middle safe zone only. Captions live along the bottom third and never cross the speaker's face.
- Never let a caption span a cut. Re-time at every cut (v2 Job 1 flaw).
- 1–4 words per line on 9:16; max ~18 chars per line. Active word highlighted (yellow), rest white. Bold font, strong outline, readable on any background.
- Correct obvious ASR errors after transcription (names, numbers, product terms); caption text must agree with any on-screen number.
- Style per video, one style only: pop (word pops in) or karaoke sweep (highlight sweeps through each word). Do not mix styles in one video.
- Remotion path (GPU machine only): `npx remotion add @remotion/captions`, `createTikTokStyleCaptions` with combineTokensWithinMilliseconds ~1100; highlight the active token in the brand accent on a subtle glass pill; anchor bottom 74, left 50%.

### Caption training loop (how the agent gets better at captions)
1. Pick one reference reel from ~/workspace/runbyved-reference/ with great captions.
2. Transcribe it, extract its caption timing/style (words per line, highlight colour, position, pop vs sweep).
3. Apply the same style to one of our v2 edits; render; watch side by side.
4. Score: does the word land on the beat? Is any word unreadable? Does any caption cross a cut or cover a face?
5. Record the winning style per creator in the reverse-engineering notes. Build a caption style sheet: 3 proven styles (pop, karaoke, one-word) with exact font, size, colour, position, words-per-line.

## 4. How this connects to the pipeline
- Sound is step 8 in skill 66 (engine v2), captions are step 2/3. Both now have a named free tool per job instead of hand-rolled code.
- Test order (needs Vedant's yes for installs): auto-caption first (biggest visible upgrade), then ffmpeg-skill MCP (agent-driven ffmpeg), then reel-pipeline SFX generator (procedural SFX library). AudioCraft stays GPU-only and non-commercial — do not install on this VM.
- Every music/SFX file used in an edit gets a licence line in the edit's README: source, licence, commercial-safe yes/no.
