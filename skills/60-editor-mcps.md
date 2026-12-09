# Editor MCPs, Premiere Pro, DaVinci Resolve, Blender, CapCut, Comfy

Class: System skill, the map of MCPs that let a language model drive a real editor, what each can and cannot do, and what it costs.
Source: research 8 Dec 2026, verified repos (each opened on github.com 8 Dec 2026): ahujasid/blender-mcp, samuelgursky/davinci-resolve-mcp, leancoderkavy/premiere-pro-mcp, bchenner/capcut-mcp. Search-found only (not verified): kingjamesch/davinci-resolve-mcp, datacg/davinci-resolve-mcp-plus, compimprove/adobe-premiere-mcp, antipaster/Adobe-Premiere-Pro-MCP, ayushozha/AdobePremiereProMCP, AJSMonty/adobe-mcp, LogicCuteGuy/capcut-mcp, AiPersonacademy/capcut-mcp, JmsLdrn/capcut-mcp.
Owner agents: Alex (short-form, owns editor MCPs) → Bella (long-form) → Vera (Checker, verifies the connection before any edit).
Date: 8 Dec 2026. Free-only for the MCPs themselves; the editors they drive may be paid, see each entry. Nothing installed.

## The rule first

An MCP drives software Vedant already has. It does not remove the software's cost. On this VM, none of Premiere Pro, DaVinci Resolve, or Blender is installed, the code/ffmpeg path (Remotion, HyperFrames, Manim, ffmpeg) is the working path until an editor is installed with Vedant's yes. Verify the connection before any edit (`verify_premiere_connection` or the equivalent), never edit blind.

## Blender MCP, verified

- **Repo:** `ahujasid/blender-mcp`, **renamed: the PyPI package is now `mcp-for-blender`, `uvx mcp-for-blender` still works with the old config.** https://github.com/ahujasid/blender-mcp, 37,928 stars, GPL-3.0. PyPI `mcp-for-blender` latest 2.5.0 (4 Dec 2026). Repo rename confirmed live 9 Dec 2026, see skill 71.
- **What it does:** two parts, Blender addon (socket server) + MCP server. Create/modify/delete objects, materials/colours, camera moves, execute Blender Python directly, visual verification (multi-angle/wireframe/X-ray renders), Poly Haven / Sketchfab / Poly Pizza free assets.
- **Needs:** Blender 3.0+, Python 3.10+, `uv`.
- **Free/paid:** core free. Premium (paid, via mcp-for-blender.com) covers Meshy, Tripo, Hunyuan3D, Hyper3D Rodin, World Labs worlds, Nano Banana images, MiniMax H3 video, **not used (free-only rule)**. Not affiliated with Blender Foundation.
- **Cannot:** do AI 3D/image/video generation for free.

## DaVinci Resolve MCP, verified

- **Repo:** `samuelgursky/davinci-resolve-mcp`, https://github.com/samuelgursky/davinci-resolve-mcp, 4,663 stars, MIT, v5.14.30 (was v5.14.23, updated 9 Dec 2026, see skill 71).
- **What it does:** `npx davinci-resolve-mcp setup` (npm launcher + Python installer, creates venv, configures Claude Desktop/Code, Cursor, VS Code, etc.). 37 compound tools (default) / 390 granular tools (`--full`) + optional 18-tool advanced offline server (reads/edits `.drp/.drt/.drx` files without Resolve running). Covers editing, media pool, render, markers, grading, Fusion, Fairlight, project lifecycle, source-safe media analysis.
- **Needs:** Resolve Studio for external scripting (Preferences > General > External scripting to Local). Free edition: external scripting is gated by Blackmagic; in-app bridge works through Workspace > Scripts on free 21.0.x (validated free 21.0.3.7 macOS, Studio 19.1.3.7); Resolve 21.1 moved Python scripting to Studio, so treat the bridge as a 21.0.x path until measured.
- **Free/paid:** MCP free. Resolve Studio is the paid gate for full scripting.
- **Alternatives (search-found only, not verified):** `kingjamesch/davinci-resolve-mcp` (33 tools, Lua bridge, macOS, free Resolve 21.1.2), `datacg/davinci-resolve-mcp-plus` (137 tools, Windows, free Resolve 21.2, builds on kingjamesch).

