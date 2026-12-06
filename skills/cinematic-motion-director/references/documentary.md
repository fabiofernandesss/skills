# Documentary and narrated videos

For narrated explainers, YouTube documentaries, faceless pieces and talking-head videos that
carry an argument. Read with `voiceover-and-footage.md` (EDIT PLAN, B-roll, sound bites) and
`speech-editing.md` (cuts, speed, re-timing). The style itself (real footage, black title
cards, J/L cuts) is "Documentary (cinema)" in `style-library.md`.

## 1. Story before pictures

- **Never paraphrase the source in order** — it is the most common failure. Extract first:
  audience · the gap they have · a one-line thesis · a spine of 3–6 ideas · the evidence for
  each · the landing. Then choose ONE structure: concept, how-to, list, or story
  (setup → tension → turn → resolution → lesson).
- **Value before evidence.** The thesis lands by the second beat. Test: delete every evidence
  beat — the value must still stand. A frame whose "why" cannot be traced to the thesis is cut.
- **Every frame names a technique**, never "explain": analogy, progressive disclosure,
  before/after, worked example with real numbers, causal chain, callback to the hook. And a
  specific feeling: puzzlement → orientation → "aha" → resolve.
- **Write narration as cues** — "First the snowball. Then the hill. Then the speed." — so each
  visual appears when it is named. 6–20 words per frame; silent frames are allowed.
- **Storyboard before spending anything** (voice, stock, render): 3–12 numbered frames, each
  with time, title, what is on screen, the line, what moves, how it becomes the next frame.
  Render them as one sheet; the user answers by number ("3→4 doesn't work"). Only then
  generate the voice.

## 2. Visual grammar

- Entity → action (on the verb) → consequence → reaction.
- Comparison: the same criterion on both sides. Percentage: a visible proportion. Sequence:
  reveal the path. Accumulation: stack objects.
- Choose 2–3 transition types for the whole piece and repeat them. Keep one consistent
  "stage" across a run of body frames; a transformation stays inside one frame.
- Motion: a move never reverses (no zoom in then out); fast in, slow longer settle — first
  drafts are always too fast, and a transition nobody understood needs ~50 % more time; the
  subject sits near the centre; something always moves, but never the text being read.
- Shape-to-shot transition: anticipate −8 %, grow while painting the next shot's background
  colour, new content enters at 93→100 % of the grow.

## 3. Timing

- **Anchor every overlay to a spoken phrase, not to a second**:
  `{"phrase": "47 reais", "occurrence": 1, "at": "start|end|middle", "nudge_s": 0}`. Anchors
  survive re-cuts, speed changes and new voice takes.
- Switch scene when the next line starts (T(next) + 0.05 s), never before — earlier cuts
  off the payoff. Fade out 0.18 s before the next scene; > 0.3 s of empty frame reads as
  frozen.
- Minimum hold: a chip ≥ 1 s, a website screenshot ≥ 2 s. Counters reach their value on the
  word that says it.
- Graphic-card density on talking heads: < 60 s → a card every 6–8 s; 1–3 min → 8–12 s;
  3–10 min → 12–20 s; 10–30 min → 20–35 s. Dense content ×0.7, reflective ×1.5. A card held
  > 15 s needs a staged, multi-step reveal.
- Card type (portrait ≈ landscape × 1.3): hero title 88–132 px, body 30–40 px, chips 18–22 px,
  data numbers 64–88 px, side padding 24–36 px.
- **Speed-up after building:** build at 1×, then play the whole timeline 1.1× in a master
  (Remotion: `playbackRate` on the nested video / scale every cue by 1/1.1), voice through
  `atempo`, SFX cues at t/1.1. Speeding up the finished MP4 instead (`setpts=PTS/1.1,fps=30`)
  re-encodes and drops about 1 frame in 11.
- **Replacing one narration line:** regenerate only that block, splice it in the middle of the
  longest silence with ~0.20 s of clean room on each side, re-transcribe, shift every later
  word index by the word-count delta.
- Scripted narration: align the Whisper words to the script 1:1 (`difflib`) so captions and
  scenes use script word indices; check phrase → index → time, token counts and gap-free
  coverage.

## 4. Captions

- **The caption is the speech; the picture shows what the speech does not.** Never repeat
  large on screen a number or name the caption already shows.
- Manual grouping (when not using `@remotion/captions` `createTikTokStyleCaptions`, see
  `talking-head-captions.md`): break at a pause ≥ 500 ms, sentence end, comma + ≥ 250 ms, or a reset word
  ("but", "so"). Max 6 words / 2.5 s per group (1–3 words for TikTok style), min 2 words /
  0.5 s. `in = first.start − 0.05` (within 2 frames), `out = min(next.in − 0.05, last.end + 0.6)`; the window
  must contain all its words.
- Whisper word starts run ~80 ms late, up to 0.5 s on the first word after a pause: advance
  ~70 ms and snap first-words-after-pause to `silencedetect` onsets (−45 dB) with 40 ms lead.
