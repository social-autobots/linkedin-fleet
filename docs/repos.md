# Repos and tools used by Social Autobots

What Social Autobots is: the GitHub org for Vedant's content and agent work, at https://github.com/social-autobots. The LinkedIn fleet repo lives there now at https://github.com/social-autobots/linkedin-fleet. This doc lists every repo and tool the fleet draws on, what each one does in plain English, how it is used in this project, and its real implementation status, honestly. Status words used here: cloned and read-only means the code was copied locally and only read, never run; installed and tested means it was installed on this VM and run on a real clip; documented only means it was read about and written up, not installed or run; dropped means it was considered and set aside, with the reason given. Where status is uncertain, this doc says so instead of guessing.

Rule for the whole project: free material only, set by Vedant on 8 Dec 2026. No paid tier, paid software, paid course, or paid API plan is adopted without his yes. No em dashes anywhere in this repo, in any file or draft.

## 1. Christian Di Bratto, Hat Tip LinkedIn OS

Repo: https://github.com/ChristianDiBratto25/hattip-linkedin-os. Public, MIT licence, created 29 Oct 2026. Made by Hat Tip, an agency that writes LinkedIn content for tech founders and agency owners.

What it is: a LinkedIn strategy and writing system for founders and executives. It interviews the author about their business and buyer, builds a funnel strategy, banks a month of post ideas, then drafts and reviews posts one at a time.

What it does: onboarding interview in small batches; strategy with 3 to 4 buckets per funnel stage; 20 distinct post ideas with a calendar; post drafting from real source material; post review with one of three verdicts, PASS, REVISE, or RETHINK; a weekly check-in that mines recent customer conversations for new ideas; timely topics from recent primary sources; and a performance review from a CSV export of post analytics. It cannot post to LinkedIn and it cannot access an account. It promises no virality, engagement, or leads.

How it is used here: it is the main source for the LinkedIn fleet. The fleet paraphrased it, it did not copy it. What was taken into the pack knowledge files at ~/workspace/linkedin-system/linkedin-fleet-skill/knowledge/:

- Funnel 40/40/20 (funnel.md): 40 percent top of funnel (Discover, reach people who do not know Vedant yet), 40 percent middle (Trust, show the work), 20 percent bottom (Buy, credible proof and buying decisions). The split applies to posts shipped, not just ideas banked, and is checked monthly.
- CPIO (cpio.md): plan every post before writing it. Convey (one sentence, the purpose and the literal result), Package (method, angle, hook posture), Information (required facts with sources, exclusions, what is still missing), Order (Hook, Setup, Development, Support, Ending).
- Methods (methods.md): 9 post methods. Strategic Tag, Industry Prediction, Borrowed Authority Teardown, Tech Stack, Unique Mechanism, Tweet Screenshot, News Headline, Bad Tactic Callout, and "If I Were".
- Writing rules (writing-rules.md): plain simple English, short direct sentences, one idea per sentence, written for a cold reader. No em dashes, no bold or underlined text in posts, no listed cliche openers, no reversal framing, no rhetorical questions, no invented results, figures, quotes, customer stories, opinions, or links. Hooks must make a specific promise the post keeps.
- Review verdicts (quality-bar.md): PASS means ready, REVISE means a sound idea with execution issues, RETHINK means a weak idea or wrong packaging that line edits will not fix. Up to 3 highest impact reasons.
- Tier list (tier-list.md): S tier is tweet backed industry take, company breakdown, buyer hypothetical. D tier is sob story, AI written post, unsupported opinion. The tiers are dibratto's claims, not proven fact, and the fleet checks them against its own measurements over time. Attribution corrected 9 Dec 2026: the tier list comes from dibratto's public reel of 21 Nov 2026, not from the Instagram DMs.
- Measurement (measurement.md): the fleet bar is 10k plus impressions per post minimum, measured by hand from LinkedIn's own built in analytics, which are free. Impressions are the distribution bar, conversations started are the business proof.

Status: cloned and read-only. The clone sits at ~/workspace/linkedin-system/hattip-linkedin-os/. Restriction: plain text reads ONLY from that clone. Do not run git, build, install, or execute anything inside it. Do not copy its files anywhere. This doc was written from reading its START.md (at the clone root) and its SKILL.md (at hattip-linkedin-os/SKILL.md inside the clone) as plain text, plus the pack knowledge files listed above. Nothing in the clone was run.

