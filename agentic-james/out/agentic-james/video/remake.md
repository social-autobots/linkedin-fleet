---
videomd: 1
part: remake
tokens: 6340
---

## Remake plan

### Step by step

This is a talking head. Do the steps in this order; the detail for each is in the matching subsection below. 40% of the time is a motion-graphics explainer; its steps are included.

1. **Write the content**: write yours in the same 13 steps as the original (narrative line under “Content and structure”)
2. **Collect material**: the real material in the picture (live footage, UI screenshot, screen recording) needs the original files, listed under “What to prepare”; one reference image per recurring character to lock appearance across shots: James Goldbach
3. **Shoot**: phone held vertical, mostly close-up; light: backlit / background brighter than subject — the background (window, sky, bright wall) is brighter than the subject, which relies on bounce or exposure compensation, sit with your back to the window, with a bounce board / fill light at the camera to lift the face; grade: natural (close to the original colours) (setups under “Shoot”)
4. **Motion graphics**: have the agent make an editable first version and change the text and pictures on top of it rather than starting from scratch; the first version is only a start, where it differs from the original is under “Code build”
5. **Voice**: the original is human recording; record it yourself or use TTS; delivery per “Acting and emotion”
6. **Edit**: follow the order and lengths in the shot list; the original has 15 shots at 3.6s each
7. **Subtitles and styled text**: import `packaging/subtitles.srt` and replace the words; timing and style under “Packaging layer”
8. **Sound effects**: 57; place similar ones from a library at the times under “Sound”
9. **Put it together and compare**: hand the shots you made to the agent; it places them on the original timeline, keeps the original where yours are missing, and renders a side-by-side comparison with the original

**live action 8 shots → 1 scene, 4 camera setups; code render / screen capture 7 shots → 1 code project (7 parts)**

### Shooting scenes

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #1, #3, #5, #7, #9, #11, #13, #14 (32.47s on screen); light graph-paper grid canvas, face in blue selection box, clean, bright, editor-canvas feel
- Lighting: backlit / background brighter than subject, key light frame left, three-quarter front, warm (about 3000–4000K)
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #1, #7, #11, #13, 13.2s on screen, shoot about 21.2s
- Setup close-up · moving camera (gimbal / handheld pan) · static: shots #3, #5, 10.4s on screen, shoot about 14.4s
- Setup close-up · handheld · static: shots #9, 3.8s on screen, shoot about 5.8s
- Setup extreme close-up · handheld · push-in: shots #14, 5.07s on screen, shoot about 7.1s

### Code composition

Have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code as one project, optionally on an HTML video framework such as HyperFrames or Remotion: cuts, transitions and each shot's key frames from "Rhythm and key frames", layout, colours and elements from the scenes below. Text and UI are 100% controllable, changing copy is a data change.

- Part 1: shots #2 (3.6–6.7s)
- Part 2: shots #4 (9.3–13.6s)
- Part 3: shots #6 (21.3–27.9s)
- Part 4: shots #8 (31.1–32.8s)
- Part 5: shots #10 (36.6–39.7s)
- Part 6: shots #12 (43.3–44.7s)
- Part 7: shots #15 (52.7–54.4s)

Remake assets (all in the report folder; hand them over together with the data below to whoever writes the code, or to an LLM):
- `shots/shot_XXX_first.jpg` / `_last.jpg`: first / last frame of each shot at full size, for layout, type size and margins
- `shots/shot_XXX_strip.jpg`: key frames about every 0.5 s, to follow the animation
- `shots/shot_XXX_elements.jpg` and `_el_NN.jpg` / `_st_NN.jpg` / `_ly_NN.jpg`: full-size crop of every element once settled, numbered as in the motion timeline; redraw shapes from them, cut out icons, logos and illustrations that cannot be redrawn
- `packaging/overlays.ass`, `packaging/timeline.json`: timing, position and colour of the text

How to build the pictures (by the measured picture type):
- vector shapes: SVG shapes + interpolate() / spring() keyframes, positions and timing measured from the frame
- kinetic type: Word-by-word spring() entrances (offset + scale + opacity), highlight boxes on key words; match font, size and leading from the frame
- line art / dots: SVG paths drawn on with stroke-dashoffset, or Canvas flow lines from a noise field / dots placed on a target shape; match stroke width, colour and density from the frame

