# Art styles + animation — stylised looks and motion graphics

Class: Motion skill — how a video gets a look (art style) and how it moves (animation), without a template pack.
Source: research 8 Dec 2026 — verified repos (each opened on github.com 8 Dec 2026): TachibanaYoshino/AnimeGANv3, Doubiiu/ToonCrafter, Comfy-Org/ComfyUI, motion-canvas/motion-canvas, greensock/GSAP, xinntao/Real-ESRGAN. Plus existing: ManimCommunity/manim, lemomo-ai/lemo-opuscar, patch-gg/pixelfx, pmndrs/react-three-rapier, Vincentwei1021/video-shotcraft. Search-found only (not verified): Doubiiu/MotionCanvas (different project — do not confuse with motion-canvas), phantomtonyt/motion-design-skills, FenomanSKY/Gainmotion, Lottie, Rive, p5.js, theatre.js, EbSynth.
Owner agents: Alex (short-form — owns motion) → Bella (long-form) → Wren (Writer — picks the style that fits the idea).
Date: 8 Dec 2026. Free-only; nothing installed.

## Art styles — the looks

- **AnimeGANv3** (`TachibanaYoshino/AnimeGANv3`, 2,058 stars, no open licence on the page) — turns photos/video into anime (Ghibli, Shinkai, Disney, Pixar, comic, sketch, 8-bit) via ONNX models — use it for a stylised anime look; free for non-commercial only, commercial use needs authorisation; tiny model 2.4 MB, ~50 fps on iPhone 14 at 512×512.
- **ToonCrafter** (`Doubiiu/ToonCrafter`, 6,085 stars, Apache-2.0 code) — generative cartoon interpolation: two cartoon keyframes/sketches → 16-frame (~2s, 512×320) video; also sketch colourisation — use it to animate between two cartoon frames, not as a general style filter; GPU-heavy (~24 GB on A100, community reports ~10 GB); checkpoint is CC BY-NC per secondary source.
- **ComfyUI** (`Comfy-Org/ComfyUI`, 150,501 stars, GPL-3.0) — node-graph GUI/API/backend for diffusion models — use it as the hub for style transfer and video stylisation via custom nodes (including ToonCrafter/AnimeGAN nodes), plus upscaling, frame interpolation, segmentation, depth — core free and runs fully offline; partner nodes give access to paid closed models (not used); GPU-heavy (claims as low as 4 GB VRAM, practical video work needs much more); has its own MCP (Comfy MCP) for driving it from an MCP client.
- **VHS / retro / film grain** — no dedicated repo verified; ffmpeg filters are the route, not a repo. Do not list a VHS repo as verified until one is opened and checked.
- **Real-ESRGAN** (`xinntao/Real-ESRGAN`, 38,041 stars, BSD-3-Clause) — practical blind super-resolution for images + video (AnimeVideo-v3 model, x4plus) — use it to upscale low-res footage; GPU recommended, but portable NCNN-Vulkan executables exist (no Python/CUDA needed); do NOT use `face_enhance` (GFPGAN) on anime content.

## Animation — the motion

- **Motion Canvas** (`motion-canvas/motion-canvas`, 20,835 stars, MIT) — TypeScript library + real-time editor for programmatic vector animations, designed to sync with voiceovers — use it for explainer diagrams, kinetic type, animated charts; `npm install`, no GPU/model/API key. **Do not confuse with `Doubiiu/MotionCanvas`** (SIGGRAPH 2025 image-to-video motion) — different project, not verified here.
- **GSAP** (`greensock/GSAP`, 32,030 stars, GreenSock "no charge" licence, free including all bonus plugins) — framework-agnostic JavaScript animation library — use it to animate CSS, SVG, canvas, colours, motion paths; ScrollTrigger for scroll-based animation, SplitText for kinetic typography; the motion engine behind Remotion-style and AutoClip GSAP templates; `npm install gsap`, zero dependencies; for video it must be rendered via a browser/Remotion pipeline, not a standalone editor.
- **Manim** (already in the engine) — precise animated maths, charts, diagrams in Python — use it for diagrams that must be exact.
- **Lemo Opuscar** (already in the engine) — a whole stylised short film in code from film styles — use it for a full stylised film, not for one graphic. Note: SKILL.md says 99 film styles; the Skool guide (skill 35) says 66. Discrepancy flagged — check the repo README before quoting a number.
- **pixelfx** (already in the engine) — 244 small code-drawn pixel art effects for fire, explosions, weather, transitions — use it for punchy transitions.
- **Video ShotCraft** (already in the engine) — cinematic product promos with 124 shot recipes — use it for product promos.
- **React Three Rapier** (already in the engine) — realistic 3D physics for falling/bouncing/colliding objects — use it only for a 3D physics moment.

## Motion principles (from skill 34 — apply to every animation here)

Bigger moves take longer (but not proportionally); fast out of the gate, then a long settle; things overshoot a little and settle back; parts arrive one after another, 2–4 frames apart; long moves travel on an arc; exits are about 40% faster; it lands, then holds still so you can read it. Vibe-coded motion is everything moving at the same speed, in straight lines, landing on the same frame — that is what these rules fix.

## How to pick a style

1. The idea picks the style, not the other way round. A diagram idea gets Manim/Motion Canvas. A story idea gets Lemo/ToonCrafter. A product idea gets ShotCraft/GSAP.
2. One style per video. Two styles in one video looks like two videos stitched together.
3. Style is a step in the pipeline (skill 57, step 7), not the whole video. Apply it, then check: does the idea still land? If the style hides the idea, cut the style.
4. Commercial-use check before any stylised output ships: AnimeGANv3 (non-commercial only), ToonCrafter checkpoint (CC BY-NC per secondary source), ComfyUI (GPL-3.0 — check what GPL means for your output before commercial use).

## Checks before using

- GPU reality: ComfyUI video work, ToonCrafter, Real-ESRGAN video need a GPU this VM does not have. CPU-safe on this VM: Motion Canvas, GSAP (via browser render), Manim, pixelfx, ffmpeg filters, AnimeGANv3 tiny ONNX model.
- Lottie, Rive, p5.js, theatre.js, EbSynth were not checked in this session — do not list them as verified.
- Never apply a style that hides the idea. Never mix two styles in one video without Vedant's yes.