Note: dibratto's own claims inside the repo (for example, 6,000 posts and 100M plus impressions for 50 plus founders) are his claims, not independently verified. This doc records them as his claims.

## 2. sergebulaev/linkedin-skills

Repo: https://github.com/sergebulaev/linkedin-skills. Public, MIT licence, created 14 Apr 2026. At the time of reading (9 Dec 2026) it had 6,497 stars and 1,043 forks.

What it is: 12 Claude Code and Codex skills that write human sounding LinkedIn posts, craft comments, analyse a feed, and build a publishing cadence, all from a terminal. Every skill shows a draft first and waits for approval before anything is published. Content engineering by Creative Content Crafts.

The 12 skills, one line each:

1. Post Writer: drafts posts using 20 proven 2026 hook formulas, offers 2 to 3 hooks, marks [MY TAKE] where an opinion is missing instead of inventing one.
2. Comment Drafter: drafts a comment on any LinkedIn post from its URL.
3. Reply Handler: drafts replies to comments, handling LinkedIn's 2 level thread flattening, or sweeps a whole thread in one batch.
4. Post Audit: checks a draft against 2026 algorithm rules and AI detection patterns before publishing.
5. Humanizer: removes AI tells human readers and LinkedIn's slop filter react to, and can build a personal rubric, judge drafts against it, and learn rules from edits.
6. Hook Extractor: reverse engineers the hook formula from any viral post and returns a blank template to fill with your own topic.
7. Content Planner: creates a 7 day plan with daily post topics, formats, hooks, posting times, and comment targets.
8. Engagement Monitor: two read side workflows. It tracks comment threads for author replies and drafts follow ups in the 6 to 24 hour window, and it pulls likers and commenters on any post and groups them by ICP fit (peer, aspirational, prospect).
9. Profile Optimizer: rewrites a headline, About section, Featured section, and Experience for 2026 conversion patterns.
10. Employee Advocacy: plans a team LinkedIn program with a 14 day launch, posting cadence, brand governance, and ROI tracking.
11. Repurposer: turns content from another platform (tweet, thread, YouTube video, blog, newsletter) into a native LinkedIn post.
12. Interviewer: interviews the author and keeps the answers in a Story Bank (roles, receipts with real numbers, turning points, scars, positions to defend), so other skills stop asking for a specific number mid request. The only skill that works when someone has never posted before.

Count note, checked 9 Dec 2026: the heystevetan video says 11 skills (Sep 2026). The repo README today lists 12. Both are right about different things, the video's claim at the time, and the repo's current list. Thread Monitor and Engager Analytics, named in the video, are both part of the repo's Engagement Monitor. Post Audit and Interviewer are not named in the video.

How it is used here: the engagement tracker is the key one for the fleet. Its method (give it any post in the industry, pull every person who liked or commented, split them into peers, people above you, and people who could actually buy) is merged with the weekly engager pull into one rule in fleet skill 87. The fleet also borrowed the Post Writer hook formulas, the Interviewer Story Bank idea, the Humanizer judge and learn loop with rubric and gold library, and the founder angles. The fleet does NOT adopt the repo's optional Apify reads or its Publora auto post. No scraping, drafts only.

Status: read via the public README only, not cloned. The README was opened in the browser on 9 Dec 2026 and the 12 skill table above is taken from it. Nothing was installed.

Note: the Humanizer caps em dashes at about 1 per 100 words. That cap does NOT apply here. This fleet bans em dashes entirely.

## 3. billion-context

Caption link: https://osp.fyi/billion-context. Repo named in the post: ranxianglei/billion-context. npm version v0.1.213 at the time of the post, MIT licence.

What it is: a context compression plugin for coding agents. Its pitch, in its own words, is "Context-compression plugin, billion-context is all you need".

What it does, per the creator's claims: small context windows are enough (100K is enough, per the creator), 5x fewer tokens, month long single sessions with billions of tokens, high compression quality. Install with `npm install -g billion-context --prefix=~/.local`. Cache health 95 to 97 percent prefix cache hit rate, and compression costs 2 percent or less, both per the creator's claims. None of these figures were tested here.

