# How this video was made: source.mp4

**In one line**: A creator shows his exact workflow for editing a video with Claude Code: find a good reel, paste the link, give Claude a 4-step prompt, verify the output against the transcript, hill-climb the quality
**How it was made**: Mixed production: live action 60% + code / template render 40%

- 0:54 · vertical 9:16 · 15 shots, 3.6s each on average
- Confidence 64%, based on: tool measurements + Muse reviewed 15 shots
- ⚠️ 6 points are uncertain, see “Open questions”

![storyboard](storyboard.jpg)

# Part one · Breakdown: how this video is built

## What makes it work

- **The hook**: First 3 seconds: a black card counts the hours you waste editing (7h up to 14h), then a huge 'Oh' with the line 'no creator will tell you the secret to editing with Claude'.
- Karaoke captions: the spoken word is huge white bold with the next word grey beneath, so the eye reads ahead, in every shot.
- Everything lives in a blue selection box with white handles and a cursor, so the whole reel feels like editing inside a canvas.
- The 4-step prompt is shown as a real text file with a blue highlight sweeping down it in sync with the voiceover (21s to 28s).
- Proof beat: an 'Edit quality' card counts 58 to 100 with a rising blue bar chart (40s to 43s).

## Production pipeline at a glance

| Stage | What this video uses | Remake approach |
|---|---|---|
| **Base picture** | live action 8 shots (60%), code / template render 7 shots (40%); includes real material in 13 shots (89%) | filmed in 1 scene; screen recording / motion graphics in code |
| **Packaging** | 17 subtitle lines (middle/top, up to 2 rows): white text, keywords highlighted in grey, line height 1.7%; entrance: hard in×7, slide in×2, scale pop×1, type-on×1, fade in×1; keywords change colour as they are spoken; styled text ×2 (blue fill, multi-colour / gradient): "instagram.com/", "ree"; text label ×67 (1 of them follow an object): "Oh", "3h", "7h", "Oh", "creator", "no" …; Possible SFX hits (unconfirmed signal candidates) on: text label in ×31, subtitle in ×3, styled text in ×1; Placed by spoken line ×3 (with new wording they follow the line, not the old second): text label "transcript" → 0.0s into "transcript check", on "transcript", styled text "instagram.com/" → 4.5s into "Claude Code", styled text "ree" → 5.5s into "Claude Code" | export `packaging/subtitles.srt` for timeline alignment |
| **Sound** | voice（human recording）, 57 sound effects | voice: record it yourself; effects: add from a library at the listed times |

## Content and structure

- The narrative line below comes from reading each shot; the lines were not transcribed separately, subtitle text is under “Packaging layer”

**Narrative line**

Keep this line in a remake: same order, same job at each step, with the point refilled from your own cases, numbers and material, so it is more than a change of subject.

| Time | Shots | Job | What it says |
|---|---|---|---|
| 0.0–3.6s | #1 | grab attention | The hook promises a secret no creator will tell you, with the hours-wasted counter as the pain. |
| 3.6–6.7s | #2 | — | Proof that the method starts from reels that are already good. |
| 6.7–9.3s | #3 | — | Step 1 of the workflow: find a video whose style you like. |
| 9.3–13.6s | #4 | — | Step 2: open Claude Code with the best model. |
| 13.6–21.3s | #5 | add information | The one-line action: drop the reel link into Claude chat. |
| 21.3–27.9s | #6 | — | Step 3: the exact 4-step prompt, shown as a real file so the viewer can copy it. |
| 27.9–31.1s | #7 | — | Verification step: the transcript check proves the edit matches the script. |
| 31.1–39.7s | #8–#10 | add information | The prompt continues: sample the style, view and critique the output. → Why the prompt works: it samples a high density of frames from the big moments. → The last prompt step: hill climb the visual and audio aspects. |
| 39.7–43.3s | #11 | — | The payoff proof: edit quality climbs to 100 because you verify it yourself. |
| 43.3–44.7s | #12 | deliver the conclusion | The dare: just try this once. |
| 44.7–47.6s | #13 | add information | The loop: supply the inputs and the prompt, let it run. |
| 47.6–52.7s | #14 | — | The CTA: comment VIDEO to get the prompt in writing. |
| 52.7–54.4s | #15 | — | End card repeats the CTA so the loop closes on the hook. |

## Shot list

