# On-screen text

## Hook text over footage (approved look)
- 3 centered lines: line 1 and 3 heavy sans (Sora 800 / Plus Jakarta Sans 800, ~62 px),
  middle line big italic serif (Instrument Serif italic, 118–152 px). White, soft shadow
  (`0 4px 24px rgba(0,0,0,.55), 0 2px 4px rgba(0,0,0,.4)`), plus a soft dark gradient behind the text area.
- **No box/card behind it** ("no little white box", "no box over my head"). Plain outlined text was also rejected.
- Place it where the face is not: below the chin if the face is high, above the head (top ≈ 300) if the face is low.
  Check frames over the whole video.
- Visible from frame 0 to the end; it is the thumbnail.

## Brand cards (when a card is wanted)
Paper `#F6F8FB` card, ink `#0E1A2B` outline 6 px, offset solid shadow in brand blue, one highlighted phrase
in brand color (`*word*` markup in the script). Inside the safe zone, from y ≈ 330.

## Captions (subtitles)
- Text comes from the **script**, timing from Whisper (the transcript misspells).
- Normalize spaces before string replacements.
- When a sentence is cut from the edit, remove its captions too (they leak into the splice).
- Burn in for YouTube episodes AND upload `.srt`.
- Caption band above y 1500 on 9:16.

## Motion rules for text
- No jitter/shake on titles (one "impact" shake on a key title is the only exception).
- Typed quotes: reserve the full layout (rest of the text invisible) so lines don't jump; finish typing early
  and hold ≥ 1.5 s with the source before the scene changes. Typing sound on typed text.
- Verse/quote type: same sans family, not typewriter ("wrong font").
- Avoid "0" in Sora on covers (reads as letter O): write the word.
- Never show series labels/"EP 01" badges during the video ("gives away that it's AI"); series name only on the end card.

## Pronunciation vs screen text
TTS reads some things wrong: write it phonetically in the voice script and keep the correct form on screen
("IA" → "inteligência artificial" in the script; acronyms spelled as spoken; "Ô loco" → "Ou louco").
