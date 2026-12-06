# Speech editing: cuts, speed, levels and re-timing

How to cut real speech (interviews, talking heads, documentaries) and generated narration
without eating syllables, and how to change the voice late without re-timing a whole film by
hand. Every rule here comes from a delivered edit where the cheap version failed.

## 1. Cut points come from the waveform, never from Whisper

Whisper word times are good for captions and bad for cuts: the end of one word is often the
start of the next, and Whisper "completes" a clipped word in its transcript, so
re-transcribing a cut does **not** prove the word survived.

1. Take Whisper's boundary as a hint only.
2. Compute RMS in 10 ms windows and **snap** the cut to the lowest-energy window within
   ±150 ms of the hint.
3. If neither side is quiet (both above about −45 dBFS, words run together), look at bands in
   20 ms windows before choosing:
   - energy drop with strong highs (3.5–8 kHz) = a fricative ("s", "ç", "f"), **not** a pause.
     Cutting there eats the next syllable;
   - a vowel ends where the formant moves: F2 (1.8–3 kHz) rises when the next word starts.
4. Fades on every slice: `afade` in 12 ms, out 40 ms. Never a hard edge on speech.
5. Holding the picture after the last word: pad the audio with silence (`apad`) or freeze the
   frame (`tpad=stop_mode=clone`). The cut to the next shot must land inside that pause.
6. Long pause inside a kept stretch: `silencedetect=n=-38dB:d=0.25`, shorten each to 0.5 s, merge
   silences that are < 0.1 s apart before shortening.
7. **After the render, audit the borders**: list the RMS ±150 ms around every cut in the
   *final* file. Every border that is not silent gets the band check from step 3, by eye on
   the spectrum, before delivery. The one border nobody checked is the one the client hears.

A swallowed last word ("…e agora o mundo") gets a local gain ramp, not a louder clip:
`volume='1+(G-1)*min(1,max(0,(t-T)/0.1))':eval=frame,alimiter`.

## 2. Speed

| Source | How | Why |
|---|---|---|
| Real footage (interview, talking head) | cut breaths first, then `setpts=PTS/1.05,fps=30` + `atempo=1.05` on video and audio together into an **intermediate file**; take every time from that file | firmer delivery that still sounds human; mixing pre- and post-speed times is how cues drift |
| Cloud TTS with no (or a too-narrow) speed setting for the chosen model | small `atempo` after generation (1.05–1.10, `-ar 48000 -ac 1`), then re-transcribe and listen to the consonants | accepted on several shipped films; above ~1.10 consonants smear |
| Local TTS clone with a speed parameter | generate at the final speed, never `atempo` afterwards | `atempo` on that engine turned "Faça" into "Passa" |

Users often want narration faster than the generator's default; ask for the factor once, write
it in the brief, and apply it to every new take of the same film.

ElevenLabs specifics that held across a series: no emotion/effect tags at all (`[curious]`,
`[softly]`, `[excited]` produced whispers and an odd tone); fix bad words by rewriting the
text, not by tags.

## 3. Voice chain and levels

- Interview chain: `highpass=f=75`, `afftdn=nr=8`, EQ −1.5 dB at 250 Hz, +2.5 dB at 3.2 kHz,
  compressor 2.5:1, `loudnorm=I=-16`.
- Phone/WhatsApp voice: `highpass=f=80,afftdn=nf=-28,equalizer=f=3500:t=q:w=1.2:g=2.5,
  acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5`; final Reels
  mux `loudnorm=I=-14:TP=-1.0:LRA=9`.
- Match every shot to the median level (cap the correction at ±9 dB) with 50 ms ramps, so
  speakers don't jump in loudness between cuts.
- A narrator between interviews sat 13 dB under the interviews on one documentary — ask; it
  is a director's choice, not a constant.
- Whisper for proper names: `initial_prompt` with the names and slang of the piece (without it a
  brand name came out misspelled).

## 4. New voice, same edit (re-timing map)

Clients rewrite the narration after the edit exists. With ~200 cues written in seconds of the
old voice, re-timing by hand is not an option.

1. Keep every cue in **seconds of the old voice**. A function `F(t)` converts to the new voice.
2. Build the map with `scripts/retime-voice.py old_words.json new_words.json --out tmap.json`:
   it aligns the two Whisper word lists (`difflib.SequenceMatcher`, `autojunk=False`, words
   normalized) and keeps monotonic anchor pairs `[old_start, new_start]`. `F(t)` interpolates
   linearly between anchors.
3. Scenes that did not change re-position themselves; inserted text only stretches the
   neighbouring scene.
4. New scenes that exist only in the new voice: write their times in new-voice seconds with a
   marker (`t + 1000`); the script's `F` returns `t − 1000` for those. Ugly, but one prop system.
5. The script prints a warning for every stretch with no anchor for > 4 s or a local slope
   outside 0.6–1.6 — rewritten passages. Linear interpolation is wrong exactly there: check
   those cues by ear.

## 5. Pauses for reading

"Stay longer on this information" with no new speech = insert **silence into the voice**,
never stretch the animation: everything is anchored to words, so the scene stretches itself.

- Cut point: the lowest RMS in a ~120 ms window between the end of one sentence and the start
  of the next (hop 10 ms, moving average of 6). Whisper's word end missed the silence.
- `pauses.json = [[seconds_in_voice, duration], …]`; `F(t)` adds all earlier pauses; captions
  shift by the same amount.
- Accepted values: +2.0 s for a list of three names, +1.6 s for a spoken number, +3.4 s for a
  number shown on screen only.

## 6. Swapping a source for a better one (same take, higher resolution)

1. Rebuild the intermediate with the identical processing (same speed, scale, crf).
2. Prove alignment before re-cutting: audio cross-correlation at 5 points (expect offset 0 ms,
   corr ≈ 1.0) and a frame difference near 1/255. Then mattes, cuts and captions stay valid.
3. Check the 4K is real detail: Laplacian variance of the native frame vs. the same frame
   downscaled to 1080 and back up. A ratio near 2 = real detail. Tell the client when the
   gain is modest.

Low-resolution sources (WhatsApp 576×1024) are upscaled **before** Remotion:
`fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6:5:5:0`, crf 14. Remotion scaling a small
clip looks soft.

iPhone HDR (HLG) clips look grey and washed out unless tone-mapped:
`sidedata=mode=delete:type=DISPLAYMATRIX,transpose=1,zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p`
as `ffmpeg -noautorotate -i in.mov -vf "…" -c:v libx264 -crf 14 out.mp4` (`-noautorotate` goes
**before** `-i`; drop the rotation matrix and rotate explicitly, otherwise it rotates twice).
`transpose=1` matches a portrait iPhone clip; read the clip's rotation first.
The `zscale` filter needs an ffmpeg build with zimg (the `imageio-ffmpeg` static binary has it).

## 7. Talking-head segment table

Keep the edit as data: `[{a, b, z: [[t, zoom], …]}, …]` in source seconds, plus `q(t)` that maps
a source time to the edited frame. Each segment = `OffthreadVideo startFrom` + an `<Audio>` slice
of the cleaned voice. Change the zoom on every cut (1.00 / 1.07 / 1.12 / 1.17) with a 4-frame
eased move inside the segment. Re-cutting one segment then never touches the others, and
overlays end at `q(next.a)` so a paper strip never leaks into the next sentence.
