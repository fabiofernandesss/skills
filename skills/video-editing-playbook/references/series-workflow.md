# Long-form series workflow (YouTube documentary + Instagram cut)

1. **Script** as one single text (~150 words/min). Hook → turn → mirror → open promise → hostile/primary source
   quotes → call to follow + tease of next episode.
2. **Voice:** generate once in ElevenLabs (no tags), `atempo` 1.05 **before** transcribing.
   Transcribe with faster-whisper (`small`, `int8`, `language="pt"`, `word_timestamps=True`,
   `initial_prompt` = the script) → `{text,startMs,endMs}` per word.
3. **Cue sheet:** align the SCRIPT to the Whisper words (difflib word by word, accents/case normalized) and emit a
   timeline JSON: named cues per key sentence, memes (`at`, `dur`, `rate`), captions (script text, ≤ ~6 words per
   line, Whisper timing), end. Also emit the `.srt` and the voice WAV with memes inserted.
   Everything (scenes, memes, fx, music, captions) reads from these cues — never hard-coded times in the TSX.
4. **Footage:** download per-episode clips into `public/<prefix>NN.mp4`; photos into `public/img`.
   Never reuse a clip from a previous episode.
5. **Remotion composition** per episode (16:9 and an IG 4:3 variant sharing overlays).
6. **Checks before render:** freeze check script = 0; preview at `--scale=0.25`, sample 1 frame every ~1.7 s into a
   contact sheet; inspect memes/splices frame by frame.
7. **Audio mix in ffmpeg:** voice + fx×0.7 + music bed (YouTube only) with ducking.
8. **Instagram cut ≤ 3:00:** remove whole sentences (recap, side stories), +5 % speed, render only kept ranges,
   rebuild music continuously, recheck every splice.
9. **Shorts:** built from the finished 4:3 render: background `scale=-2:1920,crop=1080:1920,boxblur=28:2,eq=brightness=-0.28`,
   1080×810 front at y=555, hook as ASS subtitle (Sora ExtraBold 84, `\pos(540,330)`), 3 s end card with
   `tpad=stop_mode=clone:stop_duration=3` + `apad`. 2 per day from the episode (best 30–60 s stories), ending card "full episode on the profile/channel",
   related video = the episode.
10. **Covers:** rendered as Remotion stills (`npx remotion still <bundle> Thumb out.png --props='{"v":"ep5"}'`). YouTube 1280×720 + Reel 9:16 from high-res sources; big face/object, 2–4 word headline.
11. **Delivery folder:** YouTube MP4 1080p + `.srt` + thumbnail + texts (title, description, tags) / Instagram MP4 +
    caption / Shorts. After publishing and checking, delete renders and intermediates (keep sources, scripts, music, texts).

## Remotion render flags that survived
`npx remotion render src/index.ts <Comp> out/x.mkv --codec h264-mkv --crf 12 --image-format jpeg --jpeg-quality 95 --concurrency 2`
- `--x264-preset slow` hangs: "FFmpeg closed its Remotion shared-memory ACK pipe with N frame(s) pending". Remove it.
- `h264-mkv` skips the fast-start copy (saves disk); mux to MP4 at the end.
- High concurrency + PNG frames fill RAM → swap fills the disk → render dies.
- Variants (Reels/Shorts) = same composition with a prop (`shorts: boolean`) and two `<Composition>`s.
- `interpolate` needs a strictly increasing inputRange: guard the last shot (`c1 > c0 ? interpolate(...) : 1.04`).
- Several projects can share one `node_modules` via symlink.

## Rendering on a small disk
- Each Remotion render copies `public/` — keep ≥ 3 GB free; use a per-episode public dir of hard links
  (`--public-dir`), a prebuilt bundle, render in halves with `--muted`, concat, mix audio in ffmpeg.
- `node_modules` may vanish: `npm ci` before rendering.
- Headless Chrome batches leave `code_sign_clone` copies after a browser update that can fill the disk; clean stale ones.

## Real footage from Canva (Pro library)
- One design 1920×1080, one video per page: click result → right-click → "Set video as background"; Cmd+Enter = new page.
- Take only 1 clip per search: after adding, the panel inserts "magic recommendations" and results shift.
- Export: Share → Download MP4 1080p, "pages as separate files" → zip → `public/<prefix>NN.mp4`.
  Never delete the zip in the same command as the unzip.
- High-res cover: design 3840×2160 with the photo as background, export PNG.
- Check brightness of each clip: some come out almost black.