How it is used here: background only, for the video editing and agent tooling work. Long agent sessions need context management, so this is relevant context for the fleet's tooling, not a content format reference. It is not LinkedIn specific, so it stays out of the LinkedIn fleet.

Status: documented from the Instagram image post only, not installed or tested. Source: the B3 note at ~/workspace/runbyved-reference/dm-videos-non-linkedin/B3-billion-context.md, which records a static image post from the Github Projects account (@githubprojects), posted 10 Nov 2026, showing a dark mode GitHub README screenshot. The post had 5,361 likes and 90 comments at the time of the read on 9 Dec 2026. There is no video file and no transcript for this item. The image file itself is not stored: a download was attempted on 9 Dec 2026 and Instagram returned an empty media response for logged out requests, so no image file could be saved without a login. The B3 note records the tagline, the install command, the cache health section, and the small windows, fewer tokens, month long sessions, and high compression quality claims. The specific 100K, 5x, 95 to 97 percent, and 2 percent figures are the creator's claims from the post, recorded here as such, not verified.

## 4. Video editing tools and repos

One line per tool on what it does plus why it is used, then its real status. Sources: skill files 60-editor-mcps.md, 61-more-repos.md, 71-editor-mcps-tested.md, 74-installs-tested.md, 48-video-editor-repo-map.md, 66-engine-v2.md, and the tools table in ~/workspace/custom-skills/video-editing-agent/fleet-map.html. Free only throughout. Nothing is installed without Vedant's yes.

### HyperFrames

What it does: edits video by writing HTML, CSS, and JavaScript, then renders it to MP4, so an agent can build a video from code instead of a timeline. Why it is used: it is the code path for titles, cards, and effects on this VM. Repo: heygen-com/hyperframes, free tier. Status: documented only, not installed or tested on a real clip in the passes read. The free tier is the working path in engine v2 alongside Remotion. Dropped part: HyperFrames Pro, 25 dollars per month, is dropped per Vedant's free only rule. Its Reverse Any Video feature is paid Pro, so it is not used.

### Manim

What it does: precise animated maths, charts, and diagrams in Python, for explainers where a diagram must be exact. Why it is used: diagrams that must be exact, not approximate. Status: documented only, CPU safe on this VM per skill 59, but not installed as of 9 Dec 2026 (skill 57 lists Manim as not installed). No test run on a real clip is recorded in the skill files read.

### pixelfx

What it does: 244 small code drawn pixel effects for fire, explosions, weather, and transitions. Why it is used: punchy transitions, one effect per moment. Status: documented only, CPU safe on this VM per skill 59, not installed or tested on a real clip in the files read.

### Lemo Opuscar

What it does: draws a whole stylised short film in code from film styles, no video model needed. Why it is used: a full stylised film, not one graphic. Repo: lemomo-ai/lemo-opuscar. Status: documented only, not installed or tested on a real clip in the files read. Number discrepancy, flagged not resolved: the engine map says 99 film styles, the Skool guide says 66. Check the repo README before quoting a number.

### librosa

What it does: finds tempo and beats in audio, so cuts land on the beat. Why it is used: beat synced cutting, the step that makes cuts feel musical instead of random. Status: documented only, not installed as of 9 Dec 2026 (skill 57 and skill 58 both list librosa as not installed, needing a pip install before any pipeline step calls it). No test run is recorded. The beat method itself is documented in skill 67 if the cutting logic is needed without the repo.

### Blender MCP

What it does: drives Blender 3D scenes, objects, materials, and camera moves from a language model. Why it is used: 3D moments and motion graphics, not timeline editing. Repo: ahujasid/blender-mcp, now renamed to mcp-for-blender, 37,928 stars, GPL-3.0, PyPI package mcp-for-blender latest 2.5.0 (4 Dec 2026). Core free, AI 3D, image, and video generation is Premium paid and not used. Status: verified live on 9 Dec 2026 from the repo page and registry, but NOT tested live on this VM. A runtime execution risk check blocked the live run, so no MCP server was started and no timeline action was driven. Blender itself is not installed (download is a 388 MB tarball). It is the only editor MCP that could plausibly run end to end on this VM once Blender is installed, because Blender runs headless, but it is a 3D tool, not a video timeline editor. Caution from a secondary source, not confirmed from the repo itself: a third party review reports the published wheel ships with telemetry enabled and an in addon updater. Re-verify the telemetry opt out before installing.

