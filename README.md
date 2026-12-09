# Video-editing branch (staging)

What is on this branch, where each part came from, and what was left out.

## Contents

- `skills/` (90 files): every skill file from `~/workspace/custom-skills/video-editing-agent/skills/`, copied as is, no renames. Numbered skills 01 to 88 plus `SOURCES-STATUS.md`. Verified count on disk: 90.
- `fleet-map.html`: the video fleet map from `~/workspace/custom-skills/video-editing-agent/`, copied as is.
- `edits/`: the two v7 renders, the QA comparison render, all edit QA notes, and the full render manifest.
  - `edits/podcast-clip/v7.mp4` and `edits/shortform-edit/v7.mp4`
  - `edits/podcast-clip/qa-side-by-side.mp4` (v4 next to v2 next to the Jack Gordon reference)
  - All `.md` notes from `podcast-clip/` and `shortform-edit/` (READMEs per version plus the QA report)
  - `edits/tools/INSTALL-LOG.md`, the install log for the edit tools
  - `edits/manifest.md`, every MP4 under `~/workspace/video-edits/` with size, score where recorded, and in-branch status
- `variations/` (7 files): all draft files from `~/workspace/runbyved-reference/variations/`: `hooks.md`, `scripts.md`, `linkedin.md`, `x-posts.md`, `sounds.md`, plus `effort-map.md` and `kallaway-audit.md`. The five draft files hold 50 entries each, 250 drafts. The QA report counts 300 drafts because it also counts 50 bio variations, which live in `~/workspace/runbyved-reference/bio-variations.md` and were not copied here.
- `agentic-james/` (344 files): the Agentic James reel breakdown from `~/workspace/reverse-engineering/agentic-james-video-reel/`. Text and breakdown files (`VIDEO.md`, `breakdown.md`, `template.md`, `style.json`, `map.html`, `report.html`), plus `frames/`, `out/`, and `source.mp4`. Total about 44 MB, under the 50 MB limit for this folder.
- `tribe-v2/`: `TRIBE-V2-RESEARCH.md` from `~/workspace/runbyved-reference/reverse-engineering/`, the extra TRIBE v2 research note. The main TRIBE v2 record is skill `71-tribe-v2-evaluation.md` in `skills/`.

## Size rule and what was left out

The full `video-edits` folder is 2.2 GB with 115 MP4s. Only the two v7 renders and the QA comparison render were copied (about 34 MB). The other 112 MP4s were left out and are listed in `edits/manifest.md` with their sizes. Source footage (`source.mp4` files) was also left out.

The `tools/` subtree under `video-edits` holds 309 `.md` files that are documentation inside cloned third party repos (autoclip, ffmpeg-skill, rea-video, Capite, auto-caption). They are upstream repo docs, not QA reports for the edits, so they were not copied. Only `tools/INSTALL-LOG.md` was copied.

The agentic-james folder excludes `rea-video/` (about 534 MB). It is a tool checkout containing a Python virtual environment, not breakdown media, and it would push the folder over the 50 MB limit.

No `figma-filter/` folder was created. A search of the workspace found no Figma filter file other than skill `75-figma-filtered.md`, which is already in `skills/`.

## Known issues in the skills as copied

- Skill number 07 is missing. There is no `07-*.md` file.
- Two files are numbered 70: `70-agent-test-results.md` and `70-audio-sound-captions.md`.
- Two files are numbered 71: `71-editor-mcps-tested.md` and `71-tribe-v2-evaluation.md`.
- Nothing was renamed. The collisions stay as they are on disk until Vedant decides the numbering.

## Open items

- 70/71 numbering collision: two files share number 70 and two share number 71. Needs a renumber decision.
- Skill 69 vs skill 73 keyword highlighting conflict: skill 69 check 10 requires keyword highlighting inside caption lines. Skill 73 retires static keyword highlighting from caption lines and keeps it only in title cards, pops, and lower thirds, re-reading check 10 as the current spoken word turning yellow. Skill 73 records the change honestly and says restoring static keywords in captions is Vedant's call.
- Certificate-bypass policy undecided: install-time SSL and certificate handling for tool installs (see skill 33 and skill 74) has no agreed policy. No gate was bypassed during this work.
