# 103. Trust the Screen Over the Transcript

Class: Checker rule, Vera. What it is: tool names, numbers, and keywords must be checked against on-screen text, not the audio transcript. Whisper mishears names constantly.

Source: overnight learn run, 10 Dec 2026. Evidence: the Whisper mishearings recorded across the batch. Claude heard as Cloud, Higgsfield as Hicksfield, Nano Banana as Nanobinana, Creao as Creo, ElevenLabs Creative as "11 creative", LOOP as "and do", REEL as "real", punch-in and luxe and split misheard in DfZ7zw8ghma, "with Billy's will" for a garbled prompt line in Df5QNIjTXwF, "lift mosaic" versus "glyph mosaic" in the Deen Mukhi video, "chip roll" as an uncertain hearing in Dff6wULz-i4.

Owner: Vera (checker).

## The rule

Always trust the screen. Do not repeat a garbled line as an exact quote. Do not trust the transcript for names, numbers, or keywords.

## How it works

1. Freeze the frame where the tool name, model name, number, or keyword appears. Read it from the screen.
2. If the screen text and the transcript disagree, the screen wins.
3. If neither the screen nor the audio is legible, leave it blank. A blank with a note beats a guessed name.
4. For comment keywords, the screen is the only source. REEL versus "real" in DfTT3nszegV is not legible on screen and the audio cannot distinguish them. Record it as uncertain and correct it from the caption if confirmed.
5. For prompt quotes, use on-screen text. The spoken prompt line in Df5QNIjTXwF is garbled, and the prompt is quoted from on-screen text instead.

## Vera checks

- Every tool name in a script is checked against a frame where it appears on screen.
- Every number in a script is checked against a frame where it appears on screen.
- Every comment keyword is checked against a frame where it appears on screen. If it never appears on screen, it is marked uncertain.
- Every exact quote is checked against the screen or the audio, never against a transcript alone.

## What to avoid

- Quoting a transcript line as exact when the audio is garbled.
- Using a Whisper hearing as a tool name in a skill file. "Chip roll" is the warning case.
- Correcting a mishearing by guessing. Leave it blank and note the gap.

## What was NOT verified

The tiny Whisper model mangled the DM Ishaan transcript badly. The fourth repo name is not legible in the sampled frames and is heard as "1 take". It is left blank. Any fleet use of those lines needs a re-transcription with a larger model or a human listen.
