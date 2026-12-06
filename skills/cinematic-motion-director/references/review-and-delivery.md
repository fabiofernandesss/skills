# Review loop and delivery

How real clients review (often on a phone, by voice, in short bursts) and what to deliver so a
version never gets rejected for something you could have caught.

## 0. The review passes in full

SKILL.md lists the required gate. These are the full passes, in order; each is measured, not
imagined.

1. **Contact sheet** — `node <skill-dir>/scripts/review-frames.mjs --comp X --every 1 --sheet`:
   one still per second in one image. Look for framing, safe zones, legibility, hierarchy,
   collisions, unfinished animations on holds, an empty frame 0.
2. **Rhythm critic** — after a render, `node <skill-dir>/scripts/rhythm-audit.mjs out/video.mp4
   [--audio voice.mp3] [--beats beats.json] [--loop]`: motion-energy curve, cuts, shot
   lengths, dead stretches, calm-frame ratio, cuts vs voice pauses, cuts vs beats,
   single-frame pops, loop seam. Flags are questions: look at those moments, fix, re-render.
3. **Independent critic** — the builder never grades its own work. With subagents, give a
   fresh one only the brief, the sheet (`--every 0.25` near transitions) and the audit, nothing
   about what you fixed. It returns a timestamped problem list, a 1–10 score per scene and a
   verdict: **ship** or **one more pass**. Without subagents, re-read the brief and do it
   yourself as a harsh director. A demo once passed the audit with no flags and still scored
   4/10 with a fresh critic: timing is measurable, taste is not — run both.
4. **Spacing pass** — 3 frames per shot (start + 0.3 s, middle, end, the peak of any grow),
   inspected one by one for overlaps (`scripts/shot-pass.py out/video.mp4 shots.json`, or
   `review-frames.mjs --every 0.25` around each shot if Pillow is missing). Repeat after every
   layout or timing change. See `spacing-and-layout.md`.
5. **One-fix loop** — each further round: sheet at 1 frame / 2 s, score the hook in the first
   0.5 s, phone legibility, music ↔ cuts, "does any frame look like a template"; name the
   **worst stretch with its exact time, fix only that, re-render, stop**. Redoing everything
   throws away what worked.
6. **People and facts** — see §2 below.

Use `templates/quality-checklist.md` as the tick list.

## 1. Before anything renders

- Copy before pixels: on-screen text / caption / script approved line by line, then images.
- Stills of every key moment approved before animating (3D, collage, covers especially).
- A cheap full draft beats many stills: `remotion render --scale=0.25…0.4 --crf=30
  --concurrency=4` (~90 s for 3 min), then pull frames with ffmpeg. Each `remotion still`
  re-bundles and is slow.
- Look at frames **0.3–0.5 s after** a word's time: at the exact cue the element is still
  entering and looks like a bug.
- Contact sheet of every slide/scene in one image: misalignments between slides jump out.
  Typical catches: a stamp over a face, a pen circle cut by the paper edge, an orphan word on
  its own line, a gap between papers, a counter showing "R$ 0" before the number is spoken
  (hide it until the word), a spring overshoot shrinking a stamp (clamp progress at 1.06).

## 2. Independent reviewer pass (people and facts)

Before every delivery a fresh reviewer (a subagent, or you after re-reading the brief) checks
dense frames for: every person on screen named, full surname, correct job title; partner logos
correct and in the requested order; nothing hidden behind an interviewee window; 5 % safe
margins; no speech starting or ending mid-sentence. Never invent a real person's name or title
— ask. On long trailers, list each person + chosen line and verify with a transcript of the
final file.

Transcribe the **final render** and diff it against the approved script: it catches a caption
that drifted from the voice. Fix proper nouns with a name map and join split tokens
("60" + "%", "4" + ",8").

## 3. How feedback arrives

- Dictated by voice → transcription errors (company names come out as nonsense words). Interpret
  from context and say what you understood.
- Earlier decisions get reversed; the latest request wins, no debate.
- The whole list is re-sent with "did you do this?": answer yes/no per item first, then the rest.
- "Put X on the slide" = screen only; "say X" = narration. If a change needs a new voice take,
  say so immediately and hand over the exact new text.
- Data the user dictates that is not in the source document goes in, but list it separately
  for confirmation. New text changes the length: update any "in N minutes" in voice, screen
  and cover.
- Always check the **last 20 s**: "where is the ending?" usually means the big file never
  reached the phone.

## 4. Files that reach a phone