| Shot | Time | Build | Picture | Camera | Colours | On-screen text |
|---|---|---|---|---|---|---|
| #2 | 3.6–6.7s | vector shapes | Two phone mockups side by side showing reels labelled 'Already good' with 2.1M views, an arrow pointing to 'Your video'; caption words highlight below as spoken. | static frame, elements move inside it | ground #e3e6e1 · #f8fbfa #caccc3 #101415 #1d91f7 · drawn #121314 #1b8df4 #a4aaa9 | step / reels / top this week / saved reels |
| #4 | 9.3–13.6s | kinetic type | Step 2: a dark Claude Code terminal fills the frame; caption 'open up a Claude Code session, use Opus 5.5, the better model'. | static | ground #e4e6df · #020608 #121617 #d0d3ce #2b2e31 · drawn #050607 #161717 | (or anything newer) / video-edit-zsh / $ claude / claude / Claude Code / Message Claude.. |
| #6 | 21.3–27.9s | line art / dots | Step 3: the prompt.txt document full screen; the 4 numbered instructions with a blue highlight sweeping down them in sync with the voiceover; huge caption words echo each line below. | static | ground #e2e5e0 · #fafcfc #ced1cc #2395f6 #86c5f3 · drawn #aaaca7 #148af5 #252823 #64adea | prompt.txt / Please edit / the raw video footage in the. / Please edit the raw video. / footage in the / Please edit the raw video footage. |
| #8 | 31.1–32.8s | line art / dots | The prompt.txt document again; 'please sample, view and critique' with the blue highlight moving down the list. | static frame, elements move inside it | ground #e2e5e0 · #fafcfc #ccd0cd #9ca09d #787c7a · drawn #a9adab #242622 #2490f2 #676966 | video is perfect. / prompt.txt / Please edit the raw video footage in the. / Please edit the raw video footage in the / exact style as the video provided in the |
| #10 | 36.6–39.7s | line art / dots | The prompt.txt document again; 'please hill climb the visual and audio aspects of this video'. | static | ground #e2e5e0 · #fafcfc #cdd1ce #818583 #a6aba8 · drawn #a8abaa #252725 #2591f3 #636563 | prompt.txt / Please edit the raw video footage in the / Please edit the raw video footage in the. / exact style as the video provided in the |
| #12 | 43.3–44.7s | kinetic type | Blue transcript lines fill the frame; 'please just try this once' with 'once' white on blue. | push in 1%/s | ground #e2e5e0 · #f7fdfb #178ff6 #82c4f2 #53aaf3 · drawn #148af6 #4899e2 #171918 | prompt.txt / Please edit the raw video footage in the / Claude Code / exact style as the video provided in the |
| #15 | 52.7–54.4s | kinetic type | End card: 'comment VIDEO and I'll send you the prompt' with a down arrow, on the light grid background. | static | ground #dfe2db · #008cf7 #a2cce9 #fafcfc #aeb1ac · drawn #1089f7 #141410 | comment / VIDEO / and I'll send you the prompt |