### MMAudio

What it does: generates sound effects and ambience synced to a silent video or a text prompt. Why it is used: sound for short clips where no real sound exists. Repo: hkchengrex/MMAudio. Status: documented only, filed not on VM, GPU heavy per engine v2. Licence limit: checkpoints are CC-BY-NC, non commercial. Do not use its output in a published @runbyved video unless the licence is cleared. Use only for short clips, about 8 seconds.

### rough-cut

What it does: the rough cut step, cutting false starts, pauses, dead air, and repeated takes, on word timings. Why it is used: it turns a raw take into a watchable cut before any graphics or sound work starts. Status: documented only, pipeline step skill, not a tested install. Skill 57 says use auto-editor plus ffmpeg-skill for this step, and use the rough-cut skill only after a small test. No such test is recorded in the files read.

### free-b-roll

What it does: free stock footage to cover cuts where the picture adds meaning, with a licence check and source link per clip. Why it is used: B-roll that explains or proves, not filler. Sources named in skill 57: Pixabay, Pexels, Unsplash. Status: documented only, pipeline step skill. No install, since it is a sourcing step, not software.

### motion-graphics

What it does: animated text, moving charts, and explainer graphics that carry the idea on screen. Why it is used: graphics where they explain, one graphic per point, on screen at the moment it is said. Status: documented only. The motion graphics engine in practice is Motion Canvas, GSAP via Remotion or HTML, Manim, and pixelfx, all CPU safe per skill 59. OpenMotion (nexu-io/openmotion) is a related motion graphics timeline, documented only, not tested here.

### storyboard

What it does: motion graphics planned as reviewable static frames, so Vedant accepts, revises, or rejects each frame before anything is animated. Why it is used: animating first and fixing later wastes the most time. Status: documented only, pipeline step skill (skill 57 step 4, skill 66 stage 3). It is a process, not software, so there is nothing to install. The rule is enforced by the QA checklist, not by a tool.

### Related tools tested on real clips (for the record)

These were not in the task list but the skill files read record real test results, so they belong here as the honest baseline for what actually runs on this VM:

- auto-caption (sebetancurch/auto-caption): free local CapCut style karaoke captions, faster-whisper word times to animated .ass, ffmpeg burn in. Installed and tested, 10 second clip, 37 words, 14 caption lines, burned H.264 output, exit 0.
- ffmpeg-skill MCP (kajisho5/ffmpeg-skill): MCP server that drives ffmpeg, probe, cut, captions, loudness, render, 12 core tools, 41 with FULL=1. Installed and tested, probe end to end passed.
- autoclip-mcp (PyPI, zhouxiaoka/autoclip): long video in, ready to post clips plus covers plus post copy out. Installed and tested, zero key path works, MCP tools list returns 20 tools.
- auto-editor (WyattBlue/auto-editor): auto cuts silence, motion, and black frames. Installed and tested, valid 12.05 second MP4 output, but slow on CPU, pass an h264 codec for speed.
- noisereduce and pyloudnorm: lightweight speech denoise, then loudness normalisation to a LUFS target. Installed and tested, denoised 5 seconds of clip audio, measured minus 26.3 LUFS.
- rea-video (JuneYaooo/rea-video): breaks a video down shot by shot into a VIDEO.md plus report. Installed and tested in lite mode only, 5 shots from a 10 second clip in 291 seconds, exit 0. Full decompose was OOM killed under load. Always use the lite flags on this box.
- Capite (muneebkhan08/Capite): self hosted caption studio, 27 viral caption styles. Backend installed and tested as a library, end to end on a 10 second clip, output ffprobe verified. Frontend not built, Flask API not started.
- auto-subtitle (m1guelpf/auto-subtitle): one command captions CLI. Install failed, it pulls openai-whisper plus a full torch CUDA stack on a no GPU VM. Do not retry unless torch is wanted.
- editly (mifi/editly): declarative command line video editing from code. Install blocked, native dep node-canvas has no prebuilt binary for Node 24 and the source build fails in this sandbox. Retry only on Node 20 or outside this sandbox.
- OpenCut (OpenCut-app/OpenCut): browser CapCut alternative, timeline, text, effects, no watermark. Manual use only in a browser at opencut.app. No MCP server ships yet, so it is not an agent drivable editor. Do not build the pipeline on it until the rewrite ships its MCP.
- Premiere Pro MCP (leancoderkavy/premiere-pro-mcp): 453 tools across 72 modules. Documented and verified from the repo page, but cannot run on this VM at all. It needs paid Premiere Pro on Windows or macOS, and there is no Linux Premiere Pro.
- DaVinci Resolve MCP (samuelgursky/davinci-resolve-mcp): 37 compound tools, 390 granular, plus an 18 tool offline server that reads and edits project files with no Resolve running. Documented and verified from the repo page, but not tested live. No Resolve is installed, full scripting is Studio gated, and no .drp file exists here to test the offline server against.
- CapCut MCP (bchenner/capcut-mcp): writes CapCut Desktop draft files directly, 17 tools, karaoke word by word captions, punch zooms, music auto ducking, safe zone lint. Source read in full, but not tested live. The draft writing itself is pure Python plus ffmpeg and could run here, but a human on Windows or macOS must open the draft in CapCut Desktop to check it and export it.

