# Real brands and real data inside a reference-style version

Claude overlays must look like Claude's own desktop app, Instagram overlays like the real Instagram app, and the same
goes for every other well-known company. In a reference-style version the creator's colours and motion apply AROUND
the brand: layout, entrances, hairlines, pace, the page or sheet it sits on. The brand stays recognisable at a glance:
its marks, its key colour, its fonts for its own words, its wording, its UI structure.

The skill's default for brand surfaces (the user can change it in config.json `house_rules`): in a style version, a
brand's surface takes the creator's colours (an Instagram sheet on the creator's paper grey with charcoal text), while
its structure and identifying marks stay native (Instagram's layout, its #0095F6 buttons and verified badge; Claude's
spark and wordmark).

How a worked example did it (references/worked-example.md):
- Claude section: Claude's cream page, ink hairlines, the orange spark that turns while Claude "thinks", Source
  Serif 4 for Claude's words (wordmark, timecodes), Inter for labels, orange only on the payoff. The creator's moves on
  top: an L axis drawn on from the corner, faint empty cells, one cell highlighted at a time, a rotated tracked label,
  labels blurring in as spoken.
- Instagram sheets: Instagram's structure kept (grabber, "Comments", rows, "Add a comment for <handle>", Reply,
  hearts, verified badge, round blue send button, Follow and Message buttons, posts / followers / following) and its
  blue #0095F6 kept; the sheet surface took the creator's paper grey with charcoal text, and the creator's hand-drawn
  ellipse circles the word to comment and the Follow button.

## Claude desktop app (light) tokens, measured November 2026
| Element | Value |
|---|---|
| Page | #FAF9F5 (a soft radial to #F6F4EE / #EEEBE3 works as a styled page) |
| User message bubble | #F0EEE6, radius 24, Inter 500 26 px, line-height 1.36 |
| Ink / muted / placeholder | #1F1E1D / #5E5D59 / #8A8780 |
| Borders, cards | 1.5 px #E6E2D8 (composer #E3DFD5), white #FFFFFF cards, radius 18, soft warm shadow |
| Claude's reply | Source Serif 4 400, 29 px, line-height 1.34, letter-spacing -.01em, streams word by word |
| Spark (mark) | #D97757, 10 rays of uneven length with round caps; turns slowly while thinking |
| Composer | white, radius 26, placeholder "Reply to Claude…", + button (radius 12, border), model name in muted Inter on the right, orange #D97757 send square (radius 12) with a white up-arrow |
| Attachment chip | white, border, radius 18, thumbnail, file name Inter 600 + "MOV · 0:40" muted |
| UI type | Inter 500 / 600 |

## Instagram app (light mode) tokens, measured November 2026
| Element | Value |
|---|---|
| Sheet | #FFFFFF, rounded corners on the free edge (36), grabber #C7C7C7 80x9. Sheets can rise from the bottom like the app, or drop from the top and end above the speaker's eyes (a creator's choice; the safe zone does not apply to a sheet hung from the top) |
| Text / secondary / lines / grey buttons | #000000 / #737373 / #DBDBDB / #EFEFEF |
| Blue (Follow, send, caret) | #0095F6 |
| Comments sheet | bold centred "Comments"; rows: avatar, username 600 + "now" #737373, comment, "Reply" #737373 600, outline heart #737373; emoji row; composer pill (1.5 px #DBDBDB, radius 40) "Add a comment for <handle>", round blue send button with a white up-arrow |
| Profile header | handle 700 + verified badge (Instagram's scalloped badge, #0095F6 with a white check), round 160 px photo, posts / followers / following (numbers 700 34 px, labels 500 24 px), name 600, bio, Follow (blue, white text) turns grey "Following ⌄" on tap, Message grey |
| Font | Instagram uses the system font; Inter stands in |

Apps change: when a capture of today's app disagrees with these tables, the capture wins (update the user's copy in
`<STUDIES>/BRANDS.md`).

## Any other brand (ChatGPT, YouTube, TikTok, Gmail, Stripe, Notion, ...)
Never draw a brand's UI from memory. Before building:
1. Capture the real UI: the user's own screenshot, or a browser screenshot of the public, logged-out page (viewport
   screenshots only, decline cookie and sign-up popups, no logins, no clicks on content).
2. Measure it: `<PY> -I -B <SKILL>/scripts/study_ref.py <capture.png> --out <new folder> --region 0:X,Y,W,H` per
   element (button, page, text) for exact hex values. Read the font from the site's CSS (the browser's developer
   tools); use that face if it is openly licensed, else the closest open one, and say which.
3. Marks: the brand's own logo file (its press kit or the app's own asset), never redrawn by hand. Keep the brand's
   wording on buttons and placeholders.
4. Write the new brand's tokens table into `<STUDIES>/BRANDS.md` (same columns as above) so the next reel reuses it.

## Real data, with provenance
- Every number, profile photo, follower count, view count and screenshot on screen is real and scraped. Recommended
  Apify actors when this was written (they may change; pick by the same need: official or widely used, returns these
  fields): `apify/instagram-scraper` with `{"directUrls":[url],"resultsType":"posts","resultsLimit":1}` for a post
  (views = `videoPlayCount`; `videoViewCount` often comes back empty), `apify/instagram-profile-scraper` for
  followers / posts / following / bio / photo. One run costs cents or less; more than a couple in a row: say how many
  and why first.
- Write the provenance next to the asset, for example `assets/proof/notes.md` plus one JSON per item: actor, run id,
  dataset id, fields used, finish time (UTC), and a cross-check (a logged-out public screenshot showing the same
  count). Counts move: the file says when they were taken.
- Name things for what they are: a take is a take, not a "trial reel" unless it was posted as one; when two videos
  are compared, word it in the order things happened.
- Number rolls start and end on real values; the in-between values are motion only, blurred and under about 0.2 s
  each, never held readable.
- Illustrative values that are not data (a "time left" bar going from 6 hrs to 0 hrs) must read as a picture of the
  idea, never as a stat about a real account or person. When unsure, show the bar without a number, and list such
  values in the delivery message so the user can veto them.
- Viewers are stand-ins: "yourname" and the default grey avatar. Never a real person's name, face or comment. The
  user's own account replies only with what they really do ("check your DMs" only when the CTA really sends a DM).
- Other creators' reels on screen carry their @handle. Leave out anything the user would not want to promote (a
  competitor's offer, for example).
- Never fabricate proof (receipts, DMs, dashboards), even for real results. Proof the user supplies is used as given.