## Premiere Pro MCP, verified

- **Repo:** `leancoderkavy/premiere-pro-mcp`, https://github.com/leancoderkavy/premiere-pro-mcp, 638 stars, MIT, v1.33.0 (was v1.32.0, updated 9 Dec 2026, see skill 71), created 27 Feb 2026, npm `premiere-pro-mcp`.
- **What it does:** independent, local-first MCP server for Premiere Pro via a CEP bridge (+ UXP bridge). 453 core tools (451 in default profile, 549 with a connected UXP bridge) across 72 modules: project management, timeline & editing, effects & colour, keyframes, export & encoding, source monitor/playback, media properties, sequence management, captions, transcript word edits, shorts intelligence, rhythm plans, MOGRT authoring, timeline QA, review handoffs.
- **Needs:** Node 20+, Premiere Pro 2020–2026 on Windows/macOS, CEP connector installed (`premiere-pro-mcp --install-cep`); verify with `verify_premiere_connection` before any edit.
- **Free/paid:** MCP free, MIT. **Premiere Pro itself is paid Adobe software, the MCP does not remove that cost.**
- **Cannot:** run without a paid Premiere install on the same machine; not official Adobe; other similarly-named packages exist, verify the npm package name is exactly `premiere-pro-mcp` from this repo.
- **Other Premiere MCPs (search-found only, not verified):** `compimprove/adobe-premiere-mcp` (284 tools), `antipaster/Adobe-Premiere-Pro-MCP` (170+ tools, Windows only), `ayushozha/AdobePremiereProMCP` (1,066 tool schemas), `AJSMonty/adobe-mcp` (72 tools across AE/Photoshop/Illustrator/Premiere/Character Animator + Blender/Substance).

## CapCut MCP, verified but very new / unproven

- **Repo:** `bchenner/capcut-mcp`, https://github.com/bchenner/capcut-mcp, **2 stars, 2 commits, MIT, created 11 Sep 2026.** Unchanged 9 Dec 2026, source read in full, see skill 71.
- **What it does:** 17 tools, writes CapCut Desktop `draft_content.json` directly (create draft, add clips, smart portrait cutout, karaoke word-by-word captions, punch zooms, music auto-ducking, −14 LUFS audio improve with fast DSP or Demucs neural mode, safe-zone lint, 540×960 proxy preview via ffmpeg).
- **Needs:** Python 3.10+, ffmpeg/ffprobe, CapCut Desktop (Windows or macOS).
- **Free/paid:** free.
- **Limits, experimental only:** cannot export/render itself, a human opens the draft in CapCut and exports; CapCut's draft format is proprietary/undocumented and can break on CapCut updates. Treat as an experiment, not a pipeline step.
- **Other CapCut MCPs (search-found only):** `LogicCuteGuy/capcut-mcp`, `AiPersonacademy/capcut-mcp`, `JmsLdrn/capcut-mcp`, not opened.

## Comfy MCP

- ComfyUI's own MCP drives ComfyUI from an MCP client (generate media, search models/nodes/templates, run workflows), local or cloud, via comfy.org, not a separate GitHub repo verified here. See skill 59 for ComfyUI itself.

## Which MCP when

- 3D scene / product shot → Blender MCP (free core, no paid editor needed, Blender itself is free).
- Colour + edit in one place, Studio available → DaVinci MCP.
- Timeline-heavy edit, Premiere already paid for → Premiere MCP.
- Quick mobile-style draft → CapCut MCP (experimental only).
- No editor installed → none of the above; use the code path (Remotion / HyperFrames / ffmpeg, skill 57).

## Update, 9 Dec 2026 research round (timeline editors an agent can actually drive)

