# Viral audio and sound engineering for @runbyved

Class: Editing skill, sound sources plus sound engineering repos plus a tested recipe.
Source: research 9 Dec 2026, overnight loop. Web sources checked 9 Dec 2026, GitHub repos checked via the GitHub API the same morning. Note: the unauthenticated GitHub API rate limit (60 requests per hour) was hit partway through verification, so repos already verified in skill 58 on 8 Dec are cited from skill 58, and anything marked "not verified this run" was not confirmed.
Owner agents: Alex (short-form, owns sound) → Bella (long-form) → Vera (Checker, listens for muddy voice or loud music).
Date: 9 Dec 2026. Free-only. Nothing paid, no copyrighted trending songs in the edit file.

## The rule that decides everything

Trending songs and royalty-free music are two different lanes. Do not mix them up.

1. **A trending song can only be ridden inside the app that licenses it.** On a personal or creator Instagram account, tap the trending sound in the Reels audio browser and post inside Instagram. Meta has cleared that use for Instagram only. The moment the same video is exported and reposted to YouTube, TikTok, or a website, the licence no longer covers it. Business accounts get a smaller commercial library and cannot use most trending songs at all. TikTok works the same way: the consumer trending catalogue is for personal accounts inside TikTok, brand accounts are limited to the Commercial Music Library.
2. **For a video that goes to more than one platform, the music must come from a royalty-free library** (Mixkit, Pixabay, YouTube Audio Library, and the rest below). That is the lane our pipeline uses, because every @runbyved edit is cut once and posted in more than one place.
3. **Trending audio is worth about 9 percent of what makes a Reel perform**, per the Progression Agency guide checked 9 Dec 2026. The first two seconds and the cover do far more work. Chase the sound only when it fits a reel we would make anyway.

## 1. Free viral audio sources

| Source | Licence | Commercial use | Credit | Account | How to find what is trending now |
|---|---|---|---|---|---|
| Mixkit music and SFX (mixkit.co) | Mixkit Licence, separate terms for music and SFX | Yes. Music: web, social, podcasts, ads. Not TV, radio, games, CDs, DVDs. SFX: also games and broadcast | No | No | No trending chart. Browse by mood or genre (calm piano, emotional, documentary), sort by popular. Small curated library, fast picks. |
| Pixabay Music and SFX (pixabay.com/music) | Pixabay Content Licence (not CC0, except content published before 9 Jan 2019) | Yes, including social, podcasts, client videos. Cannot resell the track standalone | No, appreciated | No for most downloads | Search by mood or genre, trending pages. 290,000+ tracks, 130,000+ SFX. Keep the download receipt: some contributors register tracks with Content ID, so a licensed track can still draw an automated claim. |
| YouTube Audio Library (inside YouTube Studio) | YouTube Audio Library licence, or CC BY per track | Yes on YouTube, monetisable in the Partner Program. Off YouTube, nothing is promised | CC BY tracks only | Yes, YouTube Studio | Filter by genre, mood, duration, attribution. No viral chart. Safest source when the video lives on YouTube. |
| Uppbeat free tier (uppbeat.io) | Uppbeat free licence | Own channels only. Paid ads and client work need Pro | Yes, a credit code per video | Yes | 3 downloads upfront, then 1 per month, 25 percent of the catalogue. Good for one strong track a month, not a bulk source. |
| Free Music Archive (freemusicarchive.org) | Mixed Creative Commons per track | CC BY and CC0 yes. CC BY-NC no, it bans monetised video | CC BY tracks yes | No | Read the licence tag on every track. Deep catalogue, strong for piano and ambient. |
| Freesound (freesound.org) | Per sound: CC0, CC BY, CC BY-NC, Sampling+ | CC0 and CC BY yes. CC BY-NC no | CC BY yes, CC0 no | Yes, free | Filter search by CC0. 736,708 sounds. Best for one odd specific sound (a gate, a train, a room tone). Check the licence on every file. |
| Zapsplat (zapsplat.com) | Standard licence | Yes, including broadcast and client work | Yes, on the free Basic plan | Yes | 160,000+ SFX, MP3 only on free, 4 downloads per hour. Big library, costs a credit line. |
| Sonilo (sonilo.com) | Sonilo licence | SFX yes, including paid ads. Music needs Pro | No | No | 3,463 sounds in 66 categories. Small but clean, WAV and MP3. |
| Meta Sound Collection and in-app Reels audio | Meta licence, inside Instagram only | Personal and creator accounts, non-promotional posts. Business accounts restricted | No | Instagram app | This is the only legal way to ride a trending song. See the discovery method below. |
| TikTok trending sounds and Commercial Music Library | TikTok licence, inside TikTok only | Consumer catalogue: personal accounts only. Commercial Music Library: brands | No | TikTok app | Trends usually land on TikTok 1 to 2 weeks before Reels, so it is an early warning radar. |