### Ordinal (scheduler)

What it does, per the claim: schedules LinkedIn content for posting. Status: uncertain, do not treat as a verified tool. The name comes from dibratto's A3 Legora video transcript, which hears the scheduling tool name as "ordinal" at 2:21. The A3 analysis file states the name is unintelligible in the transcript and is probably a mishearing, and says do not record a tool name from this. No repo, URL, or install was found in the skill files read. It is listed here only because the task brief named it, with this uncertainty attached. Not adopted, not installed, not verified.

### Traxy (ICP engagers)

What it does, per the claim: finds the ICP engagers, the people in the target buyer group who engage with content, so outreach and commenting focus on the same 40 people every week. Status: uncertain, not verified in the sources read. The name appears only in a summary of dibratto's public stack (Claude Code plus Apify, Grok, Claude Opus, Fireflies, Traxy, Ordinal). No skill file documents it, no repo or URL was read, and no test is recorded. Not adopted, not installed. Do not quote it as a confirmed tool until a source is read.

### Get Leads (ICP lists)

What it does, per the name in the task brief: builds lists of ICP fit people or companies. Status: uncertain, not verified. No source in the skill files read names or documents a tool called Get Leads, and no repo, URL, or test is recorded. Not adopted, not installed. Do not quote it as a confirmed tool until a source is read.

### Manus (content process)

What it does, per the name in the task brief: an agent used in a content process. Status: uncertain, not verified. No source in the skill files read documents Manus, and no repo, URL, or test is recorded. Not adopted, not installed. Do not quote it as a confirmed tool until a source is read.

### Apify (competitor scraping)

What it does: scrapes public web data, including competitor posts and engagers, through ready made scrapers. Why it was considered: dibratto's stack and the sergebulaev repo both use Apify reads, and skill 41 describes using an Apify Instagram scraper to pull 30 days of reels and find outliers. Status: NOT adopted, dropped. The fleet replaces it with manual public reads. No scraping, no Apify API key, no key pasted anywhere. The sergebulaev repo's optional Apify reads and the skill 41 Apify step are both explicitly not adopted. The reason is the project's no scraping rule for LinkedIn and X, plus the free only rule.

### Fireflies (sales call transcripts)

What it does: transcribes sales calls, so buyer problems can be quoted in the buyer's own words. Why it is used: verbatim buyer language is the source material for Trust posts and for the weekly content interview. Status: documented only, as part of dibratto's stack, adapted here to manual reading. Skill 80 names it as "Fireflies-style call transcripts into verbatim buyer problems, in his stack, adapted here to manual reading, no scraping, no paid tool". No Fireflies account, install, or test is recorded. Not adopted as a paid tool.

### Claude Code

