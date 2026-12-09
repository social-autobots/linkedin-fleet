# 71 — TRIBE v2 Evaluation: a human-feel score without a human in the loop

Research round, 9 Dec 2026. Owner: Vera (Checker). Used by: Alex, Wren, Vedant.
**TRIBE v2 exists. It is real, free, and open.** Meta FAIR released it 26 March 2026. This file is the verified record of what it is, what it can and cannot do for @runbyved, and how to build the self-evaluation loop around it.

## 1. What TRIBE v2 is (verified)

- **Full name:** TRIBE v2, TRImodal Brain Encoder version 2. A foundation model of vision, audition, and language for in-silico neuroscience. Paper: d'Ascoli et al., arXiv 2507.22229 (also cited as arXiv:2605.04326).
- **Who made it:** Meta FAIR (Fundamental AI Research). Released 26 March 2026.
- **What it does, in one line:** you feed it a video, audio clip, or piece of text, and it predicts how a human brain would respond to it — the pattern of fMRI brain activity, second by second — without putting anyone in a scanner.
- **Training data:** over 1,000 hours of fMRI recordings from about 720 participants watching movies, listening to podcasts, and reading text. It recovers results from decades of empirical neuroscience without running the experiments on people.
- **How it works:** three pretrained encoders feed one shared Transformer that outputs predicted brain activity on the cortical surface (~20,484 vertices, fsaverage5 mesh): V-JEPA2 for video, Wav2Vec-BERT for audio, LLaMA 3.2 for text. Predictions are for the "average" subject and are offset by 5 seconds in the past to compensate for hemodynamic lag.
- **Accuracy claim (Meta's, not independently verified here):** on movies, TRIBE scores 0.28 versus 0.11 for a linear baseline, and its predictions are reported as more accurate than a single real brain scan, because real scans are noisy (heartbeats, movement, device artifacts).
- **The finding that matters for content:** failed content lights up the entire brain (high cognitive effort); viral content barely activates the brain (processed instantly). If the brain has to work hard to understand it, it scrolls past.

## 2. Where to get it (verified 9 Dec 2026)

- **Code:** https://github.com/facebookresearch/tribev2 — public, 3,387 stars, 722 forks, created 24 Mar 2026. Install: `pip install -e .` (Python 3.11+).
- **Weights:** Hugging Face `facebook/tribev2`. Load with `TribeModel.from_pretrained("facebook/tribev2", cache_folder="./cache")`.
- **Demo:** https://aidemos.atmeta.com/tribev2 (web demo) + official Colab notebook in the repo (`tribe_demo.ipynb`).
- **Paper:** arXiv 2507.22229. Meta blog: ai.meta.com/blog/tribe-v2.
- **Licence: CC BY-NC 4.0 (non-commercial).** Free for research and non-commercial use. That covers scoring our own test edits internally. It does NOT cover selling TRIBE-scored output as a commercial service or shipping it inside a paid product. Do not build a commercial "neural scoring" offer on it without re-checking the licence.
- **LLaMA 3.2 text path is gated:** the text modality needs a Hugging Face account with access to meta-llama/Llama-3.2-3B. The video-only pathway is ungated and is the one to use first.
- **Compute reality:** the full model is large (about 30 GB of weights loaded at once in the full setup; the video-only V-JEPA2 encoder path is 4.14 GB, plus 2.32 GB for the Wav2Vec-BERT audio encoder). It needs a GPU. It does NOT run on this VM (no GPU, ~782 MB free RAM). The working route is free Google Colab with a T4 GPU, or a GPU machine later.

## 3. What it outputs (and what it does NOT tell you)

- **Raw output:** a tensor of shape (timesteps, 20484) — 20,000+ cortical activation values per half-second. That is a research instrument, not a score. You need an interpretation layer.
- **What it does NOT predict:** whether the writing is good, whether someone will trust it, share it, or buy. It predicts neural response, not behaviour. Treat it as a "did the brain have to work too hard?" sensor, not a virality oracle. No published evidence here that a high TRIBE score equals high views; the link is plausible, not proven.
- **The honest limit:** TRIBE was trained on people watching movies and podcasts, not on people scrolling Reels. Scrolling attention is a different context. Use it as one signal among several (hook test, retention logic, taste checklist), never as the only judge.

## 4. Interpretation layers (free, verified) — use these, not raw TRIBE

### neuroscore (ndpvt-web/neuroscore, GitHub, created 4 Apr 2026)
- **What it is:** the interpretation layer on top of TRIBE v2. One command, no scanner, no lab. `pip install neuroscore`, then `neuroscore score pitch_deck.mp4` gives a 0–10 neural engagement score plus plain-English findings with timestamps ("CRITICAL 0:09-0:15, analytical resistance precedes value recognition, dlPFC peaked at 9.5s but vmPFC only activated at 15.0s. Fix: move value/benefit messaging earlier").
- **Commands:** `neuroscore score video.mp4` / `audio.mp3` / `text`, `neuroscore compare version_a.mp4 version_b.mp4` (A/B), `neuroscore score video.mp4 --mode accessibility`, `neuroscore youtube <url>`, `--format html/json --save report.html`.
- **What it measures:** seven brain regions tracked over time — Amygdala (Relevance Gate: must activate in the first 3 seconds or the brain classifies the content as noise), ACC (Decision Weighing), dlPFC (Analytical Resistance), plus four more. The persuasion sequence it checks: relevance → decision → resistance → value.
- **Verdict:** the first tool to try. It turns TRIBE from a research tensor into an edit note.

### iota31/tribe (GitHub)
- **What it is:** run Meta's TRIBE v2 locally — text, audio, video — via a Rust inference engine, Metal GPU or CPU fallback. `tribe analyze article.txt / podcast.wav / news_clip.mp4`. Outputs tone, manipulation score (e.g. Fear 1.2/10, Outrage 6.2/10), primary emotion targeted, and which brain network activates. Uses public `eugenehp/tribev2` weights (same model) because Meta's official LLaMA-based weights need licence approval. CPU fallback runs, ~2–5 min per item. Verdict: the CPU-fallback option if Colab is unavailable; slower, but it runs.

### percept-video / Cerebra Neuro-Eval (PyPI, Pika plugin)
- **What it is:** scores any video with TRIBE v2 and turns it into a 0–100 neuro-engagement score, a per-second attention curve, four cognitive channel traces, and the single weakest beat to fix. A second skill wraps it in an automatic generate → score → fix → re-score loop, so a video improves itself with a neural reward signal and no human in the inner loop. Setup: host TRIBE v2 on a free Colab T4 (notebook provided) + public tunnel, point the client at it. Verdict: the closest existing implementation of the loop Vedant asked for; study its loop design before building our own.

### Varnan-Tech/opendirectory — Meta Tribe Skill (MIT, 263 stars)
- **What it is:** a Claude Code skill that analyses video hooks and scripts with TRIBE v2, scores scroll-stopping power, boredom risk, cognitive engagement, and emotional resonance on a 100-point scale per dimension, and benchmarks against a database of 12 real-world scripts with known view counts to predict virality tier (flop risk vs 100K+ potential). Delivers a structured teardown: hook analysis, edit recommendations, pacing cuts, specific rewrites. Install: `npx skills add Varnan-Tech/opendirectory`. Verdict: the best hook/script scoring wrapper; the 12-script benchmark is small, so treat its virality-tier prediction as directional, not proven.

### broomva/skills — tribe-v2-neuroscience (skill)
- In-silico neuroscience experiments with TRIBE v2: test hypotheses about neural processing before expensive fMRI studies, generate synthetic fMRI data. Research-oriented; less directly useful for edits than neuroscore.

### openaffect.ai — Neural Content Intelligence (NCI) paper
- Independent framework mapping TRIBE v2 predictions onto the Yeo 7-network brain parcellation, producing five composite metrics: Attention Retention Score, Emotional Impact Index, Hook Strength Score, CTA Activation Score, Neural Engagement Score. Proof-of-concept on five short-form video types. Useful as the metric design to copy: five scores, not one.

## 5. The self-evaluation loop (how Vera tests our own agents with it)

This is the loop Vedant asked for: test what we made, with no human in the loop, and keep improving.

### Loop v1 (runs on free Colab T4, no install on this VM)
1. **Render the edit** (v2/v3 mp4, 1080×1920, 30 fps) + keep the reference reel it was pitted against.
2. **Score both with neuroscore** (Colab): `neuroscore score our_edit.mp4` and `neuroscore score reference.mp4`, plus `neuroscore compare our_edit.mp4 reference.mp4`.
3. **Record the five NCI metrics** (from the neuroscore regions + per-second curve): Hook Strength (amygdala in first 3 s), Attention Retention (sustained attention over the full length), Emotional Impact (amygdala/ACC peaks), Cognitive Load (dlPFC — high early dlPFC before value = resistance, bad), CTA Activation (decision networks at the end).
4. **Compare:** our edit vs the reference reel, per metric, per second. Where does our curve dip where theirs holds? That timestamp is the fix.
5. **Fix the single weakest beat** (percept-video's rule: one fix at a time), re-render, re-score. Log every round: score before, fix made, score after.
6. **Gate:** an edit ships to Vedant only when its Hook Strength and Attention Retention are within 20% of the reference reel's, and no CRITICAL finding remains in the first 10 seconds. The 20% bar is our own rule, set now, to be tightened as the loop learns.
7. **Log:** append every score to the edit's README (v3-README.md) and to skill 69's scorecard. The log is the proof the loop works; without it, scores are vibes.

### What the loop does NOT replace
- Vedant's eye. TRIBE predicts average brain response; Vedant's taste call ("basic good job, needs a lot of learning") is the ground truth the loop calibrates against, not something it overrides.
- Real audience data. The moment a reel is posted, views/retention/saves replace TRIBE as the judge. TRIBE is the pre-post filter, not the post-post verdict.
- The taste checklist (skill 69). TRIBE cannot see a cropped face, a caption crossing a cut, or a mid-word slide crop. Vera's 20 checks still run on every edit.

### Agent self-testing (testing the agents, not just the edits)
- **Wren (Writer):** score the script text through TRIBE's text path (or neuroscore on the script read aloud as audio). Weak hook = low early activation. Rewrite until the first 3 seconds spike.
- **Alex (Editor):** score every render; the score delta between versions is the editor's grade.
- **Vera (Checker):** owns the loop, the log, and the gate. Vera's job is to catch the case where the score goes up but the video gets worse (e.g. louder, flashier, dumber) — the score is a signal, not the goal.
- **Calibration step (do once, early):** score 5 reference reels from ~/workspace/runbyved-reference/ that are known viral (Angus 1.1M, Jake 101K likes, Jack 1.2M views) and 2 of our v2 edits. That gives the loop its baseline: what a good score looks like on our content type, and how far behind v2 is. Without calibration, the numbers mean nothing.

## 6. Install plan (needs Vedant's yes — nothing installed yet)
1. Free Colab T4 + neuroscore (`pip install neuroscore`, `neuroscore demo` to verify with pre-computed examples, no GPU needed for the demo).
2. Score the 5 reference reels + 2 v2 edits (calibration run). Record the baseline.
3. Add the loop to skill 66 (engine v2) as Stage 4b: TRIBE/neuroscore scoring between QA and export.
4. Later, if Colab becomes a bottleneck: iota31/tribe CPU fallback, or a GPU machine running the full facebookresearch/tribev2 repo.
5. Do NOT install TRIBE weights on this VM (30 GB, GPU-only, ~782 MB free RAM). Do NOT use TRIBE output commercially (CC BY-NC 4.0).