- Default captions are verbatim. **Editorial captions** only when the user wants that style:
  show 70–85 % of words — drop fillers, fold self-corrections. Emphasis
  split ≈ 70 % plain / 20 % lift / 8 % emphasis / 2 % climax. One accent colour, one family
  with two weights. Per-word stagger by tone: 40 ms urgent, 80 ms conversational, **150 ms
  documentary**, 250 ms+ ceremonial. Break the rhythm once every ~30 s.
- Size: as in `talking-head-captions.md` (≥ 56 px on 1080×1920; a hook line about twice
  that; on 16:9 ≥ 40 px). Contrast by the luma of the caption area: < 60 plain light text; 60–180 add a scrim; > 180 opaque text +
  scrim.
- Face: in every 0.3 s window at least 30 % of the face stays uncovered.
- `clip-path: inset(0 …)` clips accents (Ã, Ç, É): use negative insets. Re-read every
  on-screen line in the voice of who "says" it — pronoun errors survive layout QA.

## 5. Sound

- Whoosh only when something travels; a shape-to-shot change gets a tick or pop. A riser must
  **end** on the reveal (align its end, not its start); one riser per video.
- Levels relative to the voice (peaks, dB under): reveal hit ~12, whoosh ~16, pops and UI
  clicks 20–25 (full table in `sound-design.md`). Never put a hit on the first spoken
  syllable — it sounds like a stutter.
- Repeated SFX: vary pitch per repeat (0.9 / 1.0 / 1.1 / 1.2) and gain ±1–2 dB; on a growing
  list step the pitch up.
- Ambience (room tone, city, nature) is texture, well under the music bed. Music bed level by
  genre in `sound-design.md` (9–13 dB under soft beds, 17–21 dB under dense ones), raised
  where there is no voice; adjust in 3 dB steps.

## 6. Real material and facts

- **Asset manifest**, one row per entity: id, exact entity and version, type (real /
  illustration / reconstruction), source page, file URL, credit, date, usage conditions,
  function (recognise / compare / explain / react), in/out anchors. Track file status
  (planned → downloaded → inspected → in use) separately from clearance: downloaded never
  means cleared. Inspect the source page, not the search result or file name.
- Showing what a product or model does: use the maker's own published examples, credited and
  labelled as the maker's. A model's licence is not the licence of its sample images.
- Recreated interfaces carry a "recreated interface" label and "example" on values, and the
  example maths must add up. Reconstructions say "illustrative reconstruction".
- Fact hygiene: confirm the date of the fact, not of the article; when sources disagree, drop
  the figure; flag single-source claims; no relative dates ("yesterday") — date each item.
- **Every number on screen needs a source** (a timestamp in the speech or a link), or it does
  not go in. News screenshots from outlets are commentary/fair-use territory, not cleared
  material — say so to the user.

## 7. Gates that catch bad output

- **Rehearsal render** before the full one: render ~10 s of the densest stretch. Every element
  within 2 frames of its word, nothing large over the face, loudness OK, one frame from the
  middle of each element checked.
- **Cut QA, target 0/0/0:** repeated phrases, silences > 0.5 s, splices loud on both sides
  (= a clipped word); a before/after frame pair for every splice. Re-transcribe the final cut.
- **Proper names:** transcribe the last seconds *without* a Whisper prompt — a prompt hides a
  swallowed name.
- **Technical gate on the MP4** (system ffmpeg): decodes to the end; black ≤ 0.5 s; silence
  ≤ 1.2 s under −45 dB (ignore the last 0.3 s); −14 ± 1.5 LUFS, true peak ≤ −1 dBTP; no
  placeholder text left.

  ```bash
  ffmpeg -v error -i out.mp4 -f null - && echo decodes-ok
  ffmpeg -i out.mp4 -vf blackdetect=d=0.5:pix_th=0.10 -af silencedetect=n=-45dB:d=1.2 \
    -f null - 2>&1 | grep -E "black_start|silence_start"      # expect nothing
  ffmpeg -i out.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12   # I and True peak
  grep -rnE "\{\{|TODO|lorem|undefined|NaN" src/                    # expect nothing
  ```
- Build contact sheets **from the MP4**, not from stills of the composition, and preview text
  at phone width (~390 px). Lint "0 errors" has missed a label over an image and a black band
  at the bottom of the frame.
- Reviewer contract: someone who did not edit watches real frames and listens, returns at most
  5 issues (timestamp, problem, fix) across clarity, identity, facts, sync/mobile, rhythm, and
  marks each as planned / verified / adjust / not tested.
- Retry discipline: the same check failing twice → stop, explain, change one thing per try.
- Rejected round: regenerate only what was rejected; keep the old sheets (v2, v3…) to compare.
- End every delivery with **what was tested and what was not** ("sound measured, not heard").
