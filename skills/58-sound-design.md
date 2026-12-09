# Sound design — clean voice, music, SFX, loudness

Class: Editing skill — how a video sounds: voice cleanup, music and SFX generation, loudness, and the order sound is built in.
Source: research 8 Dec 2026 — verified repos (each opened on github.com 8 Dec 2026): facebookresearch/audiocraft, Stability-AI/stable-audio-tools, Rikorose/DeepFilterNet, timsainb/noisereduce, csteinmetz1/pyloudnorm, facebookresearch/demucs (archived), Anjok07/ultimatevocalremovergui, RVC-Project/Retrieval-based-Voice-Conversion-WebUI. Plus existing skill: hkchengrex/MMAudio. Search-found only (not verified — do not use as confirmed): BeatNet, madmom, Essentia.
Owner agents: Alex (short-form — owns sound) → Bella (long-form) → Vera (Checker — listens for muddy voice / loud music).
Date: 8 Dec 2026. Free-only; nothing installed.

## The chain — in order, every time

1. **Denoise the voice** (first — clean before anything else).
2. **Separate** only if needed (remove music bleed / isolate vocals).
3. **Generate** music/SFX only where the video needs it.
4. **Mix** — voice clear above music and effects, always.
5. **Normalise loudness** (last — consistent loudness across clips).

## The tools — one plain-English line each

- **DeepFilterNet** (`Rikorose/DeepFilterNet`, 5,200 stars, MIT/Apache-2.0) — cleans speech noise in real time on CPU, no GPU needed — use it first on every voiceover.
- **noisereduce** (`timsainb/noisereduce`, 1,887 stars, MIT) — lightweight spectral-gating denoise with no model download — use it when DeepFilterNet is overkill.
- **pyloudnorm** (`csteinmetz1/pyloudnorm`, 798 stars, MIT) — measures and normalises loudness to a LUFS target — use it last so every clip is the same loudness.
- **MMAudio** (`hkchengrex/MMAudio`, already in the engine) — generates sound effects and ambience synced to a silent video or a text prompt — use it only for short clips (~8s) and only non-commercial unless the licence is cleared; checkpoints are CC-BY-NC.
- **AudioCraft** (`facebookresearch/audiocraft`, 24,011 stars, MIT code, weights CC-BY-NC 4.0) — text-to-music (MusicGen) and text-to-sound (AudioGen) — use it for free music/SFX generation; weights are non-commercial, flag for commercial use; GPU-heavy (16 GB for medium model).
- **Stable Audio Tools** (`Stability-AI/stable-audio-tools`, 3,925 stars, MIT code) — text-to-audio/music/SFX up to 47s stereo 44.1 kHz, no realistic vocals — use it for longer music beds; weights gated on Hugging Face under Stability AI Community Licence (terms must be accepted first); GPU-heavy.
- **Ultimate Vocal Remover** (`Anjok07/ultimatevocalremovergui`, 27,578 stars, MIT, v5.6) — GUI app that separates vocals from instruments with several engines — use it to isolate clean vocals or remove music bleed; GPU recommended (6 GB minimum, 8 GB recommended); CPU conversion is slow.
- **Demucs** (`facebookresearch/demucs`, 10,440 stars, MIT) — splits a song into drums/bass/vocals/other — use it only with care: **upstream is archived and not maintained**; maintainer fork `adefossez/demucs` not yet verified. Prefer UVR above.
- **RVC WebUI** (`RVC-Project/Retrieval-based-Voice-Conversion-WebUI`, 39,523 stars, MIT) — trains a voice-conversion model from ≤10 min of voice — use it **only with the speaker's own voice and consent**; voice-cloning / impersonation risk. Not a default step.

## Rules

- Voice first: if the voice is muddy, no music or SFX will save the video. Denoise, then listen, then add anything else.
- Music bed: one track, ducked −12 dB under voice, never competing. If you notice the music, it is too loud.
- SFX sparse: one effect per beat at most. A "whoosh" on every cut is noise, not design. Silence is a cue — 0.5s of silence before a key line hits harder than any effect.
- Loudness target: normalise to −14 LUFS for short-form (CapCut draft tools use −14 LUFS as their reference); keep peaks below −1 dBTP. Check with pyloudnorm, not by ear alone.
- Licences: MMAudio and AudioCraft weights are CC-BY-NC (non-commercial). Do not use their output in a commercial video unless the licence is cleared. Prefer DeepFilterNet/noisereduce/pyloudnorm (permissive licences) for anything commercial.
- GPU reality: AudioCraft medium, Stable Audio, UVR GPU mode, and Demucs need a GPU this VM does not have. CPU-safe chain on this VM: noisereduce → pyloudnorm → ffmpeg loudnorm. The rest is filed for a GPU machine.

## Checks before using

- Never generate music/SFX before the voice is clean.
- Never use RVC to clone anyone else's voice.
- Never ship a video where music sits above the voice — Vera checks this in QA (skill 57).
- BeatNet / madmom / Essentia (beat/tempo tagging) were search-found only, not directly opened — verify before use; librosa (already in the engine) still owns beat detection until then.

## Verified additions, 9 Dec 2026 (from skill 72, viral audio research)

- **Automatic ducking is tested and works on this VM.** ffmpeg `sidechaincompress` keyed off the voice, `threshold=0.05:ratio=8:attack=20:release=250:makeup=1`, drops music 8.6 dB under speech (mean -15.4 dB to -24.0 dB). Mix with music base at 0.35, not a flat 0.10. Note: ffmpeg rejects makeup below 1, use 1, not 0. This replaces the flat 0.10 music level used in v2.
- **V2 loudness, measured honestly.** The v2 voice track measures -15.54 LUFS integrated on pyloudnorm and -15.55 on ffmpeg loudnorm, two meters agreeing within 0.1 LU. That is about 1.5 LU quieter than the -14 target, so use two-pass loudnorm to -14 LUFS, TP -1.5, LRA 11, and verify with pyloudnorm afterwards.
- **pyloudnorm installs cleanly here.** Use `python3 -m pip install --break-system-packages pyloudnorm`. The plain `pip install --user` path fails on this machine.
- **aubio verified as a repo** (`aubio/aubio`, 3,796 stars, GPL-3.0): beat, onset, tempo, pitch, CPU only. Best beat detection bet for cut timing if librosa fights back. Note: librosa is NOT installed on this VM as of 9 Dec 2026, it needs a pip install before any pipeline step calls it.
- **earshot verified as a repo** (`Leonxlnx/earshot`, 6,722 stars, MIT): SFX rendered in code from plain words, CPU only, no audio files, no model download. Not yet installed. Test next: if it renders a clean whoosh, it becomes the default SFX source.
- **SFX sources, verified licences:** Mixkit SFX and Pixabay SFX are free for commercial use with no credit. Freesound is per-sound (CC0, CC BY, CC BY-NC), filter by CC0, free account needed. Zapsplat free tier is commercial but needs a credit line, MP3 only, 4 downloads per hour.
- **Trending audio rule:** a trending song is only usable inside the app that licenses it, on a personal or creator account. Cross-posting the same video strips the licence. For cross-platform edits, use Mixkit, Pixabay, or the YouTube Audio Library. In-app discovery: Reels camera, Audio, Trending tab, upward arrow marker, audio page use counts, Professional Dashboard panel, Edits app trending tab, twice a week.
- **MMAudio licence, restated 9 Dec:** checkpoints are CC-BY-NC, not commercial. Do not use its output in a published @runbyved video.
