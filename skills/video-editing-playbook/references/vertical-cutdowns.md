# Vertical cutdowns from a horizontal film (interviews → Reels/Shorts)

Turning a 16:9 documentary/event film into 9:16 clips with several speakers.

## Editorial
- Storytelling montage: short lines from several people, ending on one strong sentence.
- Use only filmed footage (interviews, b-roll). The film's own motion graphics don't survive the vertical crop — drop them.
- People only from your own takes, never stock people, unless asked.
- **Name + role lower-third on everyone who speaks** (including the host/creator). Check names against the film's own credits.
- No promise of "next edition"/"tomorrow there's more".
- CTA differs per platform: Reels → "Link in bio ↑" on screen; Shorts → no "link in bio", say "Watch on the channel" and set
  the full video as *Related video*.

## Crop per segment (from 1920×1080)
Define per segment: name, start, end, crop width, center x.
- Wide shot: `crop=540:960:x:40` (exact 2× scale).
- Close-up: `crop=608:1080:x:0`.
- Junk on the side (burned-in titles of the film, other people): tighten, e.g. `480:853`.
- Then `scale=1080:1920:flags=lanczos,unsharp=5:5:0.4`.

## Frame-exact segments
Without this, captions/lower-thirds drift 1–2 frames before each cut.
- `d = round((end-start)*30)/30`, encode with `-frames:v N -shortest`.
- Audio `afade` in 0.06 s / out 0.07 s per segment (kills clicks at joins).
- Join with the concat demuxer into one base file; a mapping script projects word times onto the new timeline.

## Captions from YouTube's auto-subtitles
If no local Whisper model, YouTube's auto VTT has per-word times: convert to `words.json {w,s,e,turn}`.
- Use `html.unescape` (filtering `&gt;` dropped real words) and keep the speaker-turn flag.
- The VTT misses words: keep manual fixes in a `fix.json` with `add` (word + time relative to segment) and `drop`.
- Still cut voice by audio energy (RMS 25 ms on a 16 kHz WAV), never by subtitle times.

## Checks specific to multi-speaker cuts
- Frame-by-frame at every join: a 2–3 frame flash of the next speaker once slipped through.
  Per-frame scene-change detection: `signalstats` (watch `HUEAVG` jumps).
- Speed up only speech/footage (e.g. 1.10× re-synced); animations stay real-time.

## Source quality
Download the source from the creator's YouTube Studio (H.264) — sharper than the AV1 yt-dlp gets, and yt-dlp may be
blocked by "Sign in to confirm you're not a bot".
Color of an event video that came out dark then washed: `eq=contrast=1.2:saturation=1.12:gamma=0.86`.
