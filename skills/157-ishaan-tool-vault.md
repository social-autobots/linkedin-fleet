# 157. The tool vault: 16 open-source repos for motion, 3D, and anti-slop design

Class: Reference skill, a tool catalogue. What it is: 16 open-source repositories, grouped by job, for agentic video pipelines, screen recording and motion engines, 3D worlds, and anti-slop design skills. The fleet's tool shelf for building videos in code.

Source: Ishaan Godha (@ai.with.ishaan), Google Doc "AI Motion, 3D & Design GitHub Vault", https://docs.google.com/document/d/1RyfU6lMK8hl_LbIN1rf2KiW_CBhNpu91G8JkDr0O4CU/edit, collected 10 Dec 2026 via the public export. This is the VIDEO comment DM resource from the Ishaan reel that never arrived overnight; Vedant opened the doc as a tab and the export worked. Archived copy: ~/workspace/video-editing-learn/tabs/ishaan-vault/doc.txt. The doc's own words are quoted in the table below where they are the best description; the groupings and the fleet notes are ours.
Owner: Alex (short-form, picks the tool per job) → Vera (checker, checks the repo is real before the fleet depends on it).
Date: 10 Dec 2026. All 16 are presented as free and open source in the doc. No em dashes ever.

## Section 1: AI launch films and agentic video pipelines

| # | Repo | What it is | Install, from the doc |
| --- | --- | --- | --- |
| 1 | huashu-motion, github.com/alchaincyf/huashu-motion | An agent skill that turns Claude Code or Codex into a commercial film director, planning storyboards, writing motion graphics in code, composing original instrumentals, and letting you click any frame to edit it. 30 second product promo films. | `npx skills add alchaincyf/huashu-motion` |
| 2 | HyperFrames, github.com/heygen-com/hyperframes | Open-source HTML-to-MP4 video engine and desktop studio app. Write HTML, CSS, GSAP, or Three.js animations with seekable timelines and render deterministic videos via coding agents or the Studio UI. | `npx hyperframes skills update` |
| 3 | OneTake, github.com/feitangyuan/onetake | Continuous-camera product launch film engine for coding agents. Rebuilds real UI in HTML and uses measured spring physics, 180-degree shutter motion blur, and reactive foley sound with zero hard cuts. | Not given in the doc |
| 4 | anything2explainer, github.com/Vincentwei1021/anything2explainer | A Claude Code / Codex skill that turns any topic, article, or document into a narrated, black-canvas motion-graphics explainer video (built on Remotion) with TTS voiceover, synced subtitles, and chapter progress bars. | Not given in the doc |
| 5 | Lemo Opuscar, github.com/lemomo-ai/lemo-opuscar | A programmable filmmaking style toolbox featuring 99 ready-made cinematic styles built purely in code without relying on generative video models. | Not given in the doc |

Fleet note: HyperFrames is the render engine behind skill 156 (Reel Style Match). anything2explainer is the explainer-film version of skill 151's Remotion workflow. Lemo Opuscar's count is 99 in this doc; the Skool guide recorded 66 for the same tool, a discrepancy already flagged in SOURCES-STATUS.md. Check the repo README before quoting a number.

## Section 2: Open-source video, screen recording, and motion engines

| # | Repo | What it is | Install, from the doc |
| --- | --- | --- | --- |
| 6 | Remotion, github.com/remotion-dev/remotion | The foundational React framework for creating programmatic videos, data-driven animations, and automated media pipelines using standard web technologies. | Not given in the doc |
| 7 | EffectCraft, github.com/effectcraft-app/effectcraft | A free, open-source After Effects alternative written from scratch in pure Rust, complete with 306 effects, keyframes, 3D cameras and lights, Puppet tools, Lottie export, and an MCP server for AI agents. | Not given in the doc |
| 8 | OpenScreen, github.com/getopenscreen/openscreen | Free, GPU-accelerated open-source screen recorder and product demo studio (an open-source alternative to Screen Studio) with motion blur, timeline speed ramping, annotations, and zero watermarks. | Not given in the doc |
| 9 | GSAP, github.com/greensock/GSAP | The industry-standard JavaScript animation library for high-performance timelines, scroll choreography, SVG morphing, and silky-smooth UI motion. | Not given in the doc |

Fleet note: Remotion is the engine in skill 151. GSAP is the motion library inside HyperFrames. OpenScreen is the free screen recorder for product demos. EffectCraft is the one to watch if After Effects is ever out of reach, but the fleet has not tested it.