**Picture scenes** (a new scene whenever what is drawn moves or changes shape as a whole inside a shot. `frames/` holds first / middle / last full-size frames per scene, `scene_XX_layer.png` the drawn layer of the middle frame (background and text removed, alpha by how strongly it stands out), `frames/points/scene_XX.json` samples of that layer, one `x y r g b a` per row with x, y in 0–1. Place particles, trace lines or redraw shapes from these instead of guessing from a description. `track` in `frames/scenes.json` follows the layer's centre and spread over time)

| Scene | Shot | Time | Ground | Background glow | Drawn colours | Pieces | Area (x0 y0 x1 y1) | Motion |
|---|---|---|---|---|---|---|---|---|
| scene_01 | #2 | 3.6–5.1s | #e2e6dd | #545d5e, centre (0.28, 0.32), radius 0.14 | #111514 #aeafa2 | 173 | 0.06 0.23 0.95 0.76 | near still |
| scene_02 | #2 | 5.1–6.7s | #e2e5dc | #4e5758, centre (0.49, 0.32), radius 0.20 | #111513 #2291eb #a6afab | 158 | 0.10 0.23 0.84 0.76 | morphs in from the last scene |
| scene_03 | #4 | 9.3–13.6s | #e2e6dc | #050908, centre (0.50, 0.39), radius 0.52 | #060a08 #2f9aea | 53 | 0.03 0.15 0.95 0.77 | near still |
| scene_04 | #6 | 21.3–23.6s | #e2e6dc | #c9cfc6, centre (0.50, 0.49), radius 0.47 | #a4a99f #b8bdb6 | 292 | 0.02 0.13 0.98 0.78 | near still |
| scene_05 | #6 | 23.6–27.9s | #e1e6db | #c7ccc4, centre (0.54, 0.52), radius 0.45 | #a8aca4 #20251e #2794ec | 370 | 0.04 0.17 0.97 0.77 | morphs in from the last scene |
| scene_06 | #8 | 31.1–32.8s | #e2e6dc | #cfd4cb, centre (0.53, 0.55), radius 0.41 | #abb1a9 #2a2f29 #2893eb | 292 | 0.02 0.13 0.98 0.73 | zoom in 1%/s |
| scene_07 | #10 | 36.6–39.7s | #e2e6dc | #cad0c7, centre (0.56, 0.65), radius 0.26 | #1f251d #a5aba3 #2793eb | 310 | 0.02 0.14 0.97 0.77 | near still |
| scene_08 | #15 | 52.7–54.4s | #e3e5da | #88afc7, centre (0.49, 0.46), radius 0.33 | #1992f0 #161912 | 215 | 0.15 0.32 0.84 0.73 | near still |

Per-shot motion timeline (measured: positions in % of frame width / height, colours sampled once the element settles; read together with the key-frame strip)

**Motion #2 3.6–6.7s · 5 events**

- Ground #e3e6e1; other main colours #f8fbfa #caccc3 #101415 #1d91f7; drawn layer #121314 #1b8df4 #a4aaa9
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 7%–93%, y 19%–65% · #fcfdfb · text “Already good. / Already good / Your video.” · [crop](shots/shot_002_st_01.jpg)
- S2. never moves: vertical line · x 7%–9%, y 20%–54% · #fcfdfb · [crop](shots/shot_002_st_02.jpg)
- S3. never moves: shape / text block · x 18%–40%, y 29%–36% · #111113 · [crop](shots/shot_002_st_03.jpg)
- S4. never moves: shape / text block · x 18%–27%, y 42%–49% · #c9c7b9 · [crop](shots/shot_002_st_04.jpg)
- S5. never moves: shape / text block · x 29%–40%, y 42%–49% · #cbc6b9 · text “step” · [crop](shots/shot_002_st_05.jpg)
- S6. never moves: shape / text block · x 27%–31%, y 45%–48% · #a5a093 · [crop](shots/shot_002_st_06.jpg)
- S7. never moves: shape / text block · x 22%–36%, y 50%–51% · #a5a093 · [crop](shots/shot_002_st_07.jpg)
- [crop L1](shots/shot_002_ly_01.jpg) [crop L2](shots/shot_002_ly_02.jpg) · Continuous layer: 8% of the frame moves through the whole shot (x 2%–98%, y 15%–78%), e.g. drifting gradients, particle flow, breathing glow
1. 3.63–3.70s · middle (x 2%–98%, y 14%–65%) · changes, instant · #f0f0eb · text “reels / top this week / Already good. / Already good” · [crop](shots/shot_002_el_01.jpg)
2. 4.50–4.70s · middle left (x 7%–49%, y 18%–56%) · changes, moves upward, ease-out · #b5cbea · text “reels / top this week / Already good. / Already good” · [crop](shots/shot_002_el_02.jpg)
3. 5.17–6.57s · middle (x 9%–87%, y 21%–62%) · changes, moves leftward, ease-out · #a6c3b9 · text “Already good. / Already good / Your video.” · [crop](shots/shot_002_el_03.jpg)
4. 6.17–6.23s · bottom (x 18%–56%, y 71%–79%) · changes, instant · #3e92f9 · text “the secret is / you get Claude / to copy” · [crop](shots/shot_002_el_04.jpg)
5. 6.43–6.50s · bottom (x 53%–80%, y 71%–79%) · appears, instant · #388df8 · [crop](shots/shot_002_el_05.jpg)

**Motion #4 9.3–13.6s · 5 events**

- Ground #e4e6df; other main colours #020608 #121617 #d0d3ce #2b2e31; drawn layer #050607 #161717
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: horizontal line · x 13%–40%, y 16%–17% · #141416 · text “Message Claude..” · [crop](shots/shot_004_st_01.jpg)
- S2. never moves: horizontal line · x 60%–93%, y 16%–17% · #141416 · [crop](shots/shot_004_st_02.jpg)
- S3. never moves: shape / text block · x 7%–93%, y 20%–61% · #050507 · text “$ claude / claude / Claude Code v2.1” · [crop](shots/shot_004_st_03.jpg)
- S4. never moves: shape / text block · x 16%–20%, y 25%–26% · #060608 · [crop](shots/shot_004_st_04.jpg)
- S5. never moves: shape / text block · x 36%–69%, y 25%–32% · #050507 · [crop](shots/shot_004_st_05.jpg)
- S6. never moves: shape / text block · x 20%–33%, y 26%–30% · #060608 · text “Claude Code v2.1 / ~/video-edit / CLaude Code v2.1” · [crop](shots/shot_004_st_06.jpg)
- S7. never moves: shape / text block · x 9%–13%, y 29%–30% · #050507 · [crop](shots/shot_004_st_07.jpg)
- S8. never moves: shape / text block · x 9%–18%, y 31%–32% · #060608 · [crop](shots/shot_004_st_08.jpg)
- [crop L1](shots/shot_004_ly_01.jpg) [crop L2](shots/shot_004_ly_02.jpg) · Continuous layer: 9% of the frame moves through the whole shot (x 2%–98%, y 15%–79%), e.g. drifting gradients, particle flow, breathing glow
1. 9.37–9.90s · middle (x 2%–98%, y 14%–63%) · changes, unfolds downward (draw-on / grow / wipe), instant · #080808 · text “video-edit-zsh / $ claude / claude” · [crop](shots/shot_004_el_01.jpg)
2. 10.30–11.23s · bottom left (x 7%–29%, y 72%–79%) · appears, ease-in-out · #3a3a36 · text “Claude / to” · [crop](shots/shot_004_el_02.jpg)
3. 11.17–11.43s · middle (x 2%–71%, y 16%–60%) · changes, moves upward, ease-in · #233b3f · text “video-edit-zsh / $ claude / claude” · [crop](shots/shot_004_el_03.jpg)
4. 12.63–13.50s · middle (x 0%–98%, y 20%–60%) · changes, moves downward, ease-in-out · #26333b · text “$ claude / claude / Claude Code v2.1” · [crop](shots/shot_004_el_04.jpg)
5. 13.30–13.37s · bottom right (x 67%–78%, y 72%–78%) · appears, instant · #3e3e3b · text “5.5” · [crop](shots/shot_004_el_05.jpg)

**Motion #6 21.3–27.9s · 2 events**

- Ground #e2e5e0; other main colours #fafcfc #ced1cc #2395f6 #86c5f3; drawn layer #aaaca7 #148af5 #252823 #64adea
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 4%–93%, y 16%–71% · #fcfdfb · text “Please edit / the raw video footage in the. / exact style as the video provided in the” · [crop](shots/shot_006_st_01.jpg)
- S2. never moves: shape / text block · x 22%–93%, y 16%–26% · #fcfdfb · text “Please edit / the raw video footage in the. / exact style as the video provided in the” · [crop](shots/shot_006_st_02.jpg)
- S3. never moves: shape / text block · x 20%–24%, y 46%–47% · #fcfdfb · [crop](shots/shot_006_st_03.jpg)
- [crop L1](shots/shot_006_ly_01.jpg) [crop L2](shots/shot_006_ly_02.jpg) · Continuous layer: 17% of the frame moves through the whole shot (x 2%–91%, y 12%–78%), e.g. drifting gradients, particle flow, breathing glow
1. 25.27–27.80s · middle (x 7%–93%, y 18%–73%) · changes, moves upward, ease-in-out · #d0d8ef · text “Please edit / the raw video footage in the. / exact style as the video provided in the” · [crop](shots/shot_006_el_01.jpg)
2. 27.27–27.33s · bottom (x 31%–67%, y 71%–74%) · disappears, instant · #0e89f9 · text “please edit / raw video / raw video footage” · [crop](shots/shot_006_el_02.jpg)

**Motion #8 31.1–32.8s · 6 events**

- Ground #e2e5e0; other main colours #fafcfc #ccd0cd #9ca09d #787c7a; drawn layer #a9adab #242622 #2490f2 #676966
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 4%–93%, y 16%–70% · #fcfdfb · text “Please edit the raw video footage in the. / exact style as the video provided in the / link.” · [crop](shots/shot_008_st_01.jpg)
- S2. never moves: shape / text block · x 18%–93%, y 16%–29% · #fcfdfb · text “Please edit the raw video footage in the. / exact style as the video provided in the / link.” · [crop](shots/shot_008_st_02.jpg)
- [crop L1](shots/shot_008_ly_01.jpg) [crop L2](shots/shot_008_ly_02.jpg) · Continuous layer: 29% of the frame moves through the whole shot (x 2%–98%, y 12%–78%), e.g. drifting gradients, particle flow, breathing glow
1. 31.13–31.20s · top (x 13%–87%, y 22%–24%) · disappears, instant · #9d9e9c · text “exact style as the video provided in the / link.” · [crop](shots/shot_008_el_01.jpg)
2. 32.20–32.67s · top (x 13%–93%, y 16%–30%) · changes, moves rightward, ease-in-out · #a7a8a7 · text “Please edit the raw video footage in the. / exact style as the video provided in the / link.” · [crop](shots/shot_008_el_02.jpg)
3. 32.40–32.73s · middle (x 16%–87%, y 32%–34%) · appears, ease-in-out · #abacaa · text “please make sure that the transcript of / the video is audibly and conceptually. / the video is audibly and conceptually” · [crop](shots/shot_008_el_03.jpg)
4. 32.47–32.67s · middle left (x 13%–44%, y 66%–67%) · appears, slides rightward, ease-in-out · #c2c3c1 · text “video is perfect.” · [crop](shots/shot_008_el_04.jpg)
5. 32.60–32.80s · middle (x 13%–71%, y 46%–47%) · appears, slides leftward, ease-in-out · #d1d2ce · text “density of frames from any key. / moments where there's editing in the / density of frames from any key” · [crop](shots/shot_008_el_05.jpg)
6. 32.60–32.80s · middle (x 13%–62%, y 60%–61%) · appears, slides leftward, linear · #c3c4c1 · text “aspects of this video through multiple / iterations until you verify that the entire” · [crop](shots/shot_008_el_06.jpg)

**Motion #10 36.6–39.7s · 4 events**

- Ground #e2e5e0; other main colours #fafcfc #cdd1ce #818583 #a6aba8; drawn layer #a8abaa #252725 #2591f3 #636563
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- S1. never moves: shape / text block · x 4%–93%, y 16%–71% · #fcfdfb · text “Please edit the raw video footage in the / exact style as the video provided in the / link.” · [crop](shots/shot_010_st_01.jpg)
- S2. never moves: shape / text block · x 18%–93%, y 16%–29% · #fcfdfb · text “Please edit the raw video footage in the / exact style as the video provided in the / link.” · [crop](shots/shot_010_st_02.jpg)
- [crop L1](shots/shot_010_ly_01.jpg) [crop L2](shots/shot_010_ly_02.jpg) · Continuous layer: 23% of the frame moves through the whole shot (x 2%–98%, y 12%–78%), e.g. drifting gradients, particle flow, breathing glow
1. 37.10–37.30s · bottom (x 44%–87%, y 72%–75%) · disappears, moves leftward, ease-in-out · #69a8f8 · text “hill / climb / audio aspects” · [crop](shots/shot_010_el_01.jpg)
2. 38.97–39.70s · middle (x 13%–93%, y 16%–64%) · changes, moves rightward, ease-in-out · #9fadcf · text “Please edit the raw video footage in the / exact style as the video provided in the / link.” · [crop](shots/shot_010_el_02.jpg)
3. 39.03–39.70s · middle (x 13%–71%, y 46%–47%) · appears, slides leftward, ease-in-out · #939492 · text “density of frames from any key. / moments where there's editing in the / density of frames from any key” · [crop](shots/shot_010_el_03.jpg)
4. 39.10–39.70s · middle (x 13%–87%, y 60%–68%) · changes, moves rightward, linear · #d1d8e9 · text “aspects of this video through multiple / iterations until you verify that the entire / video is perfect..” · [crop](shots/shot_010_el_04.jpg)

**Motion #12 43.3–44.7s · 3 events**

- Ground #e2e5e0; other main colours #f7fdfb #178ff6 #82c4f2 #53aaf3; drawn layer #148af6 #4899e2 #171918
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

- [crop L1](shots/shot_012_ly_01.jpg) [crop L2](shots/shot_012_ly_02.jpg) · Continuous layer: 40% of the frame moves through the whole shot (x 0%–98%, y 12%–79%), e.g. drifting gradients, particle flow, breathing glow
1. 43.73–44.60s · middle (x 22%–93%, y 16%–65%) · changes, moves downward, ease-in · #449efb · text “Please edit the raw video footage in the / exact style as the video provided in the / To validate that your outputs are perfect,” · [crop](shots/shot_012_el_01.jpg)
2. 44.07–44.60s · middle right (x 56%–87%, y 36%–37%) · appears, linear · #389cf8 · [crop](shots/shot_012_el_02.jpg)
3. 44.20–44.60s · middle (x 27%–87%, y 50%–51%) · appears, slides leftward, linear · #278deb · text “moments where there's editing in the” · [crop](shots/shot_012_el_03.jpg)

**Motion #15 52.7–54.4s · 2 events**

- Ground #dfe2db; other main colours #008cf7 #a2cce9 #fafcfc #aeb1ac; drawn layer #1089f7 #141410
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

1. 52.77–52.83s · middle (x 20%–78%, y 29%–40%) · appears, instant · #3a6662 · text “comment” · [crop](shots/shot_015_el_01.jpg)
2. 52.77–53.10s · middle (x 9%–89%, y 39%–61%) · changes, moves downward, linear · #dadfdc · text “VIDEO / and I'll send you the prompt” · [crop](shots/shot_015_el_02.jpg)

### Real material in the picture (the original files are needed)

13 shots, 48.43s (89%) contain real material (screen recordings, screenshots, photos, embedded video); a model cannot stand in for them:

- **live footage** (whole frame): shots #1, #3, #5, #7, #9, #11, #13, #14, 32.5s in all
- **UI screenshot** (part of the frame): shots #2, #12, 4.5s in all
- **UI screenshot** (part of the frame x0% y0% w100% h74%): shots #6, #8, #10, 11.4s in all
- **screen recording** (part of the frame x0% y0% w100% h74%): shots #12, 1.4s in all

### Acting and emotion

In a prompt, describe the visible expression and movement rather than words like “happy” or “sad”, and keep it smaller rather than bigger (strong emotion words tend to give mask faces and forced smiles); get the expression right in the first frame; for shots with lines, make the voice with its delivery first and let the picture act to it. For generated shots the Face and Movement below are already in the generation-unit prompts.

| Shot | Who | Emotion (strength) | Face | Movement / change | Delivery | How to get it |
|---|---|---|---|---|---|---|
| #1 | James Goldbach | energetic and confid (strong) ★key | direct to camera, fast speech, expressive eyebrows and smile | head and shoulders, selfie framing | fast energetic male voiceover, single speaker | actor plays it |
| #3 | James Goldbach | energetic and confid (strong) ★key | direct to camera, fast speech, expressive eyebrows and smile | head and shoulders, selfie framing | fast energetic male voiceover, single speaker | actor plays it |
| #5 | James Goldbach | energetic and confid (strong) ★key | direct to camera, fast speech, expressive eyebrows and smile | head and shoulders, selfie framing | fast energetic male voiceover, single speaker | actor plays it |
| #7 | James Goldbach | energetic and confid (strong) ★key | direct to camera, fast speech, expressive eyebrows and smile | head and shoulders, selfie framing | fast energetic male voiceover, single speaker | actor plays it |
| #9 | James Goldbach | energetic and confid (strong) ★key | direct to camera, fast speech, expressive eyebrows and smile | head and shoulders, selfie framing | fast energetic male voiceover, single speaker | actor plays it |
| #11 | James Goldbach | energetic and confid (strong) ★key | direct to camera, fast speech, expressive eyebrows and smile | head and shoulders, selfie framing | fast energetic male voiceover, single speaker | actor plays it |
| #13 | James Goldbach | energetic and confid (strong) ★key | direct to camera, fast speech, expressive eyebrows and smile | head and shoulders, selfie framing | fast energetic male voiceover, single speaker | actor plays it |
| #14 | James Goldbach | energetic and confid (strong) ★key | direct to camera, fast speech, expressive eyebrows and smile | head and shoulders, selfie framing | fast energetic male voiceover, single speaker | actor plays it |

- **actor plays it**: Filmed: hand the face, movement and delivery to the actor as direction, and rehearse the pauses and tone against the original once
