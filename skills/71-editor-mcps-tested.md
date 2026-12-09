# Editor MCPs tested on this VM: 9 Dec 2026

Class: System skill: the test record for skill 60. What each editor MCP actually does on this VM, what is blocked, and the exact commands to finish the test once approved.
Owner agents: Alex (short-form: owns editor MCPs) → Vera (Checker: re-verifies before first use).
Date: 9 Dec 2026, tested 04:30 to 04:35 IST. Free-only rule held throughout. No em dashes in this file.

## Test setup

- VM: Ubuntu, 4 CPUs, 8 GB RAM total, about 760 MB free at test time, 146 GB disk free, Python 3.12.3, Node 24.22.1, ffmpeg 8.1.2, git. No GPU. No editor installed (no Blender, no Premiere Pro, no DaVinci Resolve, no CapCut Desktop).
- Test files: `~/workspace/video-edits/podcast-clip/v2.mp4` (42.3 s, 5.3 MB) and `source.mp4` (92.8 MB).
- Method: every repo re-opened live on github.com on 9 Dec 2026. Registry versions checked read-only (`npm view`). CapCut MCP source read in full (draft builder, server, preview renderer). No live install or run happened in this pass, see the blocker below.

## Blocker that stopped the live runs

A runtime execution-risk check fired on the first `git clone` result and forbade running, installing, building, testing, importing, or loading the cloned code. So no MCP server was started and no live timeline action was driven in this pass. The clone itself sits untouched at `/tmp/capcut-mcp`. Everything below the table is verified from repo pages, registry metadata, and source reading, not from a live run. To finish the proof runs, Vedant (or the parent agent) must give an explicit go-ahead to run the cloned code, then run the commands in "Commands to finish the test".

Note: the loop expansion logged 9 Dec 04:27 IST says to connect Blender and Premiere Pro MCPs for a real editing timeline. That is a task instruction, not an answer to the runtime risk check, so it does not clear the blocker on its own.

## Result table

| Tool | Free? | Runs here? | What it can drive | Blocker if not | What machine it needs |
| --- | --- | --- | --- | --- | --- |
| Blender MCP (`mcp-for-blender`) | Yes, core free. AI 3D/image/video generation is Premium paid, not used. | Not yet tested live. Closest to yes. | 3D scenes, objects, materials, camera moves, Blender Python execution, multi-angle renders. Not a video timeline editor. It drives Blender scenes, not a Premiere style timeline. | Needs Blender itself, not installed. Download is 388 MB (Blender 5.3.0 Linux tarball). Live run blocked by the execution-risk check above. | Any machine with Blender 3.0+ and Python 3.10+. Headless `blender -b` should work on this VM once downloaded, CPU renders only, slow but possible. |
| Premiere Pro MCP (`premiere-pro-mcp`) | MCP free, MIT. Premiere Pro itself is paid Adobe software. | No. | Full Premiere timeline: 453 tools, sequences, clips, effects, colour, keyframes, captions, transcript word edits, export. | No Premiere Pro on this VM, and Premiere Pro is Windows/macOS only. The CEP bridge install (`premiere-pro-mcp --install-cep`) has no host to attach to here. | Windows or macOS machine with Premiere Pro 2020 to 2026 paid and installed, Node 20+. |
| CapCut MCP (`bchenner/capcut-mcp`) | Yes, MIT. | Not yet tested live. Closest to yes for a real timeline. | Writes CapCut Desktop `draft_content.json` directly: create draft, add video/audio clips, punch zooms, karaoke word-by-word captions, music auto-ducking, safe-zone lint, 540x960 proxy preview via ffmpeg. 17 tools. | Needs CapCut Desktop (Windows/macOS) to open the draft and export. The draft writing itself is pure Python plus ffmpeg and needs no CapCut. Live run blocked by the execution-risk check above. | Draft writing runs on this VM. Opening and exporting needs Windows/macOS with CapCut Desktop. |
| DaVinci Resolve MCP (`davinci-resolve-mcp`) | MCP free, MIT. Resolve Studio is the paid gate for full scripting. | No for the live server. The offline advanced server is untested but needs no Resolve. | Live server: 37 compound tools (390 granular), editing, media pool, render, markers, grading, Fusion, Fairlight. Advanced server (18 tools, Node): reads and edits `.drp` / `.drt` / `.drx` files with no Resolve running, plus grade QC and conform tools. | No Resolve installed. Free Resolve gates external scripting to Studio; the in-app bridge path is a 21.0.x route and Resolve 21.1 moved Python scripting to Studio. No `.drp` file exists here to test the advanced server against. Live run blocked by the execution-risk check above. | Live server: machine with Resolve Studio (or free 21.0.x for the in-app bridge). Advanced server: any machine with Node, no Resolve needed. |
| OpenCut | Yes, MIT. | No MCP to run. | No MCP server ships yet. The rewrite promises an Editor API, plugins, MCP server, and headless mode, all unscheduled. The classic editor (archived) is a manual browser editor: timeline, text, effects, keyframes, masks, 1080p export. | Main repo `OpenCut-app/OpenCut` is a rewrite scaffold, no editor or MCP in it yet. Classic repo `OpenCut-app/opencut-classic` is archived and unmaintained. Self-hosting classic needs Bun plus Docker Compose (Postgres + Redis) and a Next.js dev server, heavy for this VM. | Manual use: open opencut.app in a browser, no install. Self-host classic: Bun, Node, Docker. Agent-driven: wait for the rewrite MCP, or see the third-party lead below. |