Sources not verified this run, do not use until checked: FreePD (named in the brief, not checked 9 Dec), FilmCrux free whoosh and braaam packs (no licence terms stated on the download page, free for an email address).

## 2. How to find what is trending right now, without scraping or a login outside the app

No third-party list stays fresh. Every published "trending audio this week" list is compiled by someone opening the app and looking, and a trend is usually past its peak by the time it is written up. Do it in the app, twice a week, in about two minutes. Trends live 3 to 7 days, so daily checking is wasted effort.

1. **Reels camera, Audio, Trending tab.** Open the Reels camera, tap Audio, look for the upward arrow beside a track. The arrow is Instagram's own trending marker, updated continuously.
2. **Audio page.** Tap any audio name at the bottom of a Reel to see how many Reels use it. Sweet spot is early: about 1,000 to 10,000 uses is proven but not saturated, under about 50,000 is still early enough to stand out.
3. **Professional Dashboard.** Creator and business accounts get a trending audio panel under Tips and resources, weighted to region and account.
4. **Edits app, trending tab.** Shows trending Reels with view, like, and share counts, plus Use audio.
5. **Scroll test.** Scroll Reels for 10 minutes. A sound heard 3 or more times in one session across unrelated creators is trending.
6. **TikTok first.** Check TikTok trending sounds, then search the same track in Instagram's library. The 1 to 2 week lag is the window to be early on Reels.
7. **Curation accounts.** Follow 3 to 5 accounts that post trending audio daily and turn on notifications. They do the watching for you.
8. **Save, do not use yet.** Tap Save Audio on anything promising. Use it only when it fits a reel already planned.

Rule: if the trending sound does not fit the reel, skip it. A wrong sound hurts more than no trend helps.

## 3. Sound engineering repos, verified 9 Dec 2026

Verdict key: RUNS HERE means it works on this CPU-only VM with about 8 GB RAM and no GPU. All star counts are from the GitHub API, 9 Dec 2026, except where noted.

| Repo | Stars | Licence | What it does, in one line | Runs here |
|---|---|---|---|---|
| ffmpeg `sidechaincompress` plus `loudnorm` (built into ffmpeg 8.1.2 on this VM) | n/a, part of ffmpeg | GPL/LGPL (ffmpeg build) | Automatic ducking plus EBU R128 loudness normalisation, no install, no model | YES, verified by test, see section 4 |
| `csteinmetz1/pyloudnorm` | 798 (skill 58, 8 Dec) | MIT | Measures and normalises loudness to a LUFS target in Python | YES, installed and verified 9 Dec, agrees with ffmpeg loudnorm within 0.1 LU |
| `spotify/pedalboard` | 6,538 | GPL-3.0 | Pro audio effects (compressor, EQ, reverb, limiter) as a Python library | YES in principle, CPU only, pip install, not yet run here |
| `aubio/aubio` | 3,796 | GPL-3.0 | Beat, onset, tempo, and pitch detection from audio, C library plus Python | YES in principle, CPU only, pip install aubio, not yet run here. Best beat detection bet for cut timing |
| `MTG/essentia` | 3,839 | AGPL-3.0 | Full audio analysis: loudness, BPM, key, mood, plus Python bindings | Probably, CPU only, but AGPL needs care if ever hosted as a service, and the install is heavy |
| `CPJKU/madmom` | 1,750 | Unclear, GitHub API says NOASSERTION | Beat, downbeat, and chord tracking in Python | CPU yes, but check the licence before use |
| `Leonxlnx/earshot` | 6,722 | MIT | Sound effects rendered in code from plain words, CPU only, no audio files, no model download | Looks yes by design, not yet installed. Most interesting new find: whooshes without downloads or licences to check |
| `LuminaBench/lumina-sfx` | 357 | Unclear, GitHub API says NOASSERTION | Offline sound studio for coding agents, 2,882 editable sounds | NO, not until the licence is confirmed |
| `dlepaux/realtime-bpm-analyzer` | 338 | Apache-2.0 | Tempo detection in the browser with the Web Audio API | n/a, browser side, not the VM pipeline. Useful if a web tool ever needs BPM |
| `indiscipline/ffmpeg-loudnorm-helper` | 23 | GPL-3.0 | Tiny CLI wrapper around ffmpeg loudnorm | YES, but ffmpeg alone already does it, marginal value |
| `lxl66566/audio-loudness-batch-normalize` | 3 | MIT | Batch EBU R128 normalisation in Rust | YES after a cargo build, marginal value over ffmpeg |
| `ceva-ip/DPDFNet` | 346 | Apache-2.0 | Real time speech cleanup, streaming speech enhancement | Probably, small model, CPU plausible. Test next, not yet run |
| `Rikorose/DeepFilterNet` | 5,200 (skill 58, 8 Dec) | MIT/Apache-2.0 | Cleans speech noise in real time on CPU | YES, from skill 58, first step on every voiceover |
| `timsainb/noisereduce` | 1,887 (skill 58, 8 Dec) | MIT | Lightweight spectral gating denoise, no model download | YES, from skill 58, use when DeepFilterNet is overkill |
| `facebookresearch/audiocraft` | 24,011 (skill 58, 8 Dec) | MIT code, weights CC-BY-NC 4.0 | Text to music (MusicGen) and text to sound (AudioGen) | NO on this VM, GPU heavy, and weights are non-commercial |
| `Stability-AI/stable-audio-tools` | 3,925 (skill 58, 8 Dec) | MIT code, weights under Stability AI Community Licence | Text to audio and music up to 47 seconds | NO on this VM, GPU heavy |
| `open-mmlab/Amphion` | 10,365 | MIT | Toolkit for audio, music, and speech generation | NO on this VM, GPU heavy |
| `multimodal-art-projection/YuE` | 13,928 | Apache-2.0 | Frontier music generation, symbolic planning, covers | NO on this VM, GPU heavy |
| `hkchengrex/MMAudio` | skill 58, 8 Dec | Checkpoints CC-BY-NC | Generates SFX and ambience synced to silent video or a text prompt | NOT for published work. Checkpoints are CC-BY-NC, not commercial. Recorded again 9 Dec, do not recommend for @runbyved posts |
| BeatNet (beat tracking) | unknown | unknown | Beat tracking | NOT VERIFIED THIS RUN. The repo path guessed in the brief returned nothing, likely the GitHub rate limit, not proof it is gone. Do not use until rechecked |