| # | Frame | Time | What it says | Picture | Camera | Made with |
|---|---|---|---|---|---|---|
| 1 | ![#1](shots/shot_001_first.jpg) | 0:00.0 · 3.6s | grab attention: The hook promises a secret no creator will t… | Hook: title card 'The secret to editing with Claude' above a… | static (subject moves) | live action |
| 2 | ![#2](shots/shot_002_first.jpg) | 0:03.6 · 3.1s | Proof that the method starts from reels that are already goo… | Two phone mockups side by side showing reels labelled 'Alrea… | smooth move | code / template render |
| 3 | ![#3](shots/shot_003_first.jpg) | 0:06.7 · 2.6s | Step 1 of the workflow: find a video whose style you like. | Face in the blue selection box under a 'saved reels' window;… | smooth move | live action |
| 4 | ![#4](shots/shot_004_first.jpg) | 0:09.3 · 4.3s | Step 2: open Claude Code with the best model. | Step 2: a dark Claude Code terminal fills the frame; caption… | static | code / template render |
| 5 | ![#5](shots/shot_005_first.jpg) | 0:13.6 · 7.8s | add information: The one-line action: drop the reel link int… | Face in the selection box under a chat window; 'literally ju… | smooth move | live action |
| 6 | ![#6](shots/shot_006_first.jpg) | 0:21.3 · 6.6s | Step 3: the exact 4-step prompt, shown as a real file so the… | Step 3: the prompt.txt document full screen; the 4 numbered … | static | code / template render |
| 7 | ![#7](shots/shot_007_first.jpg) | 0:27.9 · 3.2s | Verification step: the transcript check proves the edit matc… | Face in the selection box under a 'transcript check' window … | static | live action |
| 8 | ![#8](shots/shot_008_first.jpg) | 0:31.1 · 1.8s | add information: The prompt continues: sample the style, vie… | The prompt.txt document again; 'please sample, view and crit… | smooth move | code / template render |
| 9 | ![#9](shots/shot_009_first.jpg) | 0:32.8 · 3.8s | add information: Why the prompt works: it samples a high den… | Face in the selection box under a grid of phone frames; 'a h… | handheld shake | live action |
| 10 | ![#10](shots/shot_010_first.jpg) | 0:36.6 · 3.1s | add information: The last prompt step: hill climb the visual… | The prompt.txt document again; 'please hill climb the visual… | static | code / template render |
| 11 | ![#11](shots/shot_011_first.jpg) | 0:39.7 · 3.5s | The payoff proof: edit quality climbs to 100 because you ver… | Face in the selection box under a black 'Edit quality' card;… | static | live action |
| 12 | ![#12](shots/shot_012_first.jpg) | 0:43.3 · 1.4s | deliver the conclusion: The dare: just try this once. | Blue transcript lines fill the frame; 'please just try this … | smooth move | code / template render |
| 13 | ![#13](shots/shot_013_first.jpg) | 0:44.7 · 2.9s | add information: The loop: supply the inputs and the prompt,… | Face in the selection box with a hand raised, under a row of… | static (subject moves) | live action |
| 14 | ![#14](shots/shot_014_first.jpg) | 0:47.6 · 5.1s | The CTA: comment VIDEO to get the prompt in writing. | Full-screen face close-up, handheld; 'send this video to Cla… | handheld shake | live action |
| 15 | ![#15](shots/shot_015_first.jpg) | 0:52.7 · 1.7s | End card repeats the CTA so the loop closes on the hook. | End card: 'comment VIDEO and I'll send you the prompt' with … | static | code / template render |

## Cast, scenes and props

- **Visual style**: Light graph-paper grid canvas; heavy black sans-serif type; white-on-blue highlight bars; black rounded stat cards; blue selection boxes with white handles and a cursor; macOS-style windows.

| Id | Name | Kind | Look | Role | Voice | Shots |
|---|---|---|---|---|---|---|
| A | James Goldbach | other | young man, dark styled hair, dark shirt, selfie close-up | host and narrator | fast energetic male voiceover | #1, #3, #5, #7, #9, #11, #13, #14 |

- Character consistency: James Goldbach appear across multiple shots; lock an anchor image first and feed it as reference in later shots

**Scenes**

| Scene | Where | When | Set / light | Shots |
|---|---|---|---|---|
| S1 | light graph-paper grid canvas, face in blue selection box | throughout | clean, bright, editor-canvas feel | #1, #3, #5, #7, #9, #11, #13, #14 |
| S2 | screen content full frame: terminal, prompt.txt, phone mockups, transcript | steps and proof | real UI, dark terminal, white documents | #2, #4, #6, #8, #10, #12 |
| S3 | comment VIDEO end card | last 1.7s | static graphic card | #15 |

**Props / products / logos**

- blue selection box with white handles + cursor (shots #1, #3, #5, #7, #9, #11, #13, #14): frames the face in every talking-head shot
- black rounded stat cards (shots #1, #11): hours counter (7h-14h) and Edit quality 58-100 with bar chart
- macOS-style windows (shots #3–#8, #10): transcript check with waveform, prompt.txt, chat window, saved reels
- white-on-blue highlight bars (shots #1–#14): key phrases highlighted as they are spoken

## Camera and lighting

- Framing: shot size close-up 84%, extreme close-up 16%; subject is a face (shot size from face height)
- Camera: fixed camera (tripod / mount / on the desk) 41%, moving camera (gimbal / handheld pan) 32%, handheld 27%; typical move push-in
- Lighting: Backlit with a warm key light frame left, three-quarter front; mixed warm lamp and cool screen or window light; soft, about 1.9:1 ratio. (image reading; pixel measurements in the fold below)
- Grade: natural (close to the original colours); low saturation, normal contrast, normal blacks, overall neutral
- Format: talking head (face as subject 100%, objects / hands as subject 0%, handheld 59%); image readers: Talking head, 9:16 vertical, face in 100% of shots, close-up 84%, extreme close-up 16%; inserts (screenshots and cards) take 40% of the runtime.

<details class="ref"><summary>Per-item measurements and image readings (11)</summary>

| Aspect | Item | Verdict | Sources |
|---|---|---|---|
| Framing | shot size | close-up | measured |
| Camera | camera support | mixed: fixed camera (tripod / mount / on the desk) 41%, moving camera (gimbal / handheld pan) 32%, handheld 27% | measured |
| Camera | set-ups / locations | One selfie phone camera for the face, plus screen recordings and UI screenshots for the steps | agent review |
| Camera | likely gear | Phone front camera indoors, screen capture for the terminal and documents | agent review |
| Lighting | soft / hard | soft light (wide lit-to-shadow ramp) | measured |
| Lighting | colour temperature | warm (about 3000–4000K) | measured |
| Lighting | overall lighting | Backlit with a warm key light frame left, three-quarter front; mixed warm lamp and cool screen or window light; soft, about 1.9:1 ratio. | agent review |
| Grade | colour grade | natural (close to the original colours) | measured |
| Grade | overall grade | Natural, close to original colours, low saturation, normal contrast and blacks, overall neutral. | agent review |
| Editing | editing style | 15 shots, 14 hard cuts, about 15.5 cuts per minute; a new visual beat every 2 to 4 seconds; hard cuts between face and screen; graphics scale and slide in; captions pop word by word in sync with speech. | agent review |
| Format | video format | Talking head, 9:16 vertical, face in 100% of shots, close-up 84%, extreme close-up 16%; inserts (screenshots and cards) take 40% of the runtime. | measured: talking head; agent review |

- Note: lighting ratio, soft / hard, colour temperature and shot size are measured on the subject's pixels (the face when there is one, otherwise the in-focus region, which is an estimate); platform transcodes crush the shadows, so hardness and fill read conservative; camera angle, light source, catchlight and rim light follow the image readers. Where measurement and readers disagree, both are listed.

</details>

## Packaging layer (subtitles / styled text / stickers / sound-effect hits)

- 17 subtitle lines (middle/top, up to 2 rows): white text, keywords highlighted in grey, line height 1.7%; entrance: hard in×7, slide in×2, scale pop×1, type-on×1, fade in×1; keywords change colour as they are spoken
- styled text ×2 (blue fill, multi-colour / gradient): "instagram.com/", "ree"
- text label ×67 (1 of them follow an object): "Oh", "3h", "7h", "Oh", "creator", "no" …
- Possible SFX hits (unconfirmed signal candidates) on: text label in ×31, subtitle in ×3, styled text in ×1
- Placed by spoken line ×3 (with new wording they follow the line, not the old second): text label "transcript" → 0.0s into "transcript check", on "transcript", styled text "instagram.com/" → 4.5s into "Claude Code", styled text "ree" → 5.5s into "Claude Code"

<details class="ref"><summary>text timeline (86 rows)</summary>

| Time | Kind | Text | Style | In / out | SFX |
|---|---|---|---|---|---|
| 0.00–3.50s | subtitle | editing with Claude | white text, blue box, line height 3.5% (about 45px) | — | whoosh |
| 0.00–0.40s | text label | Oh | white text, line height 8.1% (about 103px) | shrink out | — |
| 0.50–1.00s | text label | 3h | white text, line height 8.1% (about 104px) | hard in / hard out | whoosh |
| 1.00–2.40s | text label | 7h | white text, line height 7.7% (about 98px) | fade in / hard out | ding |
| 2.50–3.10s | text label | Oh | white text, line height 8.2% (about 105px) | hard in / hard out | ding |
| 2.50–2.60s | text label | creator | white text, blue box, line height 3.8% (about 49px) | hard in / hard out | — |
| 2.50–2.60s | text label | no | white text, keywords highlighted in blue, line height 3.8% (about 48px) | hard in / hard out | — |
| 2.60–3.20s | text label | tell | black text, line height 5.1% (about 65px) | hard in / hard out | — |
| 3.50–6.10s | subtitle | reels / top this week | grey text, white outline, line height 1.7% (about 22px) | hard out | — |
| 6.50–9.30s | subtitle | saved reels | white text, keywords highlighted in grey, line height 1.3% (about 17px) | — | — |
| 7.90–8.90s | text label | whose editing | black text, line height 5.3% (about 68px) | — | — |
| 8.20–8.60s | text label | style | white text, blue outline, line height 4.8% (about 62px) | pop / hard out | ding |
| 8.50–9.30s | subtitle | this style | grey text, blue box, keywords highlighted in blue, line height 2.2% (about 28px) | slide in / hard out | — |
| 8.90–9.30s | text label | you like | black text, line height 5.4% (about 69px) | hard out | pop |
| 9.40–13.10s | subtitle | video-edit-zsh | grey text, line height 1.6% (about 20px) | hard in / hard out | pop |
| 9.90–15.10s | subtitle · follows an object | claude | white text, line height 2.3% (about 30px) | pop / shrink out (bounces / changes colour midway) | — |
| 11.00–13.50s | subtitle | Sonnet 5.5 | white text, line height 2.4% (about 31px) | slide in / shrink out | — |
| 13.50–21.30s | subtitle | Claude Code | white text, keywords highlighted in grey, line height 1.5% (about 19px) | hard out | — |
| 13.50–21.10s | subtitle | Opus 5.5high | grey text, keywords highlighted in grey, line height 1.7% (about 22px) | shrink out | — |
| 13.80–14.30s | text label | three | white text, blue outline, line height 4.4% (about 56px) | hard in / hard out | — |
| 13.80–14.30s | text label | IS | black text, line height 3.4% (about 43px) | hard in / slide out | — |
| 14.30–15.00s | text label | literally just | black text, line height 4.9% (about 63px) | hard in | — |
| 15.00–15.30s | text label | drop | black text, line height 5.7% (about 73px) | hard in / shrink out | whoosh |
| 15.30–15.80s | text label | drop the | black text, line height 4.8% (about 61px) | slide in / slide out | — |
| 15.40–15.60s | text label | link | white text, blue outline, line height 4.8% (about 62px) | hard in / hard out | — |
| 15.50–17.60s | subtitle · follows an object | instagram.com/reel/the-one-you-Like | blue text, cyan outline, bold, line height 1.7% (about 22px) | type-on / hard out (bounces / changes colour midway) | — |
| 15.90–16.10s | text label | of that video | black text, line height 4.2% (about 54px) | hard in / hard out | pop |
| 16.50–17.00s | text label | that you like. | black text, line height 4.7% (about 60px) | hard in | — |
| 17.00–17.20s | text label | into your | black text, line height 5.5% (about 70px) | hard in / hard out | — |
| 17.20–17.60s | text label | chat | black text, line height 4.5% (about 58px) | hard in / hard out | — |
| 18.00–20.60s | styled text | instagram.com/ | blue text, keywords highlighted in blue, line height 1.5% (about 19px) | hard in / shrink out | ding |
| 18.00–18.60s | text label | reel | cyan text, blue outline, blue box, keywords highlighted in blue, line height 1.0% (about 13px) | hard out | — |
| 18.50–18.70s | text label | the | blue text, keywords highlighted in cyan, line height 0.8% (about 10px) | — | — |
| 19.00–20.30s | text label | com | blue text, blue box, line height 0.8% (about 10px) | shrink out | pop |
| 19.00–20.30s | styled text | ree | blue text, keywords highlighted in cyan, line height 0.8% (about 10px) | shrink out | — |
| 19.50–19.80s | text label | and make sure. | black text, line height 4.1% (about 52px) | hard in | ding |
| 19.80–20.20s | text label | to add this | black text, line height 4.1% (about 52px) | fade out | — |
| 20.40–21.30s | text label | prompt | black text, line height 4.9% (about 63px) | hard in / hard out | pop |
| 20.50–21.30s | text label | exactly | white text, blue outline, line height 4.6% (about 59px) | hard out | — |
| 21.40–27.90s | subtitle | prompt.txt | grey text, white outline, line height 1.8% (about 23px) | hard in / hard out | pop |
| 27.90–30.80s | subtitle | every word checked against the script | grey text, keywords highlighted in grey, line height 1.6% (about 20px) | hard in / fade out | — |
| 27.90–28.10s | text label | transcript | white text, blue outline, line height 4.6% (about 59px) | hard in / hard out | — |
| 28.00–30.60s | subtitle | transcript check | white text, keywords highlighted in grey, line height 1.2% (about 16px) | hard in / hard out | — |
| 28.70–29.40s | text label | the video is. | black text, line height 4.2% (about 54px) | hard in / hard out | ding |
| 29.40–30.00s | text label | audibly | white text, blue outline, line height 5.6% (about 72px) | hard in | — |
| 30.00–30.10s | text label | conceptually | white text, blue box, line height 4.3% (about 55px) | hard in / hard out | ding |
| 30.10–30.70s | text label | perfect | white text, blue outline, line height 5.0% (about 64px) | hard in / hard out | — |
| 32.90–36.50s | subtitle | frames | white text, line height 1.3% (about 17px) | hard in / shrink out | — |
| 33.00–33.20s | text label | a high | black text, line height 5.6% (about 72px) | hard in / hard out | — |
| 33.50–34.40s | text label | of | black text, line height 5.0% (about 64px) | hard out | ding |
| 33.70–35.40s | text label · follows an object | key | white text, blue outline, line height 5.6% (about 72px) | — | — |
| 33.80–34.20s | text label | from | black text, line height 4.8% (about 61px) | hard in / hard out | ding |
| 34.40–35.40s | text label | any | black text, line height 4.3% (about 55px) | hard out | ding |
| 35.00–35.40s | text label | moments | white text, line height 4.1% (about 53px) | hard in / hard out | pop |
| 35.40–36.50s | subtitle | every key moment, frame by frame | grey text, keywords highlighted in grey, line height 1.7% (about 22px) | fade in / slide out | — |
| 35.50–35.80s | text label | where there's | black text, line height 4.1% (about 52px) | hard in / hard out | — |
| 35.80–36.40s | text label | editing in the | black text, line height 5.5% (about 71px) | hard in | pop |
| 36.00–36.60s | text label | Please | blue text, keywords highlighted in white, line height 2.4% (about 31px) | fade in / hard out | ding |
| 39.80–40.40s | subtitle | ite | white text, line height 1.4% (about 18px) | hard in / shrink out | — |
| 39.80–40.20s | text label | 67 | white text, line height 7.6% (about 97px) | hard in / hard out | — |
| 40.50–41.00s | text label | 76 | white text, line height 8.3% (about 106px) | hard in / hard out | ding |
| 40.50–41.40s | text label | iterations | white text, blue outline, line height 4.5% (about 58px) | hard in / hard out | — |
| 40.50–41.10s | text label | until | black text, line height 4.9% (about 63px) | hard in / hard out | — |
| 41.00–41.40s | text label | 84 | white text, line height 7.8% (about 100px) | hard in / hard out | pop |
| 41.40–41.60s | text label | you verify | black text, line height 5.5% (about 70px) | hard in / hard out | — |
| 41.50–43.30s | text label | 100 | white text, line height 7.9% (about 102px) | hard out (bounces / changes colour midway) | ding |
| 42.00–42.10s | text label | the | black text, line height 4.8% (about 62px) | hard out | ding |
| 42.30–42.90s | text label | the entire video | black text, line height 4.2% (about 54px) | hard in | pop |
| 42.90–43.20s | text label | is perfect | white text, blue outline, keywords highlighted in black, line height 5.2% (about 66px) | slide out | — |
| 43.30–44.70s | subtitle | prompt.txt | grey text, white outline, line height 1.8% (about 24px) | hard in / hard out | — |
| 45.40–46.40s | text label | hiddns | black text, line height 5.0% (about 64px) | hard in / hard out | — |
| 45.90–46.40s | text label | supply the inputs | black text, line height 5.0% (about 64px) | pop / hard out | ding |
| 46.40–46.60s | text label | and the prompt | black text, line height 4.9% (about 63px) | hard out | pop |
| 47.00–47.40s | text label | and let | black text, line height 4.6% (about 59px) | hard in / hard out | — |
| 47.50–47.60s | text label | if you're | white text, black outline, line height 6.0% (about 77px) | hard in / hard out | pop |
| 48.00–48.30s | text label | lazy | white text, blue outline, line height 5.3% (about 68px) | hard in / fade out | ding |
| 48.00–48.10s | text label | to | blue text, line height 4.1% (about 52px) | hard in / hard out | — |
| 48.50–48.60s | text label | send | white text, black outline, line height 4.6% (about 59px) | hard in / hard out | — |
| 48.90–49.30s | text label | send thisvideo | white text, black outline, line height 4.1% (about 52px) | hard in | ding |
| 49.30–50.90s | text label | prompt | white text, black outline, line height 5.2% (about 67px) | slide in | ding |
| 49.40–49.90s | text label | to Claude and | white text, black outline, gradient, line height 4.2% (about 54px) | hard out | — |
| 50.50–50.60s | text label | writing | white text, blue outline, line height 5.6% (about 72px) | hard in / hard out | ding |
| 50.50–50.90s | text label | in | white text, bold, line height 3.7% (about 47px) | hard in / hard out | — |
| 51.00–51.20s | text label | just comment | white text, line height 4.3% (about 55px) | hard in / slide out | ding |
| 51.50–51.60s | text label | below | white text, black outline, orange box, line height 4.8% (about 62px) | hard in / hard out | — |
| 52.00–52.20s | text label | send | white text, grey outline, line height 4.2% (about 54px) | hard in / hard out | — |

</details>

| Time | Layer | Spoken line |
|---|---|---|
| 18.00s | styled text "instagram.com/" | 4.5s into "Claude Code" |
| 19.00s | styled text "ree" | 5.5s into "Claude Code" |
| 27.90s | text label "transcript" | 0.0s into "transcript check", on "transcript" |

- Remake: import `packaging/subtitles.srt` into your editor and replace the words; styled version in `packaging/overlays.ass`

## Sound

**Voice**

- Source: human recording
- Remake: record it yourself: phone or lavalier mic close to the mouth, in a quiet room; rewrite the lines from the script table

**Sound effects** (57)

<details class="ref"><summary>all 57 sound effects</summary>

| Time | Listen | Type | Description | On screen |
|---|---|---|---|---|
| 0.01s | [listen](sfx/sfx_01.wav) | whoosh | — | subtitle "editing with Cla" appears |
| 0.52s | [listen](sfx/sfx_02.wav) | whoosh | text label "3h" appears | text label "3h" appears |
| 0.97s | [listen](sfx/sfx_03.wav) | ding | text label "7h" appears | text label "7h" appears |
| 2.50s | [listen](sfx/sfx_04.wav) | ding | text label "Oh" appears | text label "Oh" appears |
| 4.54s | [listen](sfx/sfx_05.wav) | ding | text label "you get Claude" appears | — |
| 5.03s | [listen](sfx/sfx_06.wav) | pop | text label "to copy" appears | — |
| 5.43s | [listen](sfx/sfx_07.wav) | hit | text label "video" appears | — |
| 8.32s | [listen](sfx/sfx_08.wav) | ding | — | text label "style" appears |
| 8.97s | [listen](sfx/sfx_09.wav) | pop | text label "you like" appears | text label "you like" appears |
| 9.50s | [listen](sfx/sfx_10.wav) | pop | text label "two" appears | subtitle "video-edit-zsh" appears |
| 10.26s | [listen](sfx/sfx_11.wav) | ding | text label "Code" appears | — |
| 11.52s | [listen](sfx/sfx_12.wav) | whoosh | styled text "effort" appears | — |
| 12.37s | [listen](sfx/sfx_13.wav) | ding | text label "high" appears | — |
| 13.02s | [listen](sfx/sfx_14.wav) | pop | — | — |
| 15.00s | [listen](sfx/sfx_15.wav) | whoosh | text label "drop" appears | text label "drop" appears |
| 15.92s | [listen](sfx/sfx_16.wav) | pop | text label "of that video" appears | text label "of that video" appears |
| 17.98s | [listen](sfx/sfx_17.wav) | ding | styled text "instagram.com/" appears | styled text "instagram.com/" appears |
| 19.04s | [listen](sfx/sfx_18.wav) | pop | text label "com" appears | text label "com" appears |
| 19.43s | [listen](sfx/sfx_19.wav) | ding | text label "and make sure." appears | text label "and make sure." appears |
| 20.45s | [listen](sfx/sfx_20.wav) | pop | text label "exactly" appears | text label "prompt" appears |
| 21.29s | [listen](sfx/sfx_21.wav) | pop | text label "please edit" appears | subtitle "prompt.txt" appears |
| 23.01s | [listen](sfx/sfx_22.wav) | pop | text label "exact style" appears | — |
| 23.63s | [listen](sfx/sfx_23.wav) | pop | text label "as the" appears | — |
| 24.29s | [listen](sfx/sfx_24.wav) | ding | text label "video provided" appears | — |
| 24.71s | [listen](sfx/sfx_25.wav) | pop | text label "the" appears | — |
| 25.61s | [listen](sfx/sfx_26.wav) | ding | text label "to validate" appears | — |
| 25.95s | [listen](sfx/sfx_27.wav) | ding | — | — |
| 26.39s | [listen](sfx/sfx_28.wav) | ding | text label "your outputs are" appears | — |
| 26.81s | [listen](sfx/sfx_29.wav) | pop | text label "please" appears | — |
| 28.68s | [listen](sfx/sfx_30.wav) | ding | text label "the video is." appears | text label "the video is." appears |
| 29.95s | [listen](sfx/sfx_31.wav) | ding | text label "conceptually" appears | text label "conceptually" appears |
| 33.51s | [listen](sfx/sfx_32.wav) | ding | text label "of" appears | text label "of" appears |
| 33.80s | [listen](sfx/sfx_33.wav) | ding | text label "from" appears | text label "from" appears |
| 34.35s | [listen](sfx/sfx_34.wav) | ding | — | text label "any" appears |
| 34.67s | [listen](sfx/sfx_35.wav) | whoosh | — | — |
| 34.99s | [listen](sfx/sfx_36.wav) | pop | text label "moments" appears | text label "moments" appears |
| 35.72s | [listen](sfx/sfx_37.wav) | pop | text label "editing in the" appears | text label "editing in the" appears |
| 35.91s | [listen](sfx/sfx_38.wav) | ding | text label "Please" appears | text label "Please" appears |
| 37.29s | [listen](sfx/sfx_39.wav) | pop | text label "the visual" appears | — |
| 38.14s | [listen](sfx/sfx_40.wav) | pop | text label "audio aspects" appears | — |
| 38.51s | [listen](sfx/sfx_41.wav) | pop | text label "aspects of this" appears | — |
| 39.01s | [listen](sfx/sfx_42.wav) | pop | text label "please make sure" appears | — |
| 40.41s | [listen](sfx/sfx_43.wav) | ding | text label "76" appears | text label "76" appears |
| 40.99s | [listen](sfx/sfx_44.wav) | pop | text label "84" appears | text label "84" appears |
| 41.56s | [listen](sfx/sfx_45.wav) | ding | text label "100" appears | text label "100" appears |
| 42.04s | [listen](sfx/sfx_46.wav) | ding | text label "the" appears | text label "the" appears |
| 42.33s | [listen](sfx/sfx_47.wav) | pop | text label "the entire video" appears | text label "the entire video" appears |
| 43.65s | [listen](sfx/sfx_48.wav) | pop | text label "this" appears | — |
| 43.90s | [listen](sfx/sfx_49.wav) | ding | text label "und critique a h" appears | — |
| 45.86s | [listen](sfx/sfx_50.wav) | ding | text label "supply the input" appears | text label "supply the input" appears |
| 46.35s | [listen](sfx/sfx_51.wav) | pop | text label "and the prompt" appears | text label "and the prompt" appears |
| 47.58s | [listen](sfx/sfx_52.wav) | pop | text label "if you're" appears | text label "if you're" appears |
| 47.96s | [listen](sfx/sfx_53.wav) | ding | text label "lazy" appears | text label "lazy" appears |
| 48.95s | [listen](sfx/sfx_54.wav) | ding | text label "send thisvideo" appears | text label "send thisvideo" appears |
| 49.34s | [listen](sfx/sfx_55.wav) | ding | text label "to Claude and" appears | text label "prompt" appears |
| 50.54s | [listen](sfx/sfx_56.wav) | ding | text label "writing" appears | text label "writing" appears |
| 51.08s | [listen](sfx/sfx_57.wav) | ding | text label "just comment" appears | text label "just comment" appears |

</details>

- Remake: take a similar effect from your editor's library and place it at that time

<details class="ref"><summary>Sound measurements and evidence</summary>

![audio](audio.png)

- Loudness -17.3 dBFS, peak -3.1 dBFS
- sound runs across cuts, laid in post as one bed (background changes 7.8dB at cuts vs 5.2dB within shots)
- Voice on 82% of the duration, pitch about 151.0Hz
- Voice source: human recording (human recording 73%, TTS voice-over 20%, native dialogue from the AI video model 7%)
  - 60% of the picture is live footage: the voice is most likely location sound or a human voice-over
- Effects source: location sound (location sound 65%, added in post from an SFX library / editor 24%, generated with the picture by the video model (native audio) 12%)
  - The picture is mostly live footage: the ambience is most likely location sound

</details>

## Open questions

- Shot #2 (3.6–6.7s): code / template render at only 55% confidence, runner-up 3D render
- Shot #3 (6.7–9.3s): live action at only 49% confidence, runner-up AI-generated video
- Shot #5 (13.6–21.3s): live action at only 49% confidence, runner-up AI-generated video
- Shot #11 (39.7–43.3s): live action at only 44% confidence, runner-up code / template render
- Shot #13 (44.7–47.6s): live action at only 48% confidence, runner-up AI avatar (talking head)
- No AI listened to the soundtrack (the review covered the picture only): real voice versus TTS is inferred from the waveform; the effects were picked off the mix where the sound jumps, so plosives and drum hits can be counted too. Play the stems and each effect under “Sound” to check

# Part two · Remake plan

## Remake it yourself: do it in this order

Copy the method and the rhythm, not the pictures: keep what each part does and fill it with your own content and material.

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

### What to prepare

- Real files shown in the picture (screenshots, photos, recordings; get the originals):
  - **UI screenshot** (part of the frame): shots #2, #12, 4.5s in all
  - **UI screenshot** (part of the frame x0% y0% w100% h74%): shots #6, #8, #10, 11.4s in all
  - **screen recording** (part of the frame x0% y0% w100% h74%): shots #12, 1.4s in all

### Shoot

Shoot every shot of one scene before moving to the next; within a scene, shoot the wider sizes first and the close-ups last so the lighting is set only once. Leave about 1s of handle at both ends of every take.

**S1**: shots #1, #3, #5, #7, #9, #11, #13, #14 (32.47s on screen); light graph-paper grid canvas, face in blue selection box, clean, bright, editor-canvas feel
- Lighting: backlit / background brighter than subject, key light frame left, three-quarter front, warm (about 3000–4000K)
- Setup close-up · fixed camera (tripod / mount / on the desk) · static: shots #1, #7, #11, #13, 13.2s on screen, shoot about 21.2s
- Setup close-up · moving camera (gimbal / handheld pan) · static: shots #3, #5, 10.4s on screen, shoot about 14.4s
- Setup close-up · handheld · static: shots #9, 3.8s on screen, shoot about 5.8s
- Setup extreme close-up · handheld · push-in: shots #14, 5.07s on screen, shoot about 7.1s

### Code build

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

<details class="ref"><summary>Motion #2 3.6–6.7s · 5 events</summary>

![#2 3.6–6.7s](shots/shot_002_strip.jpg)

- Ground #e3e6e1; other main colours #f8fbfa #caccc3 #101415 #1d91f7; drawn layer #121314 #1b8df4 #a4aaa9
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#2 3.6–6.7s](shots/shot_002_elements.jpg)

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

</details>

<details class="ref"><summary>Motion #4 9.3–13.6s · 5 events</summary>

![#4 9.3–13.6s](shots/shot_004_strip.jpg)

- Ground #e4e6df; other main colours #020608 #121617 #d0d3ce #2b2e31; drawn layer #050607 #161717
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#4 9.3–13.6s](shots/shot_004_elements.jpg)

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

</details>

<details class="ref"><summary>Motion #6 21.3–27.9s · 2 events</summary>

![#6 21.3–27.9s](shots/shot_006_strip.jpg)

- Ground #e2e5e0; other main colours #fafcfc #ced1cc #2395f6 #86c5f3; drawn layer #aaaca7 #148af5 #252823 #64adea
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#6 21.3–27.9s](shots/shot_006_elements.jpg)

- S1. never moves: shape / text block · x 4%–93%, y 16%–71% · #fcfdfb · text “Please edit / the raw video footage in the. / exact style as the video provided in the” · [crop](shots/shot_006_st_01.jpg)
- S2. never moves: shape / text block · x 22%–93%, y 16%–26% · #fcfdfb · text “Please edit / the raw video footage in the. / exact style as the video provided in the” · [crop](shots/shot_006_st_02.jpg)
- S3. never moves: shape / text block · x 20%–24%, y 46%–47% · #fcfdfb · [crop](shots/shot_006_st_03.jpg)
- [crop L1](shots/shot_006_ly_01.jpg) [crop L2](shots/shot_006_ly_02.jpg) · Continuous layer: 17% of the frame moves through the whole shot (x 2%–91%, y 12%–78%), e.g. drifting gradients, particle flow, breathing glow
1. 25.27–27.80s · middle (x 7%–93%, y 18%–73%) · changes, moves upward, ease-in-out · #d0d8ef · text “Please edit / the raw video footage in the. / exact style as the video provided in the” · [crop](shots/shot_006_el_01.jpg)
2. 27.27–27.33s · bottom (x 31%–67%, y 71%–74%) · disappears, instant · #0e89f9 · text “please edit / raw video / raw video footage” · [crop](shots/shot_006_el_02.jpg)

</details>

<details class="ref"><summary>Motion #8 31.1–32.8s · 6 events</summary>

![#8 31.1–32.8s](shots/shot_008_strip.jpg)

- Ground #e2e5e0; other main colours #fafcfc #ccd0cd #9ca09d #787c7a; drawn layer #a9adab #242622 #2490f2 #676966
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#8 31.1–32.8s](shots/shot_008_elements.jpg)

- S1. never moves: shape / text block · x 4%–93%, y 16%–70% · #fcfdfb · text “Please edit the raw video footage in the. / exact style as the video provided in the / link.” · [crop](shots/shot_008_st_01.jpg)
- S2. never moves: shape / text block · x 18%–93%, y 16%–29% · #fcfdfb · text “Please edit the raw video footage in the. / exact style as the video provided in the / link.” · [crop](shots/shot_008_st_02.jpg)
- [crop L1](shots/shot_008_ly_01.jpg) [crop L2](shots/shot_008_ly_02.jpg) · Continuous layer: 29% of the frame moves through the whole shot (x 2%–98%, y 12%–78%), e.g. drifting gradients, particle flow, breathing glow
1. 31.13–31.20s · top (x 13%–87%, y 22%–24%) · disappears, instant · #9d9e9c · text “exact style as the video provided in the / link.” · [crop](shots/shot_008_el_01.jpg)
2. 32.20–32.67s · top (x 13%–93%, y 16%–30%) · changes, moves rightward, ease-in-out · #a7a8a7 · text “Please edit the raw video footage in the. / exact style as the video provided in the / link.” · [crop](shots/shot_008_el_02.jpg)
3. 32.40–32.73s · middle (x 16%–87%, y 32%–34%) · appears, ease-in-out · #abacaa · text “please make sure that the transcript of / the video is audibly and conceptually. / the video is audibly and conceptually” · [crop](shots/shot_008_el_03.jpg)
4. 32.47–32.67s · middle left (x 13%–44%, y 66%–67%) · appears, slides rightward, ease-in-out · #c2c3c1 · text “video is perfect.” · [crop](shots/shot_008_el_04.jpg)
5. 32.60–32.80s · middle (x 13%–71%, y 46%–47%) · appears, slides leftward, ease-in-out · #d1d2ce · text “density of frames from any key. / moments where there's editing in the / density of frames from any key” · [crop](shots/shot_008_el_05.jpg)
6. 32.60–32.80s · middle (x 13%–62%, y 60%–61%) · appears, slides leftward, linear · #c3c4c1 · text “aspects of this video through multiple / iterations until you verify that the entire” · [crop](shots/shot_008_el_06.jpg)

</details>

<details class="ref"><summary>Motion #10 36.6–39.7s · 4 events</summary>

![#10 36.6–39.7s](shots/shot_010_strip.jpg)

- Ground #e2e5e0; other main colours #fafcfc #cdd1ce #818583 #a6aba8; drawn layer #a8abaa #252725 #2591f3 #636563
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#10 36.6–39.7s](shots/shot_010_elements.jpg)

- S1. never moves: shape / text block · x 4%–93%, y 16%–71% · #fcfdfb · text “Please edit the raw video footage in the / exact style as the video provided in the / link.” · [crop](shots/shot_010_st_01.jpg)
- S2. never moves: shape / text block · x 18%–93%, y 16%–29% · #fcfdfb · text “Please edit the raw video footage in the / exact style as the video provided in the / link.” · [crop](shots/shot_010_st_02.jpg)
- [crop L1](shots/shot_010_ly_01.jpg) [crop L2](shots/shot_010_ly_02.jpg) · Continuous layer: 23% of the frame moves through the whole shot (x 2%–98%, y 12%–78%), e.g. drifting gradients, particle flow, breathing glow
1. 37.10–37.30s · bottom (x 44%–87%, y 72%–75%) · disappears, moves leftward, ease-in-out · #69a8f8 · text “hill / climb / audio aspects” · [crop](shots/shot_010_el_01.jpg)
2. 38.97–39.70s · middle (x 13%–93%, y 16%–64%) · changes, moves rightward, ease-in-out · #9fadcf · text “Please edit the raw video footage in the / exact style as the video provided in the / link.” · [crop](shots/shot_010_el_02.jpg)
3. 39.03–39.70s · middle (x 13%–71%, y 46%–47%) · appears, slides leftward, ease-in-out · #939492 · text “density of frames from any key. / moments where there's editing in the / density of frames from any key” · [crop](shots/shot_010_el_03.jpg)
4. 39.10–39.70s · middle (x 13%–87%, y 60%–68%) · changes, moves rightward, linear · #d1d8e9 · text “aspects of this video through multiple / iterations until you verify that the entire / video is perfect..” · [crop](shots/shot_010_el_04.jpg)

</details>

<details class="ref"><summary>Motion #12 43.3–44.7s · 3 events</summary>

![#12 43.3–44.7s](shots/shot_012_strip.jpg)

- Ground #e2e5e0; other main colours #f7fdfb #178ff6 #82c4f2 #53aaf3; drawn layer #148af6 #4899e2 #171918
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#12 43.3–44.7s](shots/shot_012_elements.jpg)

- [crop L1](shots/shot_012_ly_01.jpg) [crop L2](shots/shot_012_ly_02.jpg) · Continuous layer: 40% of the frame moves through the whole shot (x 0%–98%, y 12%–79%), e.g. drifting gradients, particle flow, breathing glow
1. 43.73–44.60s · middle (x 22%–93%, y 16%–65%) · changes, moves downward, ease-in · #449efb · text “Please edit the raw video footage in the / exact style as the video provided in the / To validate that your outputs are perfect,” · [crop](shots/shot_012_el_01.jpg)
2. 44.07–44.60s · middle right (x 56%–87%, y 36%–37%) · appears, linear · #389cf8 · [crop](shots/shot_012_el_02.jpg)
3. 44.20–44.60s · middle (x 27%–87%, y 50%–51%) · appears, slides leftward, linear · #278deb · text “moments where there's editing in the” · [crop](shots/shot_012_el_03.jpg)

</details>

<details class="ref"><summary>Motion #15 52.7–54.4s · 2 events</summary>

![#15 52.7–54.4s](shots/shot_015_strip.jpg)

- Ground #dfe2db; other main colours #008cf7 #a2cce9 #fafcfc #aeb1ac; drawn layer #1089f7 #141410
Element crops (numbers match the motion list below; L = the continuously moving layer mid-shot and at the end, S = elements that never move), full-size files in `shots/`:

![#15 52.7–54.4s](shots/shot_015_elements.jpg)

1. 52.77–52.83s · middle (x 20%–78%, y 29%–40%) · appears, instant · #3a6662 · text “comment” · [crop](shots/shot_015_el_01.jpg)
2. 52.77–53.10s · middle (x 9%–89%, y 39%–61%) · changes, moves downward, linear · #dadfdc · text “VIDEO / and I'll send you the prompt” · [crop](shots/shot_015_el_02.jpg)

</details>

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

### Edit

- Cut in the order and lengths of the shot list
- Approach: 15 shots, 14 hard cuts, about 15.5 cuts per minute; a new visual beat every 2 to 4 seconds; hard cuts between face and screen; graphics scale and slide in; captions pop word by word in sync with speech.
- Rhythm: 15.5 cuts per minute, 4.06s average live-action shot; 3 camera set-up(s) / location(s); 0 jump cut(s) and 0 punch-in(s) within the same set-up; inserts (screenshots / screen recordings / cards / stock) take 40%; transitions cut×14

## Appendix

### Shot by shot

Each shot has two parts: what is visible on screen, and how the tools infer it was made (with the basis); remake prompts last. Folded by default.

<details class="ref"><summary>#1 00:00.000–00:03.567 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_001](shots/shot_001.jpg)

**Visible on screen** (check against the frames)
- Picture: Hook: title card 'The secret to editing with Claude' above a black card counting editing hours 7h to 14h, then a huge 'Oh'; James's face below in a blue selection box with white handles and a cursor, on a light graph-paper grid.
- Acting: energetic and confid (strong) · direct to camera, fast speech, expressive eyebrows and smile; delivery: fast energetic male voiceover, single speaker
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); backlit / background brighter than subject; key light frame left, three-quarter front; lighting ratio about 1.9:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): the secret
- Text track (subtitle/middle): Hours you spend editing / Oh / 3h / 7h
- Text track (subtitle/middle): there's a. / to creating / to creating videos / with Claude
- Text track (subtitle/middle): 11h / 14h / Oh
- [Muse review] Real selfie footage: natural skin texture and hair strands, no morphing or texture flicker
- [Muse review] Curtain folds and room background are photographic, with sensor noise
- [Muse review] Native 30fps, no 24-to-30 duplicate frames, no AIGC marker
- [Muse review] Face moves naturally with speech; eyes, mouth and head motion are physically consistent

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 65%, AI avatar (talking head) 10%, AI-generated video 10% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 9% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.10, 113 colours, 26% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (100% of the duration): common in straight-from-phone footage, but generators can output 30fps and frame interpolation leaves no duplicates, so this is weak evidence
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); it can also be remade with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: James Goldbach selfie close-up on a light graph-paper grid background, face inside a blue selection box with white resize handles and a cursor arrow; black rounded card above showing a big white number
  - Image-to-video motion prompt: Card pops in with a scale pop; number ticks up; face stays fixed in the selection box
  - Full video prompt: Face talks fast to camera; the number card counts up 7h to 14h, then the card flips to a huge white 'Oh'

</details>

<details class="ref"><summary>#2 00:03.567–00:06.667 · code / template render; brings in real material (UI screenshot)</summary>

![shot_002](shots/shot_002.jpg)

**Visible on screen** (check against the frames)
- Picture: Two phone mockups side by side showing reels labelled 'Already good' with 2.1M views, an arrow pointing to 'Your video'; caption words highlight below as spoken.
- Text track (text in the picture/bottom): the secret is / you get Claude / to copy / video
- Text track (text in the picture/middle): Already good. / Already good / Your video. / Your video
- Text track (text in the picture/middle): step
- Text track (text in the picture/top): reels / top this week / saved reels
- [Muse review] Two real Instagram Reels phone mockups with readable UI: 'Already good', 2.1M views
- [Muse review] Text and icons are crisp real UI, not generated; layout matches Instagram's reels interface
- [Muse review] Window scales up smoothly over the grid background

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 55%, 3D render 38%, screen recording / screenshot 2% (fused_agent)
- Material: mixed (includes real material): UI screenshot
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 43% flat colour blocks, 95% of pixels use only 13 colours, 67% axis-aligned edges
  - Per-frame sharpness oscillates periodically (period None frames, correlation 0.00) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed; real material the user must supply: UI screenshot (part of the frame)
  - First-frame image prompt: Two iPhone mockups side by side on a light graph-paper grid, each showing an Instagram reel with view count, left one blue-outlined and labelled 'Already good'
  - Image-to-video motion prompt: Slow push-in on the mockups; caption words highlight in blue as spoken
  - Full video prompt: Mockups scale up slightly; a blue arrow draws from the good reel to 'Your video'

</details>

<details class="ref"><summary>#3 00:06.667–00:09.300 · live action + code / editor overlays (subtitles, title); brings in real material (live footage)</summary>

![shot_003](shots/shot_003.jpg)

**Visible on screen** (check against the frames)
- Picture: Face in the blue selection box under a 'saved reels' window; step 1: find a video whose editing style you like. James raises a finger as he makes the point.
- Acting: energetic and confid (strong) · direct to camera, fast speech, expressive eyebrows and smile; delivery: fast energetic male voiceover, single speaker
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); backlit / background brighter than subject; key light frame left, three-quarter front; lighting ratio about 1.9:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): find / find a video / whose editing / style
- Text track (subtitle/middle): this style. / this style
- Text track (title/top): saved reels
- [Muse review] Real selfie footage: natural skin, hair and hand gesture, photographic room background
- [Muse review] Native 30fps, no duplicate frames, no AIGC marker

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 48%, AI-generated video 17%, AI avatar (talking head) 13% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 10% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.08, 99 colours, 26% flat blocks
  - Per-frame sharpness oscillates periodically (period 6 frames, correlation 0.05) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); it can also be remade with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: James selfie close-up in a blue selection box, a small saved-reels window above him on the graph-paper grid
  - Image-to-video motion prompt: Face punch-in slightly; caption highlights in blue
  - Full video prompt: James talks and raises a finger; the window stays; caption words pop in below

</details>

<details class="ref"><summary>#4 00:09.300–00:13.567 · code / template render</summary>

![shot_004](shots/shot_004.jpg)

**Visible on screen** (check against the frames)
- Picture: Step 2: a dark Claude Code terminal fills the frame; caption 'open up a Claude Code session, use Opus 5.5, the better model'.
- Text on objects in the scene (not subtitles): effort
- Text track (text in the picture/bottom): step / two / open up a / Claude
- Text track (text in the picture/middle): Claude Code v2.1 / ~/video-edit / CLaude Code v2.1
- Text track (text in the picture/middle): /model / Sonnet 5.5 / Sonnet 5.5. / /modeL
- Text track (text in the picture/middle): Opus 5.5 / effort low / medium / high
- [Muse review] Real dark terminal UI: Claude Code session, readable monospace text, 'Opus 5.5 High'
- [Muse review] Window chrome and text rendering are real screen pixels, not a generated image

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 60%, 3D render 33%, screen recording / screenshot 1% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 48% flat colour blocks, 95% of pixels use only 8 colours, 56% axis-aligned edges
  - Per-frame sharpness oscillates periodically (period 6 frames, correlation 0.03) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed
  - First-frame image prompt: Dark terminal window filling the frame on the graph-paper grid, monospace text, Claude Code prompt visible
  - Image-to-video motion prompt: Static hold on the terminal; caption words pop in sequence
  - Full video prompt: Terminal content sits still while the caption words highlight below

</details>

<details class="ref"><summary>#5 00:13.567–00:21.333 · live action + code / editor overlays (subtitles, title, styled text); brings in real material (live footage)</summary>

![shot_005](shots/shot_005.jpg)

**Visible on screen** (check against the frames)
- Picture: Face in the selection box under a chat window; 'literally just drop the link of that video into your Claude chat'.
- Acting: energetic and confid (strong) · direct to camera, fast speech, expressive eyebrows and smile; delivery: fast energetic male voiceover, single speaker
- Camera / lighting: close-up; moving camera (gimbal / handheld pan); backlit / background brighter than subject; key light frame left, three-quarter front; lighting ratio about 2.0:1 (1.0 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): Opus 5.5high / 0pus 5.5high
- Text track (subtitle/middle): step / three / IS / literally just
- Text track (subtitle/middle): raw-footage.mov 1.2 GB / prompt.txt pasted exactly / B / prompt.txt
- Text track (title/top): Claude Code / Message Claude.. / CLaude Code / Message Claude...
- [Muse review] Real selfie footage: natural skin and hair, photographic background, hand and mouth motion consistent with speech
- [Muse review] Native 30fps, no duplicate frames

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 48%, AI-generated video 17%, AI avatar (talking head) 13% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 9% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.08, 89 colours, 27% flat blocks
  - Per-frame sharpness oscillates periodically (period 2 frames, correlation 0.01) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); it can also be remade with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: James selfie close-up in a blue selection box, a chat window above him on the graph-paper grid
  - Image-to-video motion prompt: Face steady; caption words pop in sync with speech
  - Full video prompt: James talks; the chat window shows the dropped link; caption words highlight below

</details>

<details class="ref"><summary>#6 00:21.333–00:27.900 · code / template render; brings in real material (UI screenshot)</summary>

![shot_006](shots/shot_006.jpg)

**Visible on screen** (check against the frames)
- Picture: Step 3: the prompt.txt document full screen; the 4 numbered instructions with a blue highlight sweeping down them in sync with the voiceover; huge caption words echo each line below.
- Text on objects in the scene (not subtitles): video is perfect.
- Text track (text in the picture/bottom): please edit / raw video / raw video footage / in the
- Text track (text in the picture/middle): link. / To validate that your outputs are perfec / To validate that your outputs are / perfect,
- Text track (text in the picture/middle): please make sure that the transcript of / the video is audibly and conceptually. / the video is audibly and conceptually / please
- Text track (text in the picture/middle): perfect. / Please sample, view and critique a high
- [Muse review] Real text-editor window 'prompt.txt' with 4 numbered instructions, readable monospace text
- [Muse review] A blue highlight sweeps down the list line by line, a real screen interaction

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 72%, 3D render 13%, AI-generated video 8% (fused_agent)
- Material: mixed (includes real material): UI screenshot
  - UI screenshot: a light UI panel holding 17 text items (16 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - On a light ground the dark part is almost all thin lines / dots (only 27% shade gently): line art, generative strokes or dot graphics, not a shaded photo or 3D surface
  - Rendered texture: 37% flat colour blocks, 95% of pixels use only 12 colours, 33% axis-aligned edges

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed; real material the user must supply: UI screenshot (part of the frame x0% y0% w100% h74%)
  - First-frame image prompt: Full-screen text editor window with a numbered prompt list on the graph-paper grid, huge bold caption words below
  - Image-to-video motion prompt: Highlight sweep synced to speech; caption words scale-pop in below
  - Full video prompt: A blue highlight sweeps down the numbered list line by line as the voiceover reads each step

</details>

<details class="ref"><summary>#7 00:27.900–00:31.067 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_007](shots/shot_007.jpg)

**Visible on screen** (check against the frames)
- Picture: Face in the selection box under a 'transcript check' window with a blue audio waveform; 'audibly perfect, conceptually perfect, every word checked against the script'.
- Acting: energetic and confid (strong) · direct to camera, fast speech, expressive eyebrows and smile; delivery: fast energetic male voiceover, single speaker
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); backlit / background brighter than subject; key light frame left, three-quarter front; lighting ratio about 2.0:1 (1.0 stops); soft light (wide lit-to-shadow ramp)
- Text on objects in the scene (not subtitles): the, transcript, the video is.
- Text track (text/bottom): please
- Text track (subtitle/middle): Audibly perfect. / Audibly perfect / link. / To validate that your outputs are perfec
- Text track (subtitle/middle): Conceptually perfect / every word checked against the script / perfect.
- Text track (subtitle/middle): the / transcript / the video is. / audibly
- [Muse review] Real selfie footage: natural skin, hair and mouth motion, photographic background
- [Muse review] Native 30fps, no duplicate frames, no AIGC marker

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 65%, AI avatar (talking head) 10%, AI-generated video 10% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 8% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.09, 106 colours, 26% flat blocks
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (100% of the duration): common in straight-from-phone footage, but generators can output 30fps and frame interpolation leaves no duplicates, so this is weak evidence
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); it can also be remade with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: James selfie close-up in a blue selection box, a white window above with a blue audio waveform and two lines of text
  - Image-to-video motion prompt: Face steady; 'audibly' pops huge in white on blue
  - Full video prompt: Waveform sits still; James talks; caption words highlight below

</details>

<details class="ref"><summary>#8 00:31.067–00:32.833 · code / template render; brings in real material (UI screenshot)</summary>

![shot_008](shots/shot_008.jpg)

**Visible on screen** (check against the frames)
- Picture: The prompt.txt document again; 'please sample, view and critique' with the blue highlight moving down the list.
- Text on objects in the scene (not subtitles): video., 5
- Text track (text in the picture/bottom): please sample / view and / view and critique
- Text track (text in the picture/middle): link. / To validate that your outputs are perfec
- Text track (text in the picture/middle): please make sure that the transcript of / the video is audibly and conceptually. / the video is audibly and conceptually
- Text track (text in the picture/middle): perfect. / Please sample, / view and critique a high. / Please sample, view and
- [Muse review] Real text-editor window, prompt.txt, readable monospace text with blue highlights
- [Muse review] Same document as shot 006, scrolled further

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 82%, 3D render 8%, AI-generated video 4% (fused_agent)
- Material: mixed (includes real material): UI screenshot
  - UI screenshot: a light UI panel holding 18 text items (18 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - On a light ground the dark part is almost all thin lines / dots (only 22% shade gently): line art, generative strokes or dot graphics, not a shaded photo or 3D surface
  - Rendered texture: 37% flat colour blocks, 95% of pixels use only 14 colours, 31% axis-aligned edges
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (100% of the duration): common in straight-from-phone footage, but generators can output 30fps and frame interpolation leaves no duplicates, so this is weak evidence
  - Nearly colourless frame (saturation 0.03) with only 14 colours: a flat UI / document picture, not a shaded 3D render

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed; real material the user must supply: UI screenshot (part of the frame x0% y0% w100% h74%)
  - First-frame image prompt: Full-screen text editor window with the numbered prompt list, huge bold caption words below
  - Image-to-video motion prompt: Highlight sweep synced to speech
  - Full video prompt: Blue highlight moves down the list as the voiceover reads

</details>

<details class="ref"><summary>#9 00:32.833–00:36.633 · live action + code / editor overlays (text labels, subtitles, title); brings in real material (live footage)</summary>

![shot_009](shots/shot_009.jpg)

**Visible on screen** (check against the frames)
- Picture: Face in the selection box under a grid of phone frames; 'a high density of frames from any big moments where there's editing in the video'.
- Acting: energetic and confid (strong) · direct to camera, fast speech, expressive eyebrows and smile; delivery: fast energetic male voiceover, single speaker
- Camera / lighting: close-up; handheld; backlit / background brighter than subject; key light frame left, three-quarter front; lighting ratio about 1.9:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text on objects in the scene (not subtitles): video.
- Text track (text/bottom): please
- Text track (subtitle/middle): a high / of / frames / from
- Text track (subtitle/middle): every key moment, frame by frame / perfect.
- Text track (subtitle/middle): link. / To validate that your outputs are perfec
- [Muse review] Real selfie footage: natural skin and hair, photographic background
- [Muse review] Phone grid above is a real screenshot of video frames

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 66%, screen recording / screenshot 7%, AI-generated video 7% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 9% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.09, 92 colours, 23% flat blocks
  - Per-frame sharpness oscillates periodically (period None frames, correlation 0.00) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); it can also be remade with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: James selfie close-up in a blue selection box, a grid of phone frames above him on the graph-paper grid
  - Image-to-video motion prompt: Face steady; caption words pop in sync with speech
  - Full video prompt: James talks; the frame grid stays; caption words highlight below

</details>

<details class="ref"><summary>#10 00:36.633–00:39.733 · code / template render; brings in real material (UI screenshot)</summary>

![shot_010](shots/shot_010.jpg)

**Visible on screen** (check against the frames)
- Picture: The prompt.txt document again; 'please hill climb the visual and audio aspects of this video'.
- Text on objects in the scene (not subtitles): video.
- Text track (text in the picture/bottom): please / hill / climb / the visual
- Text track (text in the picture/middle): link. / To validate that your outputs are perfec / 58
- Text track (text in the picture/middle): please make sure that the transcript of / the video is audibly and conceptually / the video is audibly and conceptually.
- Text track (text in the picture/middle): perfect. / Please sample, view and critique a high / Please sample, view and critique a high.
- [Muse review] Real text-editor window, prompt.txt, readable monospace text with blue highlights
- [Muse review] Same document as shots 006 and 008

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 77%, 3D render 11%, AI-generated video 4% (fused_agent)
- Material: mixed (includes real material): UI screenshot
  - UI screenshot: a light UI panel holding 17 text items (17 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - On a light ground the dark part is almost all thin lines / dots (only 22% shade gently): line art, generative strokes or dot graphics, not a shaded photo or 3D surface
  - Rendered texture: 36% flat colour blocks, 95% of pixels use only 16 colours, 31% axis-aligned edges
  - The whole file is native 30fps and photographic shots carry no 24fps-source duplicate frames (100% of the duration): common in straight-from-phone footage, but generators can output 30fps and frame interpolation leaves no duplicates, so this is weak evidence

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed; real material the user must supply: UI screenshot (part of the frame x0% y0% w100% h74%)
  - First-frame image prompt: Full-screen text editor window with the numbered prompt list, huge bold caption words below
  - Image-to-video motion prompt: Highlight sweep synced to speech
  - Full video prompt: Blue highlight moves down the list as the voiceover reads

</details>

<details class="ref"><summary>#11 00:39.733–00:43.267 · live action + code / editor overlays (subtitles, text labels, title); brings in real material (live footage)</summary>

![shot_011](shots/shot_011.jpg)

**Visible on screen** (check against the frames)
- Picture: Face in the selection box under a black 'Edit quality' card; the number climbs 58 to 100 and a blue 5-bar chart rises; 'through multiple iterations until you verify the entire video is perfect'.
- Acting: energetic and confid (strong) · direct to camera, fast speech, expressive eyebrows and smile; delivery: fast energetic male voiceover, single speaker
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); backlit / background brighter than subject; key light frame left, three-quarter front; lighting ratio about 1.9:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text track (subtitle/middle): through multiple / iterations / until / you verify
- Text track (text/middle): 100
- Text track (title/top): Edit quality / ite
- Text track (title/top): 67 / 76 / 84 / 100
- [Muse review] Real selfie footage: natural skin and hair, photographic background
- [Muse review] The black 'Edit quality' card with the rising number and bar chart is a code-rendered overlay on top of the live footage

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 43%, code / template render 15%, 3D render 13% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 8% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.08, 92 colours, 30% flat blocks
  - Per-frame sharpness oscillates periodically (period None frames, correlation 0.00) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); it can also be remade with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: James selfie close-up in a blue selection box, a black rounded card above with a big white number and a blue bar chart
  - Image-to-video motion prompt: Number ticks up fast, bars grow left to right, then hold at 100
  - Full video prompt: The number counts up 58 to 100 and the bars rise as the voiceover says 'through multiple iterations'

</details>

<details class="ref"><summary>#12 00:43.267–00:44.700 · code / template render; brings in real material (screen recording, UI screenshot)</summary>

![shot_012](shots/shot_012.jpg)

**Visible on screen** (check against the frames)
- Picture: Blue transcript lines fill the frame; 'please just try this once' with 'once' white on blue.
- Text track (text in the picture/bottom): please just / this
- Text track (text in the picture/middle): link. / To validate that your outputs are perfec
- Text track (text in the picture/middle): please make sure that the transcript of / the video is audibly and conceptually
- Text track (text in the picture/middle): perfect. / Please sample, view and critique a high / Copied / Please samp
- [Muse review] Flat blue highlighted transcript lines on white: template-rendered text, no geometry, lighting or depth, so not 3D
- [Muse review] Lines are a real transcript text UI, but the shot as composed is flat rendered text on a card

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 72%, 3D render 10%, screen recording / screenshot 6% (fused_agent)
- Material: mixed (includes real material): screen recording, UI screenshot
  - screen recording: a light UI panel holding 18 text items (17 of them small type)
- Basis (tool measurements, not necessarily visible to the eye):
  - Rendered texture: 29% flat colour blocks, 95% of pixels use only 42 colours, 45% axis-aligned edges
  - Per-frame sharpness oscillates periodically (period 4 frames, correlation 0.09) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed; real material the user must supply: screen recording (part of the frame x0% y0% w100% h74%), UI screenshot (part of the frame)
  - First-frame image prompt: Full-screen white card with blue highlighted transcript lines, huge bold caption words below
  - Image-to-video motion prompt: Static hold; caption pop
  - Full video prompt: Highlight sits on the current line; caption words pop in below

</details>

<details class="ref"><summary>#13 00:44.700–00:47.633 · live action + code / editor overlays (text labels, subtitles, static graphics); brings in real material (live footage)</summary>

![shot_013](shots/shot_013.jpg)

**Visible on screen** (check against the frames)
- Picture: Face in the selection box with a hand raised, under a row of blue icons; 'literally just supply the inputs and the prompt and let it loop'.
- Acting: energetic and confid (strong) · direct to camera, fast speech, expressive eyebrows and smile; delivery: fast energetic male voiceover, single speaker
- Camera / lighting: close-up; fixed camera (tripod / mount / on the desk); backlit / background brighter than subject; key light frame left, three-quarter front; lighting ratio about 1.9:1 (0.9 stops); soft light (wide lit-to-shadow ramp)
- Text track (text/bottom): if you're
- Text track (subtitle/middle): literally just / hiddns / supply the inputs / and the prompt
- Text track (subtitle/middle): Link / Raw video / Prompte / Prompt
- Text track (text/middle): D
- [Muse review] Real selfie footage: natural skin, hair and hand gesture, photographic background
- [Muse review] Native 30fps, no duplicate frames

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 46%, AI avatar (talking head) 16%, AI-generated video 16% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - A face covers 8% of the frame and appears in 100% of sampled frames: a close-up of a person, flat colour blocks mostly come from walls / clothing, rendered-texture cues down-weighted
  - Photographic texture: noise σ=0.08, 105 colours, 26% flat blocks
  - Per-frame sharpness oscillates periodically (period 2 frames, correlation 0.01) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI
  - 100% of sampled frames show a frontal face on a fixed camera, voice on the audio track

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); it can also be remade with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: James selfie close-up in a blue selection box, a row of blue icons above him on the graph-paper grid
  - Image-to-video motion prompt: Face steady; caption words pop in sync with speech
  - Full video prompt: James talks and gestures with one hand; caption words highlight below

</details>

<details class="ref"><summary>#14 00:47.633–00:52.700 · live action + code / editor overlays (text labels); brings in real material (live footage)</summary>

![shot_014](shots/shot_014.jpg)

**Visible on screen** (check against the frames)
- Picture: Full-screen face close-up, handheld; 'send this video to Claude, prompt in writing, just comment VIDEO, follow so it will reach you'.
- Acting: energetic and confid (strong) · direct to camera, fast speech, expressive eyebrows and smile; delivery: fast energetic male voiceover, single speaker
- Camera / lighting: extreme close-up; handheld; three-quarter key + fill (standard set-up); key light frame left, three-quarter front; lighting ratio about 1.7:1 (0.8 stops); soft light (wide lit-to-shadow ramp)
- Text on objects in the scene (not subtitles): lazy, to, send, comment
- Text track (subtitle/bottom): lazy / to / send / send thisvideo
- Text track (text/middle): comment
- Text track (text/middle): VIDEO
- Text track (text/middle): and I'll send you the prompt
- [Muse review] Real selfie footage: natural skin texture, hair detail, slight handheld shake, room background with curtain
- [Muse review] Extreme close-up, warm indoor light, no morphing, no texture flicker, no duplicate frames

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: live action 78%, AI-generated video 7%, 3D render 4% (fused_agent)
- Material: the user's real material: live footage
- Basis (tool measurements, not necessarily visible to the eye):
  - Photographic texture: noise σ=0.48, 159 colours, 13% flat blocks
  - Per-frame sharpness oscillates periodically (period 2 frames, correlation 0.01) with no duplicate frames: frame interpolation / rate conversion, or just the rhythm of a re-encode (transcodes whose platform tags were stripped show it too); not enough on its own to call AI

- Remake: Source is live action: reshoot per the shooting plan (shot size / camera setup / lighting); it can also be remade with AI instead; real material the user must supply: live footage (whole frame)
  - First-frame image prompt: Full-screen handheld selfie close-up of James, warm indoor light, curtain behind him
  - Image-to-video motion prompt: Handheld drift; caption words scale-pop in
  - Full video prompt: James talks fast and direct to camera, slight handheld movement; caption words pop in below

</details>

<details class="ref"><summary>#15 00:52.700–00:54.367 · code / template render</summary>

![shot_015](shots/shot_015.jpg)

**Visible on screen** (check against the frames)
- Picture: End card: 'comment VIDEO and I'll send you the prompt' with a down arrow, on the light grid background.
- Text on objects in the scene (not subtitles): comment
- Text track (text in the picture/middle): comment
- Text track (text in the picture/middle): VIDEO
- Text track (text in the picture/middle): and I'll send you the prompt
- [Muse review] Static graphic card: 'comment VIDEO' in white on blue, small text and a down arrow
- [Muse review] No camera, no footage: a template-rendered end card

**How it was made, as inferred by the tools** (inferred, not seen)
- Inference: code / template render 87%, 3D render 3%, 2D animation 2% (fused_agent)
- Material: rendered by the creator
- Basis (tool measurements, not necessarily visible to the eye):
  - 80% of adjacent frames are exact duplicates, only local elements move (typical of template / motion-graphics animation, or a hold with local motion)
  - Rendered texture: 76% flat colour blocks, 95% of pixels use only 9 colours, 40% axis-aligned edges
  - 99% of background pixels never change frame to frame while local elements move: 2D compositing / code-driven motion graphics

- Remake: Code render: have a strong coding model (such as Claude Opus 5.5 or later, or the Gemini 4 series) rebuild it in code from the rhythm, key frames and layout, optionally on an HTML video framework such as HyperFrames or Remotion; 100% controllable, no video model needed
  - First-frame image prompt: Light graph-paper grid with a centered end card: 'comment' in black script, 'VIDEO' in white on a blue rounded bar, small text and a down arrow below
  - Image-to-video motion prompt: Static hold
  - Full video prompt: Card sits static; the video loops back to the hook

</details>

### Metadata clues

- Encoder: `AVC Coding`

### Notes

- Deterministic forensics is reliable on motion, whole-frame pan/zoom, rendered texture and 24→30 fps conversion; telling live action from AI from 3D needs image reading (a VLM or an AI assistant's review), and a look at the frames yourself.
- Platform transcoding usually strips metadata; missing metadata proves nothing.
- The full data is in `breakdown.json`; the package for models starts at `VIDEO.md`.

---

Made with [REA-VIDEO](https://github.com/JuneYaooo/rea-video) · https://github.com/JuneYaooo/rea-video
