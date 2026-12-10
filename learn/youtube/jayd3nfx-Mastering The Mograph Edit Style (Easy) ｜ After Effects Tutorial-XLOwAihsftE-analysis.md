# Mastering The Mograph Edit Style (Easy), After Effects Tutorial, jayd3nfx, analysis

Source: YouTube video https://www.youtube.com/watch?v=XLOwAihsftE, "Mastering The Mograph Edit Style (Easy) | After Effects Tutorial" by jayd3nfx. Sent to Vedant via Instagram DM and opened by him as a tab. Downloaded 10 Dec 2026.
File: ~/workspace/video-editing-learn/youtube/jayd3nfx-Mastering The Mograph Edit Style (Easy) ｜ After Effects Tutorial-XLOwAihsftE.webm (124 MB, webm)
Duration: 491.5 seconds, 8 minutes 11 seconds. Audio: mograph-audio.wav, transcribed with faster-whisper base model. Transcript: mograph-transcript.txt. Frames: one every 10 seconds (49 frames) plus detail frames at 0:45, 1:02, 4:15.
Analysed 10 Dec 2026, frames plus audio. No em dashes anywhere in this file.

## What the mograph edit style is

A motion graphics edit style popular on TikTok and Instagram. One square composition, 1080 by 1080, clean white background, isolated PNG cutouts of real objects arranged in 3D space with real depth between them, drop shadows grounding each object, bold typography with one word hollowed out, simple shapes, blur for extra depth, snappy eased motion with motion blur. The example in this video is a travel theme: three suitcases (red, blue, yellow) and the words TIME TO TRAVEL. The whole video is one build, start to finish, in After Effects, using a helper script panel called PrimeTools.

## The seven moves, in order

### 1. Colors, 0:52 to 1:25

New composition, 1080 by 1080. First tip: know what colors are aesthetically pleasing. He shows a card on screen, "AESTHETIC COLOR PALETTES", nine palettes of five colors each, with hex codes. White looks clean for mograph edits, so he uses white as the background. The solid is made with the SOL button in PrimeTools, and the color can be changed after.

Palettes from the frame at 1:02 (hex codes read from the frame, a few are approximate):

- Dark blues: 262842, 293961, 2C497F, 8B97BD, E3E4FA
- Peach and purple: FFCD82, FFB4A2, E5989B, A27CB8, B16EC7
- Sage and grey: 88A983, A3CCD0, E8F3F2, EDF6F9, A6A6A6
- Black and red: 000000, 800000, FF0000, F96868, F3D0D0
- Teal pastels: 75B8BF, B7DDDA, F2ECE1, FCDDD3, E6C4B7
- Pastel pink, yellow, blue: FFADAD, FFD6A5, FDFFB6, CAFFBF, 9BF6FF
- Teal, white, pink: 0D6D7B, 82BAC4, FAEFED, FFD4D1, E37C7B
- Peach, mauve, grey: FFC5A6, FDAC98, DC8E90, A97B82, 5B545F
- Green, pink, red: 137054, 54A7A2, E5E0E1, FE7383, D81334

### 2. Depth, 1:25 to 2:58

The effect came from TikTok. Find PNG cutouts with transparent backgrounds on Google image search, any object works. He uses suitcases: a red one, a blue one, a yellow one. Import with Ctrl or Cmd plus I, or drag the files into the project.

1. Scale the PNGs down and rotate them with R until the arrangement already looks good flat.
2. Make every PNG layer 3D (the 3D cube switch in the timeline).
3. Switch the viewer to Active Camera, then to Left view, so depth is visible from the side.
4. Push the layers apart in Z. First layer highest, second in the middle, third a little. From the front it looks flat, from the side the depth is obvious.
5. Add a null layer with the NUL button in PrimeTools and make the null 3D.
6. Select the first layer, hold Shift, click the bottom layer, then parent all of them to the null (the pickwhip to the null, or the Parent column).
7. Press P for Position on the null and move it, which scales the whole arrangement in, and the depth appears. Push the null up further for more depth.

Frame values seen at one moment: one layer at X 888.0, Y 540.0, Z 956.0. Layers in the timeline: Null 1, yellow suitcase PNG, suitcase parent PNG, pngtree 00609 PNG, Solid Layer (white background). The PNGs are parented to Null 1.

### 3. Drop shadows, 2:58 to 3:43

Click the DSH button in PrimeTools. No need to open the Effects panel. The Drop Shadow effect is applied. Then tune it: raise Softness, drop Opacity a little, set Distance to an appropriate amount. Values seen on screen at two moments: Opacity 50 percent, Direction 135 degrees, Distance 22.0, Softness 120; then Opacity 14 percent, Direction 135 degrees, Distance 38.0. The values change during the demo as he tunes them, so treat these as examples, not fixed settings.

Copy and paste the effect to the other layers with Ctrl or Cmd plus C and Ctrl or Cmd plus V, then change the Direction per layer so the shadows do not all fall the same way. He notes one layer did not really need a drop shadow, but he adds it anyway.

### 4. Graphs, 3:43 to 4:10

Press P on the null layer to show Position. Set a Position keyframe at the start, move forward in time, set another keyframe. Highlight the keyframes and press F9 for Easy Ease. The audio here is unclear, the transcript hears something like "F9", and F9 is the standard Easy Ease shortcut in After Effects, so this is marked as inferred, not clearly heard. Then open the Graph Editor, switch to the Speed Graph, and drag the curve to shape the easing. He asks the viewer, "do y'all like motion blur or no motion blur?", and enables motion blur on the layers. The slide-in is done with Position keyframes on the null, captioned on screen, "i made it slide in using position :)".

