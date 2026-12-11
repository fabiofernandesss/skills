# Voice and audio

## AI voice (ElevenLabs, cloned voices)
- **No tags at all** (`[curious]`, `[softly]`, `[whispers]`, `[awe]`, `[slowly]`, `[excited]`, even `[playful]`/`[pause]`
  were dropped). Tags produced whispery or strange delivery.
- Generate the whole script at once (one single text), not part by part, so the tone is consistent.
- Output is slow: speed with `atempo` **before** normalizing/transcribing. History: 1.07 → 1.12 → settled 1.05 for
  episodes; IG cut got an extra ×1.10–1.15 on the voice only (memes keep normal speed). Short answers: 1.07.
- Rescale every timestamp by the same factor after speeding (or re-transcribe the fast file).
- The web app remembers the **last voice used**: always pick the voice and confirm its name on screen before generating.
- Wait ~6 s after reloading the TTS page before typing.
- Choppy voice with many breaths (fix only if it happens):
  `silenceremove=start_periods=1:start_threshold=-24dB:stop_periods=-1:stop_duration=0.1:stop_threshold=-24dB:stop_silence=0.08`

## Real voice (talking head)
- Speed 1.04–1.10 (1.05 typical). Cut breaths/pauses **before** speeding.
- Keep his words; only trim repetitions. Never swap his vocabulary for marketing jargon.

## Music
- Instagram versions: **no music bed** (creator picks music in-app). File suffix `-SEM-MUSICA` if both exist.
- **Exception — boosted Reels:** catalog music blocks boosting the organic post; deliver with our own licensed track
  already mixed and tell the creator not to add IG music.
- YouTube: music bed at **~−13 dB under the voice**, sidechain ducking `threshold=0.02:ratio=3`. Stronger ducking was
  rejected ("don't bring something the first episode didn't have"); too low also rejected.
- Licensed sources: Openverse / Kevin MacLeod etc. — prefer CC BY (credit in description), avoid BY-SA.
- One different track per episode; liked: orchestral/medieval with violin that starts in suspense and rises.
  Rejected: electronic/corporate beds, and specific tracks once vetoed are vetoed for the whole series.
- A track can be split into stages (intro loop → rise on the turn → violin at the end), but on a re-cut rebuild the
  music continuously on the new timeline (no jumps at splices). Stop-down to silence before a reveal works.

## Sound effects
Restrained: key clicks on typed text, hits on impact titles, one riser → silence → impact per video at most.
Whooshes depend on the creator: one documentary series used soft whooshes on cuts; another project vetoed any
transition sound. Ask or follow the existing series; when in doubt, none (at most a very quiet click).
Mix example: voice + fx×0.7 (+ music bed for YouTube).

## Memes
Always video **with its sound** (never audio-only, never silent GIF), ≤ 2 s (speed up longer ones), inserted
right after the punchline word, about one every ~18 s in a documentary. Trim silence before/after the clip.
Some pack clips start with 1 frame of a title card: skip ≥ 0.07 s **only on those**. Don't use two clips with the
same person in one episode.