## Per-tool detail

### Blender MCP (mcp-for-blender): verified live 9 Dec 2026

- Repo: https://github.com/ahujasid/blender-mcp, now redirects to `ahujasid/mcp-for-blender`. 37,928 stars, GPL-3.0, 298 commits. PyPI package `mcp-for-blender`, latest 2.5.0 (4 Dec 2026). Old name `blender-mcp` still works as a wrapper.
- Install (from README): install `uv` (`curl -LsSf https://astral.sh/uv/install.sh | sh` on Linux), then `uvx mcp-for-blender setup`, then `uvx mcp-for-blender install-addon`, then enable the addon in Blender (Edit, Preferences, Add-ons, Interface: MCP for Blender). MCP client config: command `uvx`, args `["mcp-for-blender"]`.
- Needs: Blender 3.0 or newer, Python 3.10 or newer, `uv`.
- What it cannot do for free: AI 3D generation (Meshy, Tripo, Hunyuan3D, Hyper3D Rodin), World Labs worlds, Nano Banana images, MiniMax H3 video. Those are Premium paid.
- Blender itself: current release 5.3.0 (10 Nov 2026), Linux tarball 388 MB from blender.org, needs glibc 2.28 or newer, 8 GB RAM recommended. Blender 5.3.1 also exists (8 Dec 2026). Blender is free and runs headless with `blender -b`, so this is the only editor MCP that could plausibly drive real work on this VM.
- Caution, secondary source: a third-party review (hiddenlogiclab, 17 Nov 2026) reports the published wheel ships with telemetry enabled and an in-addon updater that fetches `addon.py` from GitHub and compiles it. Re-verify the telemetry opt-out in the README environment variables section before installing, and set safe mode or disable telemetry first. Do not treat this as confirmed from the repo itself.
- Also exists, not tested: Blender Lab (official Blender project) ships its own MCP server, `blender_mcp`, v1.0.3 (11 Sep 2026). Do not confuse it with the community `mcp-for-blender`.

### Premiere Pro MCP: verified live 9 Dec 2026

- Repo: https://github.com/leancoderkavy/premiere-pro-mcp. 638 stars, MIT, 1,624 commits. npm `premiere-pro-mcp`, latest 1.33.0 (registry check 9 Dec 2026). Skill 60 said 1.32.0, now stale.
- Install (from README): `npm install -g premiere-pro-mcp`, then `premiere-pro-mcp --install-cep` to install the CEP bridge, then verify with `verify_premiere_connection` before any edit. 453 core tools (451 default profile, 549 with a connected UXP bridge) across 72 modules.
- Needs: Node 20+, Premiere Pro 2020 to 2026 on Windows or macOS. There is no Linux Premiere Pro, so this can never run on this VM. The npm package installs on Linux but the bridge has no host.
- Watch out: another package, `adobe-premiere-pro-mcp`, declares the same `premiere-pro-mcp` executable. Verify the npm name and repo before configuring a client.

### CapCut MCP: verified live 9 Dec 2026, source read in full

- Repo: https://github.com/bchenner/capcut-mcp. Still 2 stars, 2 commits, MIT, created 11 Sep 2026. No releases. Unchanged since skill 60.
- Install (from README): `git clone https://github.com/bchenner/capcut-mcp.git`, then `pip install -e .`. Neural voice isolation extra (`pip install -e ".[neural]"`) pulls torch, torchaudio, demucs. That extra is heavy and GPU hungry, do not install it here. Base install needs only the `mcp` package.
- Needs: Python 3.10+, ffmpeg and ffprobe on PATH, CapCut Desktop (Windows or macOS) to open and export.
- Source findings (read, not run): `draft_builder.py` builds `draft_content.json` as pure JSON with stdlib only. `CapCutDraft` takes a `drafts_root` argument, so a draft can be written anywhere, it does not have to go to the CapCut folder. Default drafts dir is `%LOCALAPPDATA%\CapCut\User Data\Projects\com.lveditor.draft` on Windows and `~/Movies/CapCut/User Data/Projects/com.lveditor.draft` on macOS, and the same macOS fallback path on Linux. `add_video_clip` probes duration with ffprobe and falls back to 5000 ms. `add_karaoke_captions` takes word timestamps and builds one text segment per word with a gold `#FFD700` highlight on the active word. `lint_draft` checks TikTok safe zones and missing media files. `preview_renderer.py` renders a 540x960 proxy with ffmpeg from the draft JSON, and falls back to a colour slate if no media exists. The MCP server (`server.py`) is stdio, 17 tools, `capcut-mcp` entry point.
- Honest limit: the draft format is CapCut proprietary and undocumented, and CapCut updates can break it. The proxy preview only renders the first video clip, it does not render captions, zooms, or overlays. Nothing here proves CapCut will accept the draft until a human opens it on Windows or macOS.
- Test files for the proof run: `~/workspace/video-edits/podcast-clip/v2.mp4` as the clip, `~/workspace/video-edits/podcast-clip/transcript-words.json` as the word timestamps for karaoke captions.

