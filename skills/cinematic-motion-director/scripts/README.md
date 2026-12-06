# Scripts

Run them from the Remotion project root as `node <skill-dir>/scripts/<name>` or
`python3 <skill-dir>/scripts/<name>`, where `<skill-dir>` is the folder that holds this skill's
`SKILL.md` (e.g. `~/.claude/skills/cinematic-motion-director` or
`.agents/skills/cinematic-motion-director`).

## Needs only Remotion (no extra installs)

These use Remotion's own packages and its bundled ffmpeg (`npx remotion ffmpeg`), so they work
in any Remotion project. They are the required review gate; the technical check on the final MP4 needs a system
`ffmpeg` (commands in `references/documentary.md` §7).

| Script | What it does |
|---|---|
| `review-frames.mjs` | stills across the timeline; `--every 1 --sheet` = one contact sheet |
| `rhythm-audit.mjs` | measures the rendered video: motion energy, cuts, dead stretches, cuts vs voice pauses (`--audio`), vs beats (`--beats`), loop seam (`--loop`) |
| `beat-map.mjs` | music → BPM, beats, downbeats, drop, sections (JSON) |
| `voice-map.mjs` | voiceover → words / phrases / pauses (ElevenLabs alignment, STT, or script + pauses) |
| `footage.mjs` | search (CC first) / fetch / import / moments / clip / credits for B-roll |

## Optional (install only when the step needs it)

| Script | Needs | What it does |
|---|---|---|
| `shot-pass.py` | `pip install pillow` + system `ffmpeg` | per-shot spacing pass (3 frames per shot) or a sheet every N s |
| `cut-breaths.py` | `pip install numpy` (+ `faster-whisper` for `--verify`) + `ffmpeg` | removes breaths/dead air from real footage, writes a time map, `--verify` fails on missing words |
| `retime-voice.py` | stdlib only | new narration take → anchor map so old cues follow the new voice; `--selftest` |
| `person-matte.py` | `pip install mediapipe opencv-python` | person cutout (`person.webm`) + face track (`face.json`) for `motion-kit/depth.tsx` |
| `avatar-sync.py` | `pip install numpy scipy` + `ffmpeg` | re-times an AI-avatar clip's frames to the real narration |
| `sfx.py` | `pip install numpy` | **default SFX track**: soft clicks on cuts, ticks on checkmarks, sub booms |
| `sfx-earshot.py` | an `earshot` clone + `numpy scipy soundfile soxr` | richer designed SFX (252 effects) aligned on measured onsets — use when installed |
| `synth-score.py` | `pip install numpy` | sketch music bed only; never final music |

If an optional tool is missing, say so, use the fallback (`sfx.py` instead of earshot; the
`review-frames` sheet instead of `shot-pass`), and write in the delivery note which check did
not run. Never skip a check silently.

`lib/media.mjs` holds the shared ffmpeg/raw-frame helpers used by the `.mjs` scripts.
