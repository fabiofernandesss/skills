# Formats, durations and safe zones

| Piece | Size | Notes |
|---|---|---|
| Reel / Short / Story | 1080×1920, 30 fps | Text y 300–1500, x 40–900. Right column (x > 910) = like/comment/share. |
| Instagram feed view of a Reel | center 4:5 crop, y 285–1635 | Most people never tap to expand: everything important inside this box. |
| Instagram long episode | 1440×1080 (4:3) | Chosen over 9:16 for documentary. ≤ 3:00 (Reels > 3 min are not recommended/accepted). Aim 2:55–2:58. |
| YouTube episode | 1920×1080 | Burned-in captions + `.srt` upload. |
| YouTube Short | 1080×1920 | ≤ 60 s; related video = full episode. |
| YouTube thumbnail | 1280×720 | From a high-res source, never an upscaled video frame. |
| Reel cover | 1080×1920 + 4:5 safe | Face/subject must survive the 4:5 grid crop. |
| Meta "reels bonus" type programs | ≥ 10 s | Made 11 s reels: 3 scenes × 3.67 s. |

Master quality for Reels/Shorts: H.264 CRF 12 (~10 Mb/s), AAC 320k 48 kHz, −14 LUFS (`loudnorm=I=-14:TP=-1:LRA=11`), faststart.

## Scaling 16:9 overlays into 4:3
Overlays designed for 1920×1080 scaled 0.75 and centered. Full-frame backgrounds inside the overlay need
`top:-180, height:1440` or a band shows. Panels take full height.

## Stories
Top (progress bar + name) and bottom (reply field) are covered too: same y 300–1500 rule.
No footer with @handle or "1/5" counters: Instagram already shows it.

## Durations that worked
- Hook-text B-roll: 7–12 s, hook visible from frame 0, caption does the rest ("read the caption").
- Talking answers / stories: ≤ 15 s (some series allowed longer).
- Documentary episode: 3–6 min on YouTube; separate ≤ 3:00 cut for Instagram.
- Meme insert: ≤ 2 s.
