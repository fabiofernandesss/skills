# Cuts, splices and frame checks

## Cut points
1. Find the **real silence valley** on the waveform (RMS energy in ±30 ms windows) near the sentence boundary.
   Whisper word ends are often early or overlap the next word ("nós vimos" became "nós vimo").
2. Resume ~50 ms before the voice returns. Margins that worked for talking heads: ≥ 0.13 s before, 0.18 s after.
3. Verify with energy on both sides of the splice + a frame before/after.

## Removing sentences for a shorter cut (e.g. IG ≤ 3:00)
- Cut whole sentences. Cut starts at or before the first caption of the removed part and ~0.45 s before its speech
  (its scene may start earlier). Cut end rounds **up** to the frame where the next kept caption begins.
- Never splice in the middle of a meme. A shot after a meme starts exactly at `meme.at + meme.dur`, frame-aligned.
- Overlay windows (titles) must end before the cut point, or the removed title leaks for a frame.
- Render only the kept ranges (saves disk) and rebuild the music continuously on the new timeline.

## Freeze check (clip shorter than slot)
In Remotion/any timeline: for each clip slot, `source_duration - start_offset ≥ slot_duration / rate`.
Otherwise the video holds its last frame ~0.5 s: "very noticeable it's an error". Fix: start earlier in the source,
`rate < 1` (gentle slow motion), or another clip. Run a script over the timeline and render only with 0 freezes.

## Flash check
After every meme and every splice, look at the last 2 and first 2 frames (`select='eq(n,N)'`).
Typical bugs: 1 frame of the previous shot (timing rounded, align to frames), 1 frame of a removed caption,
black border when a skip makes the meme end 2 frames early.

## Pace
- Avoid 3 consecutive shots < 1 s (except intentional rhythm montages).
- Calm breath before a reveal, fast montage after.
- J/L cuts (sound before picture), match cuts, slow push-in, speed ramps — used sparingly.
