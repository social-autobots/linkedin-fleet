# INSTALL LOG — video-editing tools for @runbyved
Date: 2026-12-09 ~04:35–04:50 IST. Installer: subagent (parent task: install free tools only).
Venv: ~/workspace/video-edits/.venv/ (Python 3.12.3, ffmpeg 8.1.2, no GPU, ~8 GB RAM).
Rule: free only, no API keys, no GPU, no paid tiers (no HyperFrames Pro, no paid Premiere MCP).

## 1. sebetancurch/auto-caption — INSTALLED, VERIFIED
- Repo: https://github.com/sebetancurch/auto-caption — commit b4e7cf6, MIT, v1.0.0
- Path: ~/workspace/video-edits/tools/auto-caption
- Install command that works:
  `~/workspace/video-edits/.venv/bin/pip install -e . --no-deps`
  (faster-whisper already in venv; customtkinter/tkinterdnd2 are GUI-only deps, skipped)
- Verify command that works (uses the already-cached `tiny` whisper model; do NOT use tiny.en, its download stalls on this network):
  `~/workspace/video-edits/.venv/bin/autocaption test10.mp4 --model tiny --device cpu --style pop -o test10.captioned.mp4`
- Test result: 10 s clip from an Angus Sewell reel, 37 words transcribed, 14 caption lines, karaoke .ass + DaVinci .srt written, burned output 1080x1920 H.264/AAC, 10.009 s, exit 0. ffprobe-verified.
- Note: tiny-model transcription is rough on fast speech ("sees his ship"); use small.en for quality when time allows. Test files in /tmp/autocap-test/ (ephemeral).

## 2. kajisho5/ffmpeg-skill (MCP server) — INSTALLED, VERIFIED
- Repo: https://github.com/kajisho5/ffmpeg-skill — commit f282621, MIT, npm `ffmpeg-skill`
- Path: ~/workspace/video-edits/tools/ffmpeg-skill
- No install step needed: MCP server is pure Python stdlib, `mcp/server.py`. ffmpeg already on system.
- Start command that works:
  `python3 ~/workspace/video-edits/tools/ffmpeg-skill/mcp/server.py`  (stdio JSON-RPC)
- Verify: initialize + tools/list returns 12 core tools: audio, caption, check, cut, export, fit, graphics, look, loudness, probe, render, silence. Set FFMPEG_SKILL_MCP_FULL=1 for all 41.
- End-to-end test: tools/call `probe` with `{"inputs":["/tmp/autocap-test/test10.mp4"],"json":true}` returned correct probe JSON (10.009 s, 1080x1920, VP9, 30 fps). Note: probe takes positional `inputs`, not `--input`.
- This is the agent-drivable timeline/edit path that runs on this VM. Also ships SKILL.md + review-page generator (`npx ffmpeg-skill review`).

## 3. zhouxiaoka/autoclip — REPO CLONED, FULL INSTALL NOT RUN
- Repo: https://github.com/zhouxiaoka/autoclip — commit 4a8ddfd, MIT, 23,345 stars, v1.6.7
- Path: ~/workspace/video-edits/tools/autoclip (186 MB)
- Status: clone complete. The app is a Tauri desktop app + Python backend + MCP; a full backend install was not attempted in this run (heavy, needs dependency install + likely an LLM key for highlight detection — API-key route is out of scope).
- Alternate route: a sibling agent is installing the PyPI packages `autoclip-mcp` and `auto-subtitle` into the same venv; as of 04:50 IST `pip show` reports both NOT installed yet (install still running or stalled). Check before retrying.
- Next step for the loop: try `pip install autoclip-mcp` alone, then verify its MCP server starts; or run AutoClip's backend per its README/docs. Do not use any feature that needs a paid key.

## 4. JuneYaooo/rea-video — NOT INSTALLED, BLOCKED
- Repo: https://github.com/JuneYaooo/rea-video (17,210 stars, Apache-2.0)
- Status: clone was ~24 MB into its download when the run was stopped. The tool result carrying the clone operation failed an execution-risk check, and the standing instruction for that check is: do not run, clone, check out, install, build, test, import or source the flagged content; ask the user in plain words whether to go ahead, and wait.
- Action taken: the clone process was terminated; the partial directory was removed by git.
- Needs: Vedant's explicit go-ahead (via the parent agent) to retry the rea-video install. No failure of the tool itself was established — this is a safety gate, not a verdict on the repo.

## 5. muneebkhan08/Capite — NOT INSTALLED, BLOCKED
- Status: clone never started (it was next in the queue after rea-video). Same execution-risk gate as rea-video: needs Vedant's explicit go-ahead before any clone/install attempt.
- Alternate route already working: auto-caption (item 1) covers the same job (karaoke captions, CPU, verified).

## Environment notes for the loop
- Network is slow/saturated overnight (other loop agents rendering + downloading); git clones took 10+ min each. Prefer shallow clones and retry stalled downloads rather than waiting.
- Machine is heavily loaded (load avg ~31, RAM ~7.4/8 GB used by sibling ffmpeg renders). Run one heavy job at a time; whisper `tiny` is the safe model on CPU.
- HuggingFace cache: faster-whisper `tiny` model is cached and works. `tiny.en` download stalls — do not use it.
- Sibling work seen in this folder: `editly/` (another agent's Node tool) and a pip install of autoclip-mcp/auto-subtitle still in flight at 04:50 IST.
