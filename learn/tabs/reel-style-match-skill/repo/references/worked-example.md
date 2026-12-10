# Worked example: a whole reel restyled after a reference creator

## The ask
A 34-second talking-head reel about trial reels and recording several hooks, already edited: the default version had
wide caps captions, a cool steel palette and paper cards. The user asked for a version with all the animations in a
reference creator's style: brand-new designs in her colours and motion, not copies of her graphics and not a recolour
of theirs. They asked for one section first (the Claude scene), then the whole reel.

## Inputs
- A study of three reels by the reference creator (STYLE.md, contact sheets, motion strips, a colour board): one with
  a week-calendar graphic, one with a ladder of small changes, one with a 2x2 priority matrix.
- The user's own picks from that study, already in the default: wide caps captions (an expanded extra-bold caps line
  over a regular lowercase lead line, blur-in word by word, soft shadow halo). They do not like serif for their own
  text.
- The creator's language, from STYLE.md: a terracotta wall (matrix reel), frosted glass panels with a faint grid
  (calendar reel), paper-grey cards with charcoal wide caps and oxblood values (ladder reel), hairlines drawn on,
  number rolls with blur, strike-throughs, progress bars, a hand-drawn oxblood ellipse (end card), every word blurring
  in as spoken, new words landing in a pale rose before settling, calm negative space.
- Colours measured from the creator's frames: paper #C1C3C3, charcoal #282627, oxblood #5A0E18 (perceived), rose
  #DFC5C6, dusty rose #C9A9A3, taupe wall #78706F, terracotta #AA6350 (#A55D49 to #B26E59).

## Beats and what each became (reel seconds from list_beats.py)
| Beat | When | Default | Style version |
|---|---|---|---|
| hook wall | 0.0 to 2.9 | a wall of 6 creator reels behind the speaker, one per word | terracotta wall with calendar-grid hairlines; tiles blur in one per word, the first already up on frame 0 (the cover); @handles kept |
| proof pair | 5.7 to 10.3 | two paper-badged Instagram tiles with their real view counts | the same real tiles with tracked caps labels and big numbers on the footage; a hairline divider draws on; the count rolls from the low real number to the high one through blurred passes, lands in rose and settles to white |
| time card | 11.8 to 13.8 | three empty slots, 0 / 3 | a paper card: "time left" rolls 6 hrs to 0 hrs (an illustration, flagged as one), the oxblood bar drains, "Make 3 trial reels" gets struck through |
| script card | 16.2 to 19.7 | one script, three hooks | a paper card; hooks slide and blur in with oxblood labels settling from rose, hairlines drawn between them, "Written once" with a hand-drawn underline |
| Claude scene | 19.7 to 25.3 | the Claude desktop app behind the speaker | Claude's cream page as the creator's 2x2 matrix: an L axis drawn on, cells filled with frames of the reel, an orange sweep and a HOOK label on the payoff word |
| timeline | 25.4 to 29.1 | a filmstrip where the best part moves to the front | the creator's frosted-glass calendar as a day view of the video; the best block sinks ("bury"), comes back up in rose, lifts and slides to 0:00 |
| comment CTA | 30.5 to 32.6 | Instagram comment sheet dropping from the top | the same Instagram sheet structure on the creator's paper; the comment word circled by the oxblood hand-drawn ellipse |
| follow CTA | 32.6 to the end | the user's real Instagram profile header | the same header on the creator's paper, the ellipse around Follow, hairline dividers between the stats |
| captions | whole reel | wide caps, steel palette | same fonts and motion, the creator's colours through PALETTE: white #FBF8F6, lead #F1EDEA, payoff rose #DFC5C6 |

## What to learn from it
- The section version went first (the Claude scene, built and previewed in its own copy of the project with its own
  preview and contact sheet), the whole reel second.
- Every beat kept its words, its timing (`reel()` of the same source seconds) and its place in the frame; only the
  look and the motion changed. One of the creator's moves per beat, plus one payoff.
- Brands: Claude kept its page, spark, serif and orange; Instagram kept its structure, blue and badge while its sheet
  surface took the creator's paper. The user confirmed that brand surfaces may take the creator's look, and that is
  now the skill's default.
- The style version was for choosing a direction, an alternate next to the default, not a variant to post against it.
- Data: both view counts and the profile numbers were scraped, with provenance next to the assets.
- Open points raised on review: the proof numbers used a condensed width, and the user had rejected condensed caps
  before; the in-between numbers of the roll are motion only. Raise anything that brushes against the user's `avoid`
  list before the render, not after.