## Section 3: 3D worlds, shaders, and generative pipelines

| # | Repo | What it is | Install, from the doc |
| --- | --- | --- | --- |
| 10 | MCP for Blender, github.com/ahujasid/mcp-for-blender | Model Context Protocol (MCP) bridge that lets Claude, Cursor, or Codex directly control Blender 3D, writing Python scripts, inspecting multi-angle renders, and pulling 3D assets to build scenes autonomously. | `uvx mcp-for-blender install-addon` |
| 11 | Three.js, github.com/mrdoob/three.js | The core WebGL/WebGPU 3D graphics library for rendering interactive 3D scenes, custom shaders, and spatial product showcases directly in the browser. | Not given in the doc |
| 12 | ComfyUI, github.com/Comfy-Org/ComfyUI | The most powerful open-source node-based GUI and backend for modular AI image, video, and audio generation workflows. | Not given in the doc |

Fleet note: MCP for Blender is the 3D version of the Higgsfield MCP in skill 152: an agent driving a creative tool through a connector. ComfyUI is GPU-heavy and not runnable on this VM, already flagged in SOURCES-STATUS.md.

## Section 4: Agentic design systems and anti-AI-slop UI skills

| # | Repo | What it is | Install, from the doc |
| --- | --- | --- | --- |
| 13 | OpenDesign, github.com/nexu-io/open-design | A local-first collaborative AI design workspace where humans and coding agents build prototypes, websites, slides, and motion backed by 151 modular DESIGN.md brand systems. | Not given in the doc |
| 14 | Impeccable, github.com/pbakaus/impeccable | A comprehensive design vocabulary and deterministic 62-rule "AI slop" detector for coding agents, giving you commands like /impeccable critique, audit, polish, and bolder to refine interfaces. | `npx impeccable install` |
| 15 | Taste Skill, github.com/Leonxlnx/taste-skill | Art direction and design-taste rules for coding agents that enforce editorial typography, balanced layouts, vetted imagery, and live browser checks instead of generic AI templates. | `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"` |
| 16 | Hallmark, github.com/Nutlope/hallmark | An anti-AI-slop landing page skill for Claude Code featuring 50 curated design themes, subject-matched photography, and multi-viewport visual linting. | `npx skills add nutlope/hallmark -g` |

Fleet note: this section is the design side of the slop test. Impeccable's 62-rule detector and the Taste Skill's live browser checks are the same idea as skill 64 (taste and craft) and the slop test, but written as tools. Use them to check a design, not to generate one.

## How to use this vault

- Pick by job, not by excitement. One tool, one job, one sentence (skill 151's rule). A repo with no job is decoration.
- Check the repo before depending on it: open the README, check the last commit, check the licence, check it runs on the machine you have. The fleet has not opened these 16 repos beyond this doc.
- Cheap path first: the free and open-source option is the default. A paid tool needs its own justification, not a place in this list.
- The doc also points to the curator: Instagram @ai.with.ishaan, free founder playbook at ai.ishaangodha.com, projects and writing at ishaangodha.com. The reel that shared this doc is https://www.instagram.com/p/DgQXYkcCiYm/.

## Checks before using

- Is the repo real, with a README and a recent commit?
- Does it run on this machine (no GPU needed, unless you have one)?
- Does it have a licence that allows your use?
- Is there a cheaper path already in the fleet that does the same job?

## What to avoid

- Do not install all 16. Install the one that does the job in front of you.
- Do not quote the doc's numbers (99 styles, 306 effects, 151 systems, 62 rules, 50 themes) without checking the repo. Counts change.
- Do not treat a skill install command as a tested install. `npx skills add` was not run for any of these by the fleet.

## What was NOT verified

- None of the 16 repos was opened or installed by the fleet. Descriptions and install commands are the doc's, not tested.
- Correction 10 Dec 2026: the overnight audio read gave huashu-motion as alchaincy and anything2explainer as VincentWen1021, both 404. The doc spells them alchaincyf (with f) and Vincentwei1021 (wei, not Wen). Both corrected names checked live and resolve. Skill 157 was fixed to the doc spellings; the staged clone copy must be re-synced before any push.
- The Lemo Opuscar count conflict (99 here, 66 in the Skool guide) is unresolved.
- The doc says "+10 more repos" behind the VIDEO comment in the reel. Those 10 are not in this doc. The doc has 16. Do not claim 26.