Chat/remote apps cap attachments (~30 MB). Always deliver two files: the master (crf 12–15,
`-preset slow`, `-pix_fmt yuv420p`) kept on disk, and a phone copy sized by bitrate:

```bash
# target ≈ 25 MB: bitrate_kbps ≈ 25*8192/seconds - audio_kbps
ffmpeg -i master.mp4 -c:v libx264 -preset slow -b:v 6M -maxrate 7M -bufsize 12M \
  -pix_fmt yuv420p -c:a aac -b:a 160k -movflags +faststart phone.mp4          # ~31 s clip
ffmpeg -y -i master.mp4 -c:v libx264 -b:v 950k -pass 1 -an -f null /dev/null && \
ffmpeg -i master.mp4 -c:v libx264 -b:v 950k -pass 2 -pix_fmt yuv420p \
  -c:a aac -b:a 112k -movflags +faststart phone.mp4                            # ~3 min film
```

Say which file is which, and where the ending starts. Paste the post caption into the reply
(not a .txt). "Without audio" usually means without **music** — deliver `-no-music` (voice +
SFX) and `-mute` (`-an`) and name them.

For a file opened on a phone/computer, the cover can be embedded (macOS Finder/QuickTime and
most galleries show it):
`ffmpeg -i v.mp4 -i cover.png -map 0 -map 1 -c copy -c:v:1 mjpeg -disposition:v:1 attached_pic out.mp4`.
Never in the upload file — Instagram and YouTube ignore it; pick the cover in the app/Studio.
Pick a frame with a gesture (pointing, mid-word expression), not a random one; never white text
on a white wall.

## 5. Platforms

**Instagram / Reels**
- Frame 0 is the grid thumbnail: everything visible at t = 0, no entrance animation.
- The profile grid and the un-tapped feed show the 4:5 centre (y 285–1635 of 1920). Keep text
  in y 300–1500 and x 40–900 (the right column holds the buttons); content cards below the
  chin (y ≥ 1240) on talking heads; captions ~y 1400–1500, 52 px.
- Reels over 3:00 are not recommended to non-followers: cut an IG version ≤ 2:58 (drop recaps and
  side stories, +5 % speed, rebuild the music continuously over the cuts — no jump).
- 4:3 (1440×1080) worked for a horizontal series on IG: scale 16:9 overlays by 0.75; full-frame
  backgrounds need `top:-180, height:1440` or a band shows.
- Default to **no background music** on IG deliveries when the user adds music in the app.
- **Trial Reels** (shown to non-followers first) can be published through the Instagram API:
  `POST /{ig-user-id}/media` with `media_type=REELS`, `video_url`, `caption` and
  `trial_params={"graduation_strategy":"MANUAL"|"SS_PERFORMANCE"}`, then `/media_publish`. There
  is no API to graduate later — MANUAL graduates in the app. Use it to A/B hooks: same video,
  same caption body, only the on-screen hook and first caption line change.
- Stories are cut in 15 s pieces (check the current limit); a long track split across stories stays continuous with `-ss 15*i`.

**YouTube**
- Upload bitrate: crf 20 gives ~4–5 Mbps at 1080p30 — too little. Render crf 14 (~13 Mbps) for
  upload; make crf an env variable.
- Studio quirks: the title is contenteditable (End + Backspace×N, not Cmd+A); Esc closes the
  upload dialog but keeps the draft; typing "@" opens mentions; custom thumbnails and links need
  phone verification (user only); chapters need `0:00` and ≥ 3 markers; a thumbnail is a
  1280×720 still (`-q:v 2`), never an upscaled frame.
- After publishing, confirm via the watch page's `ytInitialPlayerResponse`
  (`playabilityStatus` OK, `isUnlisted` false, qualities up to 1080p) and the Notices column
  ("—" = no claims). Check you are on the right channel before uploading.
- Long video → Shorts: render the vertical cut without burned captions, slice by script
  timings, end card pointing to the full video, related video set to the long one.

## 6. Renders on a tight disk

- Every Remotion bundle copies `public/`: render with `--public-dir` holding only this film's
  assets (hard links), and clean `$TMPDIR/remotion-*` after renders.
- "FFmpeg closed its shared-memory ACK pipe" / ENOSPC = disk full. Render by chapter (or in two
  halves `--muted`), concat, then mux the mixed audio in ffmpeg. `df -h` before each render.
- Scripts that skip existing outputs deliver stale versions: delete the old MP4 (by name) first.
- Delete rejected versions and intermediates right after approval.
- Shared `node_modules` by symlink across projects: if the source folder disappears, all break —
  restore with `npm ci` (lockfile), not `npm install`.