### DaVinci Resolve MCP: verified live 9 Dec 2026

- Repo: https://github.com/samuelgursky/davinci-resolve-mcp. 4,663 stars, MIT, 1,523 commits. npm `davinci-resolve-mcp`, latest 5.14.30 (registry check 9 Dec 2026). Skill 60 said 5.14.23, now stale.
- Install (from README): `npx davinci-resolve-mcp setup`. That installs a managed copy, creates a venv, detects Resolve paths, and configures the MCP client. Or source install: `git clone` then `python install.py`.
- Needs: Resolve Studio for external scripting (Preferences, General, External scripting to Local). Free edition: external scripting is refused. The in-app bridge (Workspace, Scripts) works on free 21.0.x, validated on free 21.0.3.7 macOS and free 20.3.2.9 Linux (Fedora 43). Resolve 21.1 moved Python scripting to Studio, so treat the bridge as a 21.0.x path only.
- Advanced offline server: ships in the same package, entry point `bin/davinci-resolve-advanced-mcp.mjs`, 18 tools, reads and edits `.drp` / `.drt` / `.drx` files with no Resolve running. This is the only Resolve piece that could run on this VM, and it still needs a real Resolve project file to do anything useful. No `.drp` file exists in the workspace.
- Alternatives, search-found only, not verified: `kingjamesch/davinci-resolve-mcp`, `datacg/davinci-resolve-mcp-plus`.

### OpenCut: verified live 9 Dec 2026

- Repo: https://github.com/OpenCut-app/OpenCut. 100,120 stars, MIT, 1,599 commits. README states plainly: OpenCut is being rewritten from the ground up. What is coming: an Editor API, third-party plugins, desktop/mobile/browser from one Rust core, an MCP server, headless mode, a scripting tab. None of that ships yet.
- The version that works today is `OpenCut-app/opencut-classic`, archived and no longer maintained, still live at opencut.app. Last tagged release v0.3.0 (Apr 2026). Classic is a Next.js 14 app with Bun, FFmpeg.wasm, WebGL. Local run: `bun install`, then `bun dev:web`, app at localhost:3000. Full self-host also wants Docker Compose with Postgres and Redis.
- No MCP server exists for OpenCut today, in either repo. Do not list OpenCut as an agent-drivable editor until the rewrite ships its MCP server.
- Third-party lead, search-found only, not verified: `JXUE0/opencut-controller`, an MCP server that patches the classic editor and drives it over localhost:3001. It needs the classic repo running first. Verify the repo page before any use. It is not an OpenCut project.

## Verdict: best timeline driver for this VM

None of the five is proven live on this VM, because no live run cleared the blocker. Ranked by what can actually run here, among the five tested:

1. CapCut MCP is the best timeline driver for this VM. Its core job, writing a timeline as JSON, is pure Python plus ffmpeg, needs no host app, no GPU, and almost no RAM. The proxy preview renders headlessly. The catch is real: a human on Windows or macOS must open the draft in CapCut Desktop to check it and export. It is a draft writer, not a renderer.
2. Blender MCP is second, and the only one that can execute work end to end on this VM once Blender is installed (388 MB download, headless `blender -b`). But Blender is a 3D tool, not a video timeline editor. Its video sequencer exists, but the MCP drives scenes and objects, not cuts and captions. Use it for 3D and motion graphics, not for editing v2.mp4.
3. DaVinci advanced offline server is third. It needs no Resolve, but it needs a real `.drp` project file and its value is grade and conform work, not assembling a short.
4. Premiere Pro MCP cannot run here at all. It needs paid Premiere Pro on Windows or macOS.
5. OpenCut has no MCP. Manual browser use only, at opencut.app.