Notes on the table: librosa is the engine's beat detection default from skill 58, but it is NOT installed on this VM as of 9 Dec 2026 (import fails), so it needs a pip install before any pipeline step calls it. `aubio` is the lighter replacement if librosa install fights back. `earshot` deserves a real test next: if it renders a clean whoosh from a text prompt with no download, it replaces the SFX download step entirely.

## 4. What was tested here, 9 Dec 2026

Test files: voice from `workspace/video-edits/shortform-edit/v2.mp4` (36.6 s), music from `workspace/video-edits/podcast-clip/music-upbeat-jazz.mp3` (the Mixkit track used in v2). All in `/tmp/audiotest`, ffmpeg 8.1.2, no installs needed for the ffmpeg half.

1. **Ducking works, and it is the single biggest sound upgrade.** Chain: music through `sidechaincompress` keyed off the voice, `threshold=0.05:ratio=8:attack=20:release=250:makeup=1`. (Note: makeup below 1 is rejected by ffmpeg, so use 1, not 0.) Music mean level fell from -15.4 dB to -24.0 dB while speech is playing, a drop of 8.6 dB. In the gaps between lines the music comes back up, so the track breathes instead of sitting flat.
2. **Ducked mix versus flat mix.** Flat mix (music fixed at 0.10, the v2 method): mean -17.3 dB. Ducked mix (music base 0.35, ducked under voice): mean -17.2 dB. Same overall loudness, but the ducked version lets the music be heard in the gaps and keeps the voice clear during speech. That is the whole point: louder music where nobody is talking, quieter music where somebody is.
3. **Loudness, two meters agree.** pyloudnorm (installed 9 Dec via pip) measured the v2 voice track at -15.54 LUFS integrated. ffmpeg loudnorm measured the same material at -15.55 LUFS. Two independent meters within 0.1 LU. The v2 brief said about -14.5 LUFS; the measured integrated loudness is about -15.5 LUFS, so v2 is roughly 1.5 LU quieter than the -14 target. A single loudnorm pass to -14 lands at -14.55 LUFS, close but not exact, so use the two-pass method in the recipe below.
4. **pyloudnorm installs cleanly.** `python3 -m pip install --break-system-packages pyloudnorm` works. The plain `pip install --user` path failed on this machine (externally managed environment), use the `python3 -m pip` form.

## 5. Sound recipe for a @runbyved reel

Use this exact order every time. Voice first, music second, effects last, loudness at the end.

