# TRIBE V2 Research

Date: 2026-12-09, 04:30 IST. Researcher: Tribe V2 Researcher, overnight loop for @runbyved.

## Verdict in one line

TRIBE v2 is real. It is Meta FAIR's open model that predicts how an average human brain responds to a video, audio clip, or text, without a real human in the loop. It is NOT runnable on this VM. It needs a GPU with 24 to 40 GB VRAM, or a paid cloud run. The free route is Meta's web demo, which needs a browser, not this VM.

## What it is

TRIBE v2 stands for TRImodal Brain Encoder v2. Meta FAIR released it on 26 March 2026. The paper is "A foundation model of vision, audition, and language for in-silico neuroscience" by d'Ascoli, Rapin, King et al., arXiv 2605.04326, May 2026. Version 1 won the Algonauts 2025 brain modeling challenge.

Plain English: feed it a video and it predicts what an fMRI scan of a person watching that video would show, second by second, across the cortex. It does not tell you "this scene is sad" or "this will go viral". It tells you which brain regions light up, and how strongly, over time.

## Facts

| Item | Detail |
|---|---|
| Built by | Meta FAIR, Brain and AI team (Stephane d'Ascoli, Jean-Remi King et al.) |
| Released | 26 March 2026 |
| Code | github.com/facebookresearch/tribev2 |
| Weights | Hugging Face, facebook/tribev2 |
| Demo | aidemos.atmeta.com/tribev2 (free web demo, needs a browser) |
| Paper | arXiv 2605.04326 |
| License | CC BY-NC 4.0, non-commercial only. You cannot build a paid service on it without Meta's permission. |
| Cost | Free to download and run yourself. No subscription. But see hardware below. |
| Training data | 451.6 hours of fMRI from 25 people, tested on 695 more. Total 720 people, 1,117.7 hours. Heaviest source is Courtois NeuroMod, four volunteers who spent 268.7 hours in the scanner, mostly watching Friends and films. |
| Accuracy | On unseen people, prediction correlates with the group average response at about r = 0.4. That is about twice as close as a single real person's scan gets to the same average. |

## How it works

TRIBE v2 does not see or hear anything by itself. It borrows three frozen encoders and fuses them:

1. Video goes through V-JEPA 2 (video encoder, about 14 GB).
2. Audio goes through Wav2Vec-BERT 2.0 (about 1 GB).
3. Text goes through Llama 3.2 3B (about 7 GB).

A transformer merges the three streams, resampled to 2 Hz, and outputs one predicted brain response per second.

Input: a video file, an audio file, or a text passage. Our v2.mp4 (42.3 s, video plus audio plus speech) fits all three at once.

Output: predicted BOLD signal, shape (n_timesteps, 20484), meaning one value per second for each of 20,484 cortical vertices, plus 8,802 subcortical voxels. Raw output is a brain map, not a score. To get a usable score you map vertices onto known brain networks (for example the Yeo 7-network atlas) and read off curves like attention, reward, memory encoding, and language over time.

## What it does NOT output

- No emotion labels. No happy, sad, or bored score out of the box.
- No view count, retention, or virality prediction.
- No audience segments. The public model predicts one average person. It cannot model a specific audience, a niche, or a 20 year old Indian student.
- No decisions. The authors say it treats the brain as a passive observer. It models perception and stops before decisions. A brain map knows nothing about the shopping cart, or the follow button.

## Honest limits, read before trusting it

1. First independent test failed. Sahu and Pandey, July 2026, checked whether TRIBE's predicted brain activity could forecast which parts of 48 YouTube videos people replay. Correlation was r = 0.058, statistically insignificant. Simple loudness and motion measures did just as well. Rodrigues tested video memorability: the brain projection helped on one dataset and lost to the plain video model on another. Both are preprints, not peer reviewed, but they point the same way.
2. fMRI measures blood flow with a delay of several seconds, so fast reactions between shots slip through. Our cuts are often under a second.
3. Nobody has checked it against real market outcomes yet. The brain-to-sales link is proven only in small lab studies, not for this model.
4. License is non-commercial. Fine for our learning loop. Not fine for a paid product built on it.
5. It needs a gated dependency. Llama 3.2 3B on Hugging Face requires accepting its license and a Hugging Face token. Vedant, or someone, must accept that license once.

## Runnable here verdict: NO

This VM has 8 GB total RAM, about 795 MB free right now, 4 CPUs, and no GPU. TRIBE v2 needs:

- Full trimodal pipeline: 28 to 32 GB VRAM. Minimum viable is an A100 40 GB. A T4 with 16 GB runs out of memory when the model loads Llama.
- Minimum quoted anywhere for local inference: 16 GB VRAM GPU, and even that is only for reduced setups.
- CPU-only Rust port (iota31/tribe, eugenehp/tribev2-rs): claims CPU fallback, 10 to 15 minutes for a video, but recommends 16 GB RAM. Our VM has 8 GB total and under 1 GB free. It will not fit. I did not attempt the build. Starting it here risks out-of-memory kills on the running loop.
- Model downloads alone are about 3 GB for the small weights and about 22 GB for the full encoder set. Disk is fine (146 GB free). RAM and GPU are the blockers, not disk.

No run was done against v2.mp4. No score exists. Nothing was signed up for, nothing was paid for.

## Routes to actually run it, ranked cheapest first

1. Meta web demo, free. Open aidemos.atmeta.com/tribev2 in a browser and feed it the clip. This is the zero cost, zero setup route. I could not verify from here whether the demo accepts uploads or only its built-in media library, because the page is a JavaScript app with no readable text. Parent agent to check in the live browser. If it accepts uploads, this is the loop's scoring route until further notice.
2. Google Colab notebook, free tier will fail. The official Colab needs an A100 with high RAM. Free Colab gives a T4 (16 GB), which runs out of memory. Colab Pro, about 10 dollars a month, gives the A100. Needs a Google account and the Llama license accepted on Hugging Face.
3. RunPod serverless, about 0.03 dollars per analysis. The tribe-v2-skill project documents this path. Needs a RunPod API key and a payment method. Vedant must provide the key. At our volume (a few edits a night) this is cents per night.
4. Local GPU machine, 24 GB VRAM minimum, 40 GB recommended. Not this VM. A rented A100 or a machine with an RTX 4090 (24 GB) works.
5. Hugging Face Inference Endpoints, paid. Needs an HF token and a paid endpoint. Most expensive per run of the cloud options.

What Vedant must provide for any route except the demo: a Hugging Face account with the Llama 3.2 3B license accepted, plus either a RunPod key with a payment method, or Colab Pro, or a GPU machine. Nothing else is missing. No new account was created by me.

## Closest real alternatives, ranked by fit for the loop

1. LLM persona panel judge, runnable here now, free. Ask our own model to roleplay 5 to 8 viewers from the target audience (for example: a 19 year old NITK student, a first principles curious scroller, a skeptic who hates guru content) and score each second of the transcript plus frame descriptions for attention, confusion, and curiosity. This is not a brain model. It is a language model guessing. But it runs on this VM in minutes, costs nothing, needs no key, and gives per-second, explainable scores we can act on. This is the recommended stand-in until TRIBE runs somewhere real. Honest label: simulated opinion, not measured response.
2. TRIBE v2 via the Meta demo or RunPod. The real thing, but off this VM. See routes above.
3. OASIS / MiroFish social simulation. Multi-agent crowd simulators (CAMEL-AI OASIS scales to many agents) where persona agents post, like, and reply in a fake feed, predicting how people will talk about a creative. Used by Adneural and Neuro-Trade alongside TRIBE v2. Needs LLM API calls for every agent, so it is not free here, and it simulates discourse, not attention.
4. AI attention prediction tools (Neurons, Dragonfly AI, Attention Insight). They predict eye tracking heatmaps in seconds. Vendor figures claim 89 to 96 percent agreement with eye tracking. Paid, and eye tracking agreement is not the same as holding attention or getting a follow. Neurons openly says it has not published a link between its Impact Score and in-market results.
5. Classic creative pretesting (System1, Kantar, Zappi). Real human panels, real norms, profit links in some cases. Slow (hours to days) and paid. Not a loop tool.

## Wiring plan for the loop

Goal: every v2/v3 edit gets a score before Vedant wakes up, so the loop can say "cut X, keep Y" with evidence, not taste alone.

Step 1, inputs. For each edit, prepare three things: the mp4 file, the transcript with word timings (we already have transcript-words.json for the podcast clip), and 1 frame per second as images (extract with ffmpeg).

Step 2, run TRIBE v2 on the mp4. Use the Meta demo if it accepts uploads, else RunPod serverless at about 0.03 dollars per run. One run per edit version. Keep the raw output file (n_seconds by 20484 array) next to the edit.

Step 3, turn brain output into edit scores. Map the 20,484 vertices onto the Yeo 7-network atlas and compute, per second:
- Attention: mean activity in dorsal attention plus frontoparietal networks. High means the brain is locked on.
- Reward: mean activity in ventral striatum and medial prefrontal areas. High means it feels worth it.
- Memory encoding: mean activity in hippocampal and default mode regions. High means it may stick.
- Language: mean activity in language network. High means the words are landing.
Then derive three loop numbers: mean attention over the clip, attention in the first 3 seconds (the hook), and the lowest attention second (the drop point, the exact frame to recut).

Step 4, compare versions. Score v2 and v3 the same way. Report the delta per second, not just the average. A version wins if hook attention is higher and the drop point is later or shallower.

Step 5, combine with the persona panel. TRIBE says where the average brain lights up. The persona panel says why a specific viewer would stay or leave. Use both. If they disagree, trust the panel's reason and TRIBE's timing: recut at the second TRIBE flags, using the fix the panel suggests.

Step 6, what the score means, and what it does not. A high attention curve means the average brain stayed engaged. It does not mean the reel will get views, follows, or shares. The first independent test found no link to replay behavior (r = 0.058). Treat TRIBE as a cut finder, not a virality predictor. Never gate a post on its score alone. Never report a TRIBE number to Vedant as a predicted view count.

Step 7, logging. Each scored edit gets one row: edit name, route used (demo or RunPod), mean attention, hook attention (first 3 s), drop second, reward mean, memory mean, and the recut suggestion. Keep the raw arrays in the edit folder.

## What I checked and could not check

- Checked: official repo and weights locations, paper, license, hardware needs from three independent sources (DataCamp tutorial, reeled-in notes, CortexLab docs), the failed independent test, the Meta demo URL, the RunPod price, the Rust CPU port and its RAM needs, this VM's RAM (8 GB total, 795 MB free), CPU count (4), GPU (none), disk (146 GB free), and the target file (v2.mp4, 42.3 s, 5.28 MB, transcript available).
- Could not check: whether the Meta demo accepts uploads (JavaScript app, no readable text from a fetch). Parent agent to verify in the live browser.
- Did not do: no signups, no payments, no model downloads, no Hugging Face token use, no run against v2.mp4. The blocker is hardware, not access.

## Sources

- Meta FAIR paper: d'Ascoli et al., arXiv 2605.04326, "A foundation model of vision, audition, and language for in-silico neuroscience"
- Code: github.com/facebookresearch/tribev2
- Weights: huggingface.co/facebook/tribev2
- Demo: aidemos.atmeta.com/tribev2
- Daniel and Friends, "Meta TRIBE v2: AI that predicts how people react to ads", dfriends.cz, with the Sahu and Pandey r = 0.058 result and the 40 company pretesting map
- DataCamp, "TRIBE v2 Tutorial", hardware section (28 to 32 GB VRAM, A100 minimum, T4 out of memory)
- InsightFlow field test, medium.thich.dev, ran TRIBE v2 on an RTX PRO 6000 96 GB and compared against real audience biosignals
- tribe-v2-skill, github.com/mersivmedia/tribe-v2-skill, RunPod serverless about 0.03 dollars per analysis
- iota31/tribe, Rust CPU port, 16 GB RAM recommended, CPU video run 10 to 15 minutes
- Adneural, theomar.me, TRIBE v2 plus MiroFish 200-agent social simulation for pre-launch ad testing
- Novitckii, "VIRAL ENGINE", step by step TRIBE v2 plus Claude setup for comparing up to 10 video versions
