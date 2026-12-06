# Production lessons (from shipped social videos)

What changed results on real reels, explainers and documentary series. Read when making
social/creator content or a news/documentary piece. These are tested defaults, not laws:
the brief and the user's identity win.

## Content

- **Real images whenever a company, person or place is named**: founders, logos, buildings,
  from official press kits, Wikimedia Commons or CC0, credit in one fixed spot. A news story
  told only with motion graphics reads as boring.
- **Real footage over cards.** Audiences skip "slides". The looks that worked were paper
  collage over real photos and cinema documentary over real footage (licensed stock, own
  camera, Commons). Graphics only where they explain something.
- **News reels open on the real headline** (clipping with outlet + date), then the question
  in huge type. Sample brand colours from official images; never guess hex values.
- **AI avatar intros:** cut away early (on the first brand name), drop the avatar's own audio
  and re-time its frames to the narration (`scripts/avatar-sync.py`).

## Pace

- Social: a new shot every 1.5–3 s (photo whips 0.18 s, punch-ins). Cap stacked punch-ins at
  ≤ 3.5 % total — they push edge content past the side margins.
- Documentary/long YouTube: 3–6 s per shot, slow push-ins, a calm stretch before every reveal.
- Inside a shot, convert voice cues with one helper (`useAt(shotStart)(absCue)`); never mix
  absolute and shot-local time.

## Sound

- Default SFX: soft mouse clicks on cuts ~20 dB under the voice, typing ~25 dB under
  (`scripts/sfx.py`; `sfx-earshot.py` when installed). Loud generic whooshes and synthesized
  typewriter clacks were rejected; for typing use a real CC0 recording, one key per character.
- Music: the user's or client's track, or a licensed real track (Openverse CC0/CC BY, credited).
  Code-generated music is a placeholder for timing only — it was rejected as final music.
- Many creators add music inside the platform app: offer a no-music version (voice + SFX).

## Testing hooks

Same video, same caption body; change only the on-screen hook and the first caption line.
Publish as test posts (e.g. Instagram trial Reels) and compare watch time and sends/saves
after 48 h.

## Renders on small disks

Render with `--public-dir` holding only this project's assets (every bundle copies the whole
`public/`), and delete `remotion-webpack-bundle-*` / `remotion-*-assets*` from the temp folder
after renders.
