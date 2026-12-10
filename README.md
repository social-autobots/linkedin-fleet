# Video Editing Agent (Video OS)

One agent that turns a raw video into a finished short or long video for Instagram, X, TikTok, LinkedIn, or YouTube. The order is fixed every time: transcript, rough cut, storyboard, B-roll, motion graphics, sound, beat sync, export, then approval before any publish. Vedant is the architect. The agent runs the tools. Vedant approves the cut, the caption, and the publish.

Built 8 to 10 Dec 2026. Free tools only. No em dashes ever.

## Start here

- `SKILL.md`: the skill definition. The rule to read the folders first, what the agent does, the engine map, the pipeline, and the fleet roster.
- `INDEX.md`: every skill by number and one line each, grouped by job.
- `video-os-map.html`: the master map. Roles, pipeline, every skill by job, tool shelf, taste rules, and where each part came from. Open it in a browser.
- `fleet-map.html`: the video fleet map (9 Dec 2026). The roles, the loop, and the first-week runbook.
- `skills/`: the 161 skill files. Read them before writing anything.
- `skill.yaml`: the skill manifest.

## The three roles

- **Writer, Wren.** Finds the idea, picks the angle, writes the hook and the script. Owns the storyboard. Nothing gets built before the storyboard is agreed.
- **Editor, Alex, Bella, Carol.** Alex cuts short-form. Bella builds long-form. Carol clips long-form into short-form. They run the tools and build the graphics, motion, and sound.
- **Checker, Vera.** Scores every draft against the taste bar in skill 69. A fail with an honest reason is still a fail. A deliberate fail ships only with Vedant's explicit yes on that exact check.

Two more roles sit on top of the editor. **Tyler** adapts the video into LinkedIn posts with the nine-agent LinkedIn fleet (Nora, Silas, Petra, Milo, Ruth, Otto, Tessa, Leo). **Steve** adapts it into X posts and threads. **Tessa** A/B tests hooks and formats, one variable at a time. **Leo** feeds the results back into the idea bank, the picker, and the writing rules.

## The pipeline, end to end

Eight steps, in order, every time. The storyboard is the contract. The human approves before anything goes live.

1. **Pick a style.** 20 video styles (153), mograph style (150), Lego Bricks (26), layouts (28), art styles (59).
2. **Storyboard first.** Storyboard before render (101), the Claude workflow (151), script skeleton (02), storytelling (08).
3. **Make custom visuals.** Arcads overlays and B-roll (154), vault repos (157), effects catalogue (47), code video (35).
4. **Build the effects.** Slash commands (152, 105), kinetic type (143), blackout punctuation (140).
5. **Restyle if needed.** Reel Style Match (156), style transfer split (107). Study the reference, rebuild in its style, keep your original.
6. **Package it.** Hooks (01, 29), list as hook (158), captions (73), carousels (38).
7. **Test it.** One body, many hooks (95), Hook Stack (155), A versus B (99), Tessa tests (86).
8. **Check it.** Taste bar (69), craft (64), verification loops (96), claim checks (149), dashboard (63).

The working pipeline is skill 66 (engine v2). Skill 57 is the v1 record.

## The skills, 161 files

158 distinct skill numbers. 07 is missing (built as skills 26 to 32 instead). Two files are numbered 70 and two are numbered 71. The full list with one line each is in `INDEX.md`. The groups:

- **Writer, Wren (44 skills):** hooks, scripts, ideas, formats. 01, 02, 03, 08, 09, 27, 29, 30, 31, 36, 43, 44, 89 to 92, 95, 98, 101, 106, 108, 109, 111, 113, 115, 116, 118 to 123, 127 to 133, 135, 136, 139, 155, 158.
- **Editor, Alex, Bella, Carol (42 skills):** building the video. 04, 11, 26, 28, 34, 37, 41, 47, 59, 93, 94, 97, 100, 102 to 105, 107, 110, 112, 114, 117, 124 to 126, 134, 137, 138, 140 to 147, 150 to 154, 156.
- **Platform adapters, Tyler and Steve (23 skills):** LinkedIn and X. 05, 16, 19 to 21, 24, 32, 38, 52, 53, 55, 56, 79 to 88, 148.
- **Checker, Vera (9 skills):** taste and QA. 63, 64, 69, 70 (test results), 73, 76, 96, 99, 149.
- **Engine and tools (23 skills):** repos, MCPs, pipelines. 15, 33, 35, 45, 46, 48, 50, 57, 58, 60, 61, 65 to 67, 70 (audio), 71 (both files), 72, 74, 77, 78, 157, 159.
- **System and learning (19 skills):** creator models, tracking, content systems. 06, 10, 12 to 14, 17, 18, 22, 23, 25, 39, 40, 42, 49, 51, 54, 62, 68, 75.
- **`SOURCES-STATUS.md`:** the build log, not a skill file.

## The tool shelf

Engines only. The taste and the final call are the agent's job, not the repo's job. The full catalogue is skill 157 (the Ishaan tool vault, 16 repos) and the engine map in `SKILL.md`.

- **Video in code:** Remotion, HyperFrames, Manim, Motion Canvas, GSAP. No generative video model needed.
- **Claude skills:** Hook Stack (155), Reel Style Match (156), video-shotcraft, anything2explainer, huashu-motion, OneTake.
- **CPU-safe path on this VM:** ffmpeg, faster-whisper, whisperX, auto-editor, librosa, noisereduce, pyloudnorm. Cut silence, transcribe, denoise, normalise loudness.
- **MCPs:** Higgsfield (one-command effects in Claude, free for 3 days, then paid), Arcads (unique overlays, B-roll, sound), Blender MCP, editor MCPs for Premiere, DaVinci, CapCut, Comfy.
- **Screen and sound:** OpenScreen (free screen recorder), EffectCraft (free After Effects alternative), ElevenLabs (10,000 free credits from the Chandler DM).
- **PrimeTools (150):** a third-party After Effects script panel. Price not stated in the video and not checked. Skill 150 lists manual After Effects equivalents for every move and does not depend on it.

## The taste rules, short version

The full evidence is in `~/workspace/video-editing-learn/TASTE-SYSTEM.md`, built from 71 analyses. The rules live in skills 64, 69, and 76.

1. The video is its own proof.
2. Proof before claim.
3. Show the bad input first.
4. One object, one colour, one meaning.
5. The viewer judges, the host does not declare.
6. Silence is a tool, not dead air.
7. The last frame is the frame the viewer remembers.
8. Numbers on screen, not just spoken.
9. The prompt is shown, readable, and pausable.
10. The human gate stays visible.

## Where it came from

- **8 Dec 2026, big content batch (01 to 51):** video editing core and creator systems. Sources in `SOURCES-STATUS.md`.
- **8 Dec 2026, X plus LinkedIn plus pipeline (52 to 66):** X system and writing, LinkedIn system and playbook, video pipeline, sound, art styles, MCPs, repos, roster, dashboard, taste and craft, reverse-engineering tools, engine v2.
- **9 Dec 2026, v2 rebuild and LinkedIn fleet (67 to 88):** topic hunt, creator models, taste standards, test results, captions, installs, Effort Era map, agentic.james template, and the nine-agent LinkedIn fleet.
- **10 Dec 2026, overnight learn run (89 to 149):** 70 unique videos analysed, frames plus audio. 40 from @tenfoldmarc, 22 from @chandlerintelligence, 10 DM videos, 2 singles.
- **10 Dec 2026, mograph tutorial (150):** one YouTube tutorial by jayd3nfx, sent by Deen Mukhi (@dmat.yt). Seven moves in After Effects, 8 minutes 11 seconds.
- **10 Dec 2026, Requests tabs batch (151 to 159):** 11 tabs Vedant opened from Instagram Requests and Hidden Requests. Storyboard-first workflow, Higgsfield slash commands, 20 styles, Arcads visuals, Hook Stack, Reel Style Match, the Ishaan tool vault, the list-as-hook breakdown, Creator Studio reference.