- **ffmpeg-skill MCP** (kajisho5/ffmpeg-skill, ~15,015 stars, verified 8 Dec 2026 by mcpfieldguide): 41 FFmpeg tools with an MCP server for Claude Code/Cursor/Codex, cut, captions, silence removal, reframe, loudness, platform exports. No cloud, no API keys, free, self-hosted. Install: `npx ffmpeg-skill`. This is the working timeline path on this VM: it drives the ffmpeg we already have. Needs Vedant's yes to install.
- **AutoClip** (zhouxiaoka/autoclip, MIT, ~23,052 stars, v1.6.7, 2 Dec 2026): local-first OpusClip alternative, long video in, vertical shorts out (moment picking, 9:16 speaker-tracked crop, burned captions, cover, post text). MCP server: `claude mcp add autoclip -- uvx autoclip-mcp`. Zero-API-key mode exists (agent reads the transcript and plans cuts). Desktop builds are macOS Apple Silicon + Windows x64 only; Linux uses Docker or CLI. v1.6 adds an AI Style Cloner (extract a viral Short's typography/palette/motion into a reusable template) and a Studio editor (multi-scene timeline, undo/redo, Hook Studio for the first 3 seconds). Needs Python 3.10+, uv, ffmpeg. Moment picking needs an LLM key unless run in zero-key mode. Needs Vedant's yes to install.
- **OpenCut** (OpenCut-app/OpenCut, MIT, 100,120 stars, verified live 9 Dec 2026, see skill 71): the open-source CapCut alternative, timeline-based, multi-track, real-time preview, no watermarks, no subscription. Classic version runs at opencut.app (early beta, archived May 2026); a ground-up rewrite (Rust core, desktop/mobile/web, plugin system, MCP server, headless mode) is in progress at new.opencut.app. The MCP server is on the roadmap, NOT usable yet. Classic has no transitions yet and effects are blur-only. Verdict: use the browser version to learn the timeline feel; do not build the pipeline on it until the rewrite ships its MCP. Third-party lead, search-found only: `JXUE0/opencut-controller`, an MCP that patches the classic editor.
- **Concat** (jub0t, Rust, ~25,361 stars): open-source CapCut alternative with an MCP server built in, agent cuts clips, adds titles and captions, sets keyframes, exports video. Worth testing alongside OpenCut.
- **openmotion** (nexu-io, ~19,203 stars): open-source Claude Motion / CapCut alternative, turn a reference video into editable motion graphics with your brand kit, export MP4s for Shorts/Reels, 300+ Motion.md guides, 22 agents supported. Motion-graphics timeline, not a full NLE.
- **Premiere Pro MCP, second option** (hetpatel-11, via mcp.film): drives Premiere timelines, effects, and exports via a CEP bridge. Free. The verified one stays leancoderkavy/premiere-pro-mcp (453 tools); hetpatel-11 is listed, not verified.
- **DaVinci Resolve, official:** Blackmagic ships a DaVinci Resolve Studio MCP in Resolve Studio 21.1 (first-party, no third-party bridge). Studio is paid. Community bridge flamexnreal runs on the Free edition. The verified samuelgursky MCP stays the pick.
- **CapCut, official:** ByteDance ships no MCP. Only community servers exist (bchenner/capcut-mcp above, experimental). Treat CapCut as agent-unfriendly until that changes.
- **Hosted browser timelines (freemium, not free-only):** AskEditor and ChatCut offer hosted MCPs into browser timeline editors (real multitrack timelines, captions, motion graphics, MP4 export). Freemium, do not use without Vedant's yes on any paid tier.
- **The Instagram Edits app itself has no MCP and no public API for agents.** The closest agent-drivable equivalent of its timeline is AutoClip's Studio editor (local, free) or OpenCut's timeline (browser, free). That is the honest answer to "give me an Edits-like timeline I can drive": AutoClip Studio first, OpenCut second, ffmpeg-skill MCP underneath both.

## Checks before using

- Never install an MCP or an editor without Vedant's yes.
- Never edit through an MCP before verifying the connection.
- Never assume a similarly-named package is the verified one, check the repo URL and the npm name.
- After Effects MCP as a standalone repo was not verified in this session (likely via `AJSMonty/adobe-mcp`, search-only above), do not list it as verified.