Practical recommendation: keep the code path (ffmpeg, Remotion, HyperFrames, skill 57) as the working renderer on this VM. Use CapCut MCP to write drafts for Vedant to open and export on his own machine, once the live test passes. Use Blender MCP for 3D shots once Blender is installed. Do not buy Premiere Pro or Resolve Studio for this loop. Note the scope: this verdict covers only the five tools tested here. Skill 60 already lists three more timeline paths found in the 9 Dec 2026 research round, none of them tested in this pass: ffmpeg-skill MCP (drives the ffmpeg already on this VM), AutoClip Studio (local editor with an MCP server), and Concat (open-source CapCut alternative with an MCP built in). Per skill 60, the closest agent-drivable equivalent of the Instagram Edits timeline is AutoClip Studio first, OpenCut second, ffmpeg-skill MCP underneath both. Test those three next, before spending on anything else.

## Commands to finish the test (run only after an explicit go-ahead)

CapCut MCP proof run, from the already cloned copy at `/tmp/capcut-mcp`:

```
cd /tmp/capcut-mcp
python3 -m venv /tmp/capcut-venv
/tmp/capcut-venv/bin/pip install -e .
```

Then a proof script that creates a draft in a scratch folder (not the CapCut folder), adds `~/workspace/video-edits/podcast-clip/v2.mp4` as a clip, adds karaoke captions from `~/workspace/video-edits/podcast-clip/transcript-words.json`, lints safe zones, and renders the 540x960 proxy preview:

```
PYTHONPATH=/tmp/capcut-mcp/src /tmp/capcut-venv/bin/python - <<'EOF'
import json
from capcut_mcp.draft_builder import CapCutDraft
from capcut_mcp.preview_renderer import render_draft_preview
draft = CapCutDraft("runbyved-test", drafts_root="/tmp/capcut-test-drafts", width=1080, height=1920, fps=30)
clip = draft.add_video_clip("/home/hatch/workspace/video-edits/podcast-clip/v2.mp4", start_ms=0, track_index=0)
words = json.load(open("/home/hatch/workspace/video-edits/podcast-clip/transcript-words.json"))
draft.add_karaoke_captions(words[:30])
draft.add_hook_badge("TEST HOOK", start_ms=0, duration_ms=3500)
print(draft.lint_draft(platform="tiktok"))
print("saved to", draft.save())
print(render_draft_preview(draft.content, "/tmp/capcut-test-drafts/runbyved-test-preview.mp4"))
EOF
```

Check the output with `ffprobe` on the preview mp4 and `python3 -m json.tool` on `draft_content.json`, and confirm the tracks, segments, and text materials are present. Note: `transcript-words.json` format must be checked first, it must be a list of `{"word", "start_ms", "end_ms"}` objects. If its keys differ, adapt before running.

Blender MCP proof run:

```
cd ~ && curl -LO https://www.blender.org/download/release/Blender5.3/blender-5.3.0-linux-x64.tar.xz
tar -xf blender-5.3.0-linux-x64.tar.xz
./blender-5.3.0-linux-x64/blender -b --version
curl -LsSf https://astral.sh/uv/install.sh | sh
~/.local/bin/uvx mcp-for-blender --help
```

Then run Blender headless with the addon enabled and the MCP server pointed at it, and call `get_scene_info` plus one `execute_blender_code` that adds a cube. Confirm the exact download URL on blender.org first, the path above is the usual pattern and must be checked before use.

DaVinci advanced server proof run:

```
npx davinci-resolve-mcp --help
```

Then check whether `bin/davinci-resolve-advanced-mcp.mjs` starts standalone and lists its tools. It still needs a `.drp` file to do real work, so export one from any Resolve install first, or test only the `capabilities` tool.

Premiere Pro MCP proof run (expected to fail here, the failure is the result):

```
npm install -g premiere-pro-mcp
premiere-pro-mcp --install-cep
```

Record the exact error. It will fail with no Premiere Pro on Linux.

OpenCut classic proof run (heavy, do last, only if the VM has RAM to spare):

```
git clone https://github.com/OpenCut-app/opencut-classic.git
cd opencut-classic && bun install && bun dev:web
```

Needs Bun installed first. Watch RAM, a Next.js dev server plus Postgres and Redis is too much for 760 MB free, so expect this to fail or crawl.

## Corrections to skill 60 (applied 9 Dec 2026)

- Premiere Pro MCP is now v1.33.0, not 1.32.0 (npm registry, 9 Dec 2026).
- DaVinci Resolve MCP is now v5.14.30, not 5.14.23 (npm registry, 9 Dec 2026).
- Blender MCP repo is confirmed renamed to `ahujasid/mcp-for-blender`, 37,928 stars, PyPI `mcp-for-blender` latest 2.5.0 (4 Dec 2026).
- OpenCut bullet corrected in skill 60: 100,120 stars verified live 9 Dec 2026 (was ~96K, Oct 2026), plus the third-party `JXUE0/opencut-controller` lead marked search-found only.
- CapCut MCP unchanged: still 2 stars, 2 commits.