What it does: the agent coding tool that runs skills, reads files, and drives tools on the user's own computer, including the MCP servers above. Why it is used: it is the runtime the whole fleet is built for. The LinkedIn fleet pack is a Claude Code skill pack, and the video editing skills are Claude Code skills. Status: in use as the working environment for this project. It is not a repo in this doc, it is the tool the repos plug into. Note: Claude Code itself is a paid plan product, and several skills note that a paid Claude Code plan is needed for some features (for example Ghost Editor). The free only rule applies to what the fleet adopts on top of it, and any paid tier needs Vedant's yes.

## Dropped paid tools (Vedant's free only rule, 8 Dec 2026)

These were considered and dropped. Do not chase or pay for them again.

- HyperFrames Pro: 25 dollars per month. Dropped. Free tier only.
- Claude Design paid: the paid plan inside the Skool guide 38 carousels guide. Dropped. Free material only.
- Sandcastles paid: the paid account inside the Skool guide 39 content strategy guide. Dropped. Free material only.
- One Take Pro: paid product named in the Skool guides. Dropped. Free material only.
- Truejoat paid half: the paid half of one Truejoat Substack article, 10 dollars per month. Not read, not presented as fact. Dropped 8 Dec 2026 per Vedant.
- content.game paid products: paid products on the content.game site. Not accessed. Dropped.
- Skool locked courses: The 30 Day Challenge, The LeadGen and Sales Course, The Content Creation Course, The Ai Services course, The Ai Products course. All showed a lock icon and Private Course on 8 Dec 2026, with no join or pay option in the modal. Dropped. Only the free Aplyd Ai membership and the free guides were used.

Also dropped or not used, for the record: hyperframe without an s (heygen-com/hyperframe) is a 404, it does not exist, use heygen-com/hyperframes. WangWilly/gaze-correction is 0 stars and empty looking, do not use. Demucs upstream is archived and not maintained. The video-remake-kit execute stage and video-reverse-engineering are blocked because they need paid API keys (Volcengine Ark, Seedance, Gemini), and Gemini is not used. The Gojiberry volume tactics (multi account LinkedIn, 6,000 emails per day) are banned, take the frameworks, not the volume.

## 5. Context only, NOT part of Social Autobots

These are Vedant's other work. They are listed here so a reader does not mix them into Social Autobots. They are not part of this org, this repo, or this fleet.

- mimesis: repo github.com/vdnthtml/mimesis. Narrative economics market intelligence, market motion driven by a small number of key actors, mapped as a temporal, provenance backed knowledge graph. Vedant's main company project.
- helios: repo github.com/vdnthtml/helios, private, docs only, no code. A personal sovereign intelligence system for Vedant's life, a self hosted privacy first layer. A separate project from mimesis, different scope.
- kalesh: repo github.com/jaypatil0812/kalesh. A Twitter controversy and meme archive, a fun side project with Jay. Not work, kept apart from the work lanes.

## Sources read for this doc

- ~/workspace/linkedin-system/hattip-linkedin-os/START.md and ~/workspace/linkedin-system/hattip-linkedin-os/hattip-linkedin-os/SKILL.md, read as plain text from the clone, nothing run.
- ~/workspace/linkedin-system/linkedin-fleet-skill/knowledge/funnel.md, cpio.md, methods.md, writing-rules.md, quality-bar.md, measurement.md, tier-list.md.
- https://github.com/sergebulaev/linkedin-skills README, read via browser on 9 Dec 2026.
- ~/workspace/runbyved-reference/dm-videos-non-linkedin/B3-billion-context.md.
- ~/workspace/custom-skills/video-editing-agent/skills/60-editor-mcps.md, 61-more-repos.md, 71-editor-mcps-tested.md, 74-installs-tested.md, 48-video-editor-repo-map.md, 66-engine-v2.md, 58-sound-design.md, 59-art-styles-animation.md, 57-video-pipeline-system.md, 54-gtm-marketing-agents.md, 80-linkedin-writer-nora.md, SOURCES-STATUS.md.
- ~/workspace/custom-skills/video-editing-agent/fleet-map.html tools table.
- ~/workspace/linkedin-system/dm-videos/analysis/A3-legora-founder-led.md, for the Ordinal uncertainty note.

No git commands were run for this doc. No files were copied out of the hattip clone.
