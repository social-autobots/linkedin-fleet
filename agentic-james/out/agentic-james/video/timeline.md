---
videomd: 1
part: timeline
shots: 15
tokens: 1492
---

# Timeline

One shot per line: `#<n> start-end (s) | key value | …`. A key ending in `~` is the tools' inference; keys without it are visible on screen or measured directly.
`story` job in the story and the point · `seen` what is on screen · `act` acting (emotion, strength, face) · `camera` camera move · `overlay` overlays · `made~` how it was made (inferred) · `material~` where the material came from (inferred) · `remake` remake route · `flag` needs a second look
Full detail for a shot is in `video/shots/<n>.md` (e.g. `video/shots/07.md`).

```videomd-timeline
#01 0.0-3.6 | story grab attention, The hook promises a secret no cr… | seen Hook: title card 'The secret to editing with Claude' above a… | act energetic and confid (strong) · direct t… | camera static (subject moves) | overlay text, subtitle, title | made~ live action 67% · runner-up AI avatar (talking head) 10% | material~ the user's real material: live footage | remake reshoot · S1
#02 3.6-6.7 | story Proof that the method starts from reels that are… | seen Two phone mockups side by side showing reels labelled 'Alrea… | camera smooth move | made~ code / template render 55% · runner-up 3D render 38% | material~ mixed (includes real material): UI scree… | remake code render · Part 1 | flag low confidence
#03 6.7-9.3 | story Step 1 of the workflow: find a video whose style… | seen Face in the blue selection box under a 'saved reels' window;… | act energetic and confid (strong) · direct t… | camera smooth move | overlay subtitle, title | made~ live action 49% · runner-up AI-generated video 17% | material~ the user's real material: live footage | remake reshoot · S1 | flag low confidence
#04 9.3-13.6 | story Step 2: open Claude Code with the best model. | seen Step 2: a dark Claude Code terminal fills the frame; caption… | camera static | made~ code / template render 60% · runner-up 3D render 33% | material~ rendered by the creator | remake code render · Part 2
#05 13.6-21.3 | story add information, The one-line action: drop the r… | seen Face in the selection box under a chat window; 'literally ju… | act energetic and confid (strong) · direct t… | camera smooth move | overlay subtitle, title, styled text | made~ live action 49% · runner-up AI-generated video 17% | material~ the user's real material: live footage | remake reshoot · S1 | flag low confidence
#06 21.3-27.9 | story Step 3: the exact 4-step prompt, shown as a real… | seen Step 3: the prompt.txt document full screen; the 4 numbered … | camera static | made~ code / template render 72% · runner-up 3D render 13% | material~ mixed (includes real material): UI scree… | remake code render · Part 3
#07 27.9-31.1 | story Verification step: the transcript check proves t… | seen Face in the selection box under a 'transcript check' window … | act energetic and confid (strong) · direct t… | camera static | overlay text, subtitle, title | made~ live action 67% · runner-up AI avatar (talking head) 10% | material~ the user's real material: live footage | remake reshoot · S1
#08 31.1-32.8 | story add information, The prompt continues: sample th… | seen The prompt.txt document again; 'please sample, view and crit… | camera smooth move | made~ code / template render 82% · runner-up 3D render 8% | material~ mixed (includes real material): UI scree… | remake code render · Part 4
#09 32.8-36.6 | story add information, Why the prompt works: it sample… | seen Face in the selection box under a grid of phone frames; 'a h… | act energetic and confid (strong) · direct t… | camera handheld shake | overlay text, subtitle, title | made~ live action 69% · runner-up screen recording / screenshot 7% | material~ the user's real material: live footage | remake reshoot · S1
#10 36.6-39.7 | story add information, The last prompt step: hill clim… | seen The prompt.txt document again; 'please hill climb the visual… | camera static | made~ code / template render 77% · runner-up 3D render 11% | material~ mixed (includes real material): UI scree… | remake code render · Part 5
#11 39.7-43.3 | story The payoff proof: edit quality climbs to 100 bec… | seen Face in the selection box under a black 'Edit quality' card;… | act energetic and confid (strong) · direct t… | camera static | overlay subtitle, text, title | made~ live action 44% · runner-up code / template render 15% | material~ the user's real material: live footage | remake reshoot · S1 | flag low confidence
#12 43.3-44.7 | story deliver the conclusion, The dare: just try this … | seen Blue transcript lines fill the frame; 'please just try this … | camera smooth move | made~ code / template render 87% · runner-up 3D render 10% | material~ mixed (includes real material): screen r… | remake code render · Part 6
#13 44.7-47.6 | story add information, The loop: supply the inputs and… | seen Face in the selection box with a hand raised, under a row of… | act energetic and confid (strong) · direct t… | camera static (subject moves) | overlay text, subtitle, graphic | made~ live action 48% · runner-up AI avatar (talking head) 16% | material~ the user's real material: live footage | remake reshoot · S1 | flag low confidence
#14 47.6-52.7 | story The CTA: comment VIDEO to get the prompt in writ… | seen Full-screen face close-up, handheld; 'send this video to Cla… | act energetic and confid (strong) · direct t… | camera handheld shake | overlay text | made~ live action 80% · runner-up AI-generated video 7% | material~ the user's real material: live footage | remake reshoot · S1
#15 52.7-54.4 | story End card repeats the CTA so the loop closes on t… | seen End card: 'comment VIDEO and I'll send you the prompt' with … | camera static | made~ code / template render 93% · runner-up 3D render 3% | material~ rendered by the creator | remake code render · Part 7
```
