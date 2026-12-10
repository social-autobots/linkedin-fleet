# 150. Mograph edit style: seven moves in After Effects

Class: Editing skill, a full build format. What it is: a motion graphics edit in a square comp, PNG cutouts in 3D space, drop shadows, bold text with one hollow word, shapes, blur, eased motion.

Source: YouTube tutorial "Mastering The Mograph Edit Style (Easy) | After Effects Tutorial" by jayd3nfx, https://www.youtube.com/watch?v=XLOwAihsftE, 8 minutes 11 seconds, analysed 10 Dec 2026, frames plus audio. Analysis: ~/workspace/video-editing-learn/youtube/jayd3nfx-Mastering The Mograph Edit Style (Easy) ｜ After Effects Tutorial-XLOwAihsftE-analysis.md
Owner: Alex (short-form, executes the build) → Vera (checker, checks each move is visible).
Date: 10 Dec 2026. Free only. No em dashes ever.

## The style, in my own words

One square comp, 1080 by 1080, clean white background. Real objects as transparent PNG cutouts, arranged in 3D space so there is real depth between them. Drop shadows ground each object. Bold text, one word hollowed out with a stroke. One or two simple shapes. Blur for extra depth. Snappy eased motion with motion blur. The example build is a travel theme: three suitcases and the words TIME TO TRAVEL. Seven moves, in order: colors, depth, drop shadows, graphs, text, shapes, blur.

## The seven moves

### 1. Colors

New comp, 1080 by 1080. Pick a palette before touching anything. The source shows nine palettes of five colors each, hex codes in the analysis. White is the recommended background, it looks clean. A solid background layer is the base. One palette per video, never mix palettes.

### 2. Depth

1. Find transparent PNG cutouts of real objects on Google image search. Any object works.
2. Import with Ctrl or Cmd plus I, or drag in. Scale down with S, rotate with R, until the flat arrangement already looks good.
3. Make every PNG layer 3D.
4. Switch the viewer to Left view so depth is visible from the side.
5. Push the layers apart in Z. First layer highest, second in the middle, third a little.
6. Add a null layer, make it 3D. Select the first layer, hold Shift, click the bottom layer, parent all of them to the null.
7. Press P on the null and move it. The whole arrangement scales in and the depth appears. Push the null further for more depth.

### 3. Drop shadows

Apply a Drop Shadow to each PNG. Tune it: raise Softness, drop Opacity a little, set Distance to an amount that fits the object size. Example values from the source: Opacity 50 percent, Direction 135 degrees, Distance 22.0, Softness 120, then tuned to Opacity 14 percent, Distance 38.0. Copy the effect to other layers with Ctrl or Cmd plus C and V, then change the Direction per layer so the shadows do not all fall the same way.

### 4. Graphs

Press P on the null to show Position. Set a Position keyframe at the start, move forward, set another. Highlight the keyframes, press F9 for Easy Ease. Open the Graph Editor, switch to the Speed Graph, drag the curve to shape the easing. Turn motion blur on. The slide-in is Position keyframes on the null, nothing fancier.

### 5. Text

1. New text layer, type the line. The source uses Nexa Heavy at 127 px, black fill.
2. Scale with S. Set the anchor point to the center so scaling and rotation stay centered.
3. Duplicate with Ctrl or Cmd plus D. Rotate the duplicate. Small rotations only.
4. Make one word hollow: double-click the text layer, add a Stroke, black, increase the stroke width until only the outline remains.
5. Parent all text layers to a new null at the top of the stack, make them 3D, move the block with P.
6. Motion blur on. Ease the text with the same graph method as move 4.
7. Opacity flicker fix: press U to reveal keyframes, delete the last few so the flicker stops where you want it.

### 6. Shapes

New solid layer, pick one strong color (red in the source). Add a shape from the shape tools menu: Rectangle, Rounded Rectangle, Ellipse, Polygon, Star. The source uses the Star Tool. Place the shape behind the layers it should sit behind. Turn anchor points off. Add a rotation keyframe. Add Trim Paths for a line that draws itself on. Play back and adjust by eye.

### 7. Blur

Add a blur effect to one layer for extra depth. One layer only, the blur is a depth cue, not a look. Then pre-compose the whole build.

## Rules

- One palette per video. White background unless the palette says otherwise.
- Every object gets a drop shadow, and every shadow gets its own direction.
- Depth must be visible from the side view before moving on. If the side view is flat, there is no depth.
- The hollow word is one word only. Two hollow words is a pattern, not an accent.
- Motion blur on for every move. Without it the eased motion looks stepped.
- The graph shapes the motion. Keyframes without easing are not finished.

## How it works per platform

- Instagram / TikTok / Shorts (Alex, 9:16): the style is built for square, crop the 1080 by 1080 comp to 9:16 by reframing the null, or rebuild the arrangement in a 1080 by 1920 comp with the same seven moves.
- YouTube long (Bella, 16:9): one mograph section per chapter, same seven moves, new objects per chapter.
- LinkedIn (Tyler): the finished frame is the post image, the seven moves are the carousel body, one move per slide.
- X (Steve): the finished frame is the post image, the depth step is the hook line.
- Clips (Carol): clip the depth reveal (move 2) and the text reveal (move 5) as standalone clips.

## PrimeTools note

The source video uses a helper script panel called PrimeTools, by Juan, who goes by Prime. Its buttons (SOL for solid, NUL for null, DSH for drop shadow, BLUR for blur, anchor point buttons, Center In Comp, Save Frame) are shortcuts for standard After Effects steps. The fleet has not checked its availability or price, and this skill does not depend on it. Manual equivalents: solid is Layer, New, Solid; null is Layer, New, Null Object; drop shadow is Effect, Perspective, Drop Shadow; blur is Effect, Blur and Sharpen; anchor point is the Pan Behind tool (Y). If PrimeTools is ever adopted, it only speeds up these steps, it does not change them.

## Checks before using

- Is the side view showing real depth between the objects?
- Does every object have a drop shadow with its own direction?
- Is exactly one word hollow?
- Are the keyframes eased in the Speed Graph, not linear?
- Is motion blur on?
- Is the blur on one layer only?

## What to avoid

- Do not skip the palette step and pick colors as you go. The video opens with colors for a reason.
- Do not parent objects to each other in a chain. Parent everything to one null.
- Do not hollow out more than one word.
- Do not put blur on every layer. One layer is depth, every layer is fog.
- Do not use a drop shadow with default settings. Untuned shadows look pasted on.
- Do not copy the suitcases. Copy the seven moves, use your own objects.

## What was NOT verified

- PrimeTools availability, price, and download source are not stated in the video and were not checked. The fleet has not installed it.
- The F9 Easy Ease step is inferred. The audio is unclear at that moment, and F9 is the standard shortcut.
- The DSH button is identified as drop shadow from the frame sequence, not from the voiceover naming it.
- Several palette hex codes are read from a single frame and marked approximate in the analysis.
- No view count for the source video was recorded. Use the technique because it is testable, not because of a number.