1. **Clean the voice.** noisereduce for light noise, DeepFilterNet for bad rooms. Listen before adding anything. If the voice is muddy, no music or SFX will save the video.
2. **Pick one music track** from section 6, or from Mixkit or Pixabay by mood. One track only. Cut it to the reel length, fade out over the last 1 second.
3. **Duck it automatically.** Do not set a fixed low volume. Use the tested chain so the music dips under speech and returns in the gaps:
   `ffmpeg -i music.wav -i voice.wav -filter_complex "[0:a][1:a]sidechaincompress=threshold=0.05:ratio=8:attack=20:release=250:makeup=1[ducked]" -map "[ducked]" ducked.wav`
   Then mix with the music base at 0.35:
   `ffmpeg -i voice.wav -i ducked.wav -filter_complex "[1:a]volume=0.35[m];[0:a][m]amix=inputs=2:normalize=0[mix]" -map "[mix]" mix.wav`
4. **SFX, sparse.** One effect per beat at most. A whoosh goes 80 to 120 ms BEFORE the cut it marks, so the ear anticipates the eye. Never a whoosh on every cut. Silence is a cue: 0.5 seconds of silence before a key line hits harder than any effect.
5. **Loudness last, two passes.** Pass one measures, pass two applies, target -14 LUFS, true peak -1.5, LRA 11:
   `ffmpeg -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null -`
   Then pass two with the measured values from pass one (`measured_I`, `measured_TP`, `measured_LRA`, `measured_thresh`, `offset`), `linear=true`. Verify with pyloudnorm afterwards, target -14.0 LUFS plus or minus 0.5, peaks below -1 dBTP.
6. **Checker listen.** Vera listens for muddy voice or loud music before anything ships. If the music is noticed, it is too loud.

## 6. Five free tracks and SFX that fit our mission

Mission content is first principles thinking: how money moves, how economies move, how thought works, psychology, people, understanding. The sound should feel curious and thoughtful, not hypey, not corporate, not lo-fi chill. All five below are free and commercially usable in a Reel. Mixkit tracks are found by opening the category page and searching the track name on it.

1. **"Piano Reflections" by Ahjay Stelino, Mixkit, 3:19.** Reflective, melancholic piano. Use for: the slow thinking moment, the "wait, look again" reframe. Mixkit Licence, no credit. Category page: https://mixkit.co/free-stock-music/discover/calm-piano/
2. **"Forest Mist Whispers" by Alejandro Magaña, Mixkit, 2:31.** Ambient, hopeful piano synth. Use for: opening curiosity, the "everyone thinks X" setup. Mixkit Licence, no credit. Category page: https://mixkit.co/free-stock-music/discover/calm-piano/
3. **"Discover" by Eugenio Mininni, Mixkit, 2:24.** Orchestral pop, hopeful piano strings. Use for: the payoff, the reveal, the end card. Mixkit Licence, no credit. Category page: https://mixkit.co/free-stock-music/discover/emocional/
4. **"Silent Descent" by Eugenio Mininni, Mixkit, 2:40.** Reflective, melancholic piano strings. Use for: tension before a reframe, the stakes before the answer. Mixkit Licence, no credit. Category page: https://mixkit.co/free-stock-music/discover/emocional/
5. **"Piano Motivation With Building Dynamics" by Alex Morgan, Free Music Archive, first track of the Gentle Piano Lullaby Sleep Mix (12:17).** Piano that builds. Use for: momentum, "here is how it actually works". CC BY 4.0, credit Alex Morgan in the caption or description. Link: https://freemusicarchive.org/music/alex-morgan/sad-emotional-piano-mixes-sleep-memories-reflection/gentle-piano-lullaby-sleep-mix/

SFX pick: whooshes and soft impacts from Mixkit SFX or Pixabay SFX, both free for commercial use with no credit. For one odd specific sound, filter Freesound by CC0. Do not buy a whoosh pack. Test `earshot` next: if it renders a clean whoosh from a text prompt, it becomes the default SFX source.

## 7. What not to do

- Never rip a trending song from TikTok or Instagram and bake it into the edit file. The licence dies the moment the video leaves that app.
- Never use MMAudio, AudioCraft, or Stable Audio output in a published @runbyved video until the licence is cleared. MMAudio checkpoints are CC-BY-NC, AudioCraft weights are CC-BY-NC, Stable Audio weights are under a gated community licence.
- Never generate music or SFX before the voice is clean.
- Never ship a video where music sits above the voice.
- Never set music to one flat low volume and call it mixed. Duck it, or leave it out.
- Never use a track without checking its licence tag first. On Freesound and FMA the licence changes track by track, and a CC BY-NC file in a monetised video is a copyright problem.