### 5. Text, 4:10 to 5:47

Right-click, new text, type "TIME TO TRAVEL". The font on screen is Nexa Heavy at 127 px. Make the fill black and scale up with S. Change the anchor point with the PrimeTools anchor buttons: any corner, or the center button (Center In Comp). Scale down slightly, it was too big. Duplicate with Ctrl or Cmd plus D, then rotate the duplicate. Duplicate TIME once more, then add TRAVEL as a separate layer.

Hollow out TRAVEL: double-click the text layer, add a Stroke, black, then increase the stroke width until the fill is gone and only the outline remains. At 4:15 the text layer shows Fill blue and Stroke 0 px, before he changes the fill to black per the voiceover, so the blue is a mid-step state, not the final look.

Create a new null layer from PrimeTools, put it at the top of the stack, parent all the text layers to it, make the text layers 3D, then move the whole text block with P. Add motion blur if wanted, it makes it look like a commercial. Go back to the graphs, add motion to the text, and match the graph shape to the point where there is more motion blur.

Opacity flicker fix: press U on the keyboard to reveal keyframes, then delete the last few keyframes so the flicker stops where he wants it. He also mentions adding a text expression and points to another video of his for that.

### 6. Shapes, 5:47 to 7:00

"What's a mograph edit without shapes." Add a new solid layer with the SOL button, change its color to red. Add a shape from the shape tools menu: Rectangle, Rounded Rectangle, Ellipse, Polygon, Star. He uses the Star Tool. Put the shape at the bottom of the layers he wants it behind, position it, turn the anchor points off. Add a rotation keyframe. Add Trim Paths for a line drawing effect, which he covered in another YouTube video of his, recommended in the voiceover. Then play back and play around, seeing what looks best.

### 7. Blur, 7:00 to 7:33

Last thing: adding blur for more depth. Click the BLUR button in PrimeTools on a layer. He says it added so much. Then pre-compose the whole thing (Pre-compose, or the Pre button in the panel, partially visible in frame).

### Outro, 7:33 to 8:11

Thank you for watching, thank you for 9,000 subscribers, at 9.5k now, almost at 10k. Thanks to Juan for letting him use the tools. Sign-off: "I love you", which he calls corny.

## PrimeTools, the helper panel

PrimeTools is a script panel for After Effects by Juan, who goes by Prime. Jayden says Juan texted him back and let him use it. The panel is docked on the right side of After Effects in the video. It is not a built-in After Effects feature. Availability and price are not stated in the video, and the fleet has not checked them. Do not assume it is free.

Buttons seen on the panel, top to bottom:

- Anchor point buttons: nine small icons for the corners, edges, and center, plus a "Center In Comp" button and a "Save Frame" button.
- Row 1: FRZ, FIT, DSH, ADJ, MIR
- Row 2: SOL, SHA, NUL, CAM, HUE
- Row 3: FILL, TINT, BLUR, LUM, CURV

Confirmed by the video: SOL creates a solid layer, NUL creates a null layer, DSH applies a drop shadow, BLUR applies a blur effect, the anchor buttons move the anchor point, Center In Comp centers the anchor point in the composition. The other buttons (FRZ, FIT, ADJ, MIR, SHA, CAM, HUE, FILL, TINT, LUM, CURV) are only seen as labels. Their functions are not demonstrated or named in the video, so they are not defined here. Do not guess them from the labels.

Manual After Effects equivalents, for when PrimeTools is not available: solid is Layer, New, Solid; null is Layer, New, Null Object; drop shadow is Effect, Perspective, Drop Shadow; blur is Effect, Blur and Sharpen; anchor point is changed with the Pan Behind tool (Y) or the Anchor Point properties; graphs are F9 plus the Graph Editor. These equivalents are standard After Effects, not claims from the video.

## Exact values seen on screen

- Composition: 1080 by 1080, square. Timeline frame rate reads 23 fps.
- Background: white solid.
- Text: Nexa Heavy, 127 px, fill changed to black, stroke black for the hollow word. Position 540, 540 at center.
- Drop shadow, moment one: Opacity 50 percent, Direction 135 degrees, Distance 22.0, Softness 120. Moment two: Opacity 14 percent, Direction 135 degrees, Distance 38.0.
- One layer position at one moment: X 888.0, Y 540.0, Z 956.0.
- Layers: T (text), Null 1, yellow suitcase PNG, suitcase parent PNG, pngtree 00609 PNG, Solid Layer. PNGs parented to Null 1.
- Colors: nine palettes of five, listed above in section 1.

## What was NOT verified

- PrimeTools availability, price, and download source are not stated in the video and were not checked. The fleet has not installed it.
- The F9 Easy Ease step is inferred. The audio is unclear at that moment, and F9 is the standard shortcut, but the video does not show the key press clearly.
- The DSH button is identified as drop shadow from the frame sequence (cursor on DSH while the Drop Shadow effect is applied), not from the voiceover naming it.
- Several palette hex codes are read from a single frame and marked approximate.
- The font is Nexa Heavy as shown in the Character panel, but the video never says the font name out loud.
- No view count for the video was recorded. Use the technique because it is testable, not because of a number.
- The transcript is faster-whisper base model. Some lines are garbled, notably the opening 0 to 14 seconds. Quoted lines above are from the transcript where clear, and from the frames where the transcript is unclear.