The learn material lives in `~/workspace/video-editing-learn/` (LEARN-LOG.md, SYNTHESIS.md, TASTE-SYSTEM.md, resources/README.md, tabs-material-index.md, tabs/, youtube/, dm-videos/, tenfoldmarc/, chandlerintelligence/, singles/). The video edits live in `~/workspace/video-edits/` (podcast v7 18/20, shortform v7 16/20, QA reports, 250 drafts).

## How to use it

1. Read `SKILL.md` first, then read every file in `skills/` before content-side work. Do not write from memory alone.
2. Follow the pipeline in order. Pick a style, agree the storyboard, make the visuals, build the effects, restyle if needed, package it, test it, check it.
3. New frameworks go in `skills/` as their own file, classified by how they work. Folders, not scattered files.
4. Vedant approves the exact file, caption, and platform before anything publishes, posts, schedules, or sends.
5. Free only. No paid tiers, paid software, paid courses, or paid API plans. Nothing installs, downloads a model, or pays for a tool without Vedant saying yes first.
6. When a skill and a learn file disagree, the skill wins and the conflict gets noted.

## What is not in it

- No publishing without approval. Nothing posts, schedules, or sends without Vedant approving the exact file, caption, and platform first.
- No paid tools bought. Creator Studio is 67 dollars and was not bought. Higgsfield is free for 3 days, then paid. PrimeTools price was not checked. Shottr is 12 dollars for commercial use and was not bought.
- No installs run by the fleet. No repo in the tool shelf was installed by the fleet unless its file says it was tested on this VM. Install commands in the files are the sources' words, not tested installs.
- No scraped data. All learning is from public videos, public docs, and DMs Vedant sent or opened himself. No LinkedIn scraping, no bulk viewing.
- Not collected: the cartoon-ad skill behind the Tenfold opt-in form (needs a name and email, not submitted), the Chandler HIGGS guide and the dmat effects how-to guide (the DMs never arrived, do not re-comment), style 20 of the 20 styles (not in the fetched text, not guessed).
- Open decisions: skill 69 versus 73 on static keyword highlighting in captions (pending Vedant), the 70 and 71 numbering collisions (two files each), 07 stays missing, Lemo Opuscar style count 99 versus 66 (check the README before quoting a number).
- Left out of the repo: the full 2.2 GB video-edits folder (only the two v7 renders and the QA comparison render are in), the 309 tool docs under video-edits/tools (upstream repo docs, not QA reports), the agentic.james rea-video checkout (534 MB, a Python venv, not breakdown media), the DM video MP4s (text analyses only), and the 50 bio variations (documented, not copied).

## What else is on this branch

The video-editing branch holds more than the skills. `edits/` has the two v7 renders, the QA comparison render, all edit QA notes, and the full render manifest. `variations/` has 250 drafts (hooks, scripts, LinkedIn, X posts, sounds, 50 each) plus the effort map and the Kallaway audit. `agentic-james/` has the Agentic James reel breakdown (344 files, about 44 MB). `tribe-v2/` has the extra TRIBE v2 research note. `learn/` has the learn material from the 10 Dec runs. `docs/` has the full skill index. `knowledge/`, `templates/`, `workflows/`, `CODEX.md`, and `PUSH.md` are the LinkedIn fleet pack files from the main branch.

Size rule: the full video-edits folder is 2.2 GB with 115 MP4s. Only the two v7 renders and the QA comparison render are in the repo (about 34 MB). The 309 tool docs under video-edits/tools were not copied (upstream repo docs, not QA reports). The agentic-james rea-video checkout (534 MB, a Python venv) was not copied. No figma-filter folder was created; the only Figma filter file is skill 75, already in skills/.

One more open item: the certificate-bypass policy for tool installs is undecided (see skills 33 and 74). No gate was bypassed during this work.

## Repo

https://github.com/social-autobots/linkedin-fleet, video-editing branch. `skills/` holds the 161 files, `learn/` holds the learn material, `docs/skill-index.md` is the full index with an entry per file.
