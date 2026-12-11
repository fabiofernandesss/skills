---
name: video-editing-playbook
description: "Field-tested playbook for editing short-form and YouTube videos with ffmpeg, headless Chrome text overlays and Remotion: Reels/Shorts/Stories (9:16), feed-safe text, Instagram 4:3 long cuts, YouTube 16:9 documentary series, AI voice (ElevenLabs) pacing, cutting on real silence, meme inserts, music levels, freeze/flash checks, AI-generated B-roll (Veo) and publishing limits. Use when editing, assembling, cutting, captioning, re-timing or reviewing a video before posting, or when a video 'looks off' (frozen frame, word eaten at a cut, text under the platform UI, empty thumbnail)."
---

# Video Editing Playbook

Rules and recipes learned from ~2 months of shipped videos (Reels, Stories, B-roll with hook text,
a 5-episode YouTube documentary series, paid-boost cuts). Each rule exists because a real video
was rejected by the creator or the audience without it.

For motion design built in Remotion (kinetic type, 3D, scene recipes) use the sibling skill
`cinematic-motion-director`. This skill is the editing side: assembling footage, text, voice, cuts,
checks and delivery.

## Golden rules (read these even if you read nothing else)

1. **Frame 0 is complete.** No fade/slide/pop-in at the start: Instagram uses frame 0 as the grid thumbnail.
2. **Text lives in the safe zone**: 9:16 → y 300–1500, x 40–900. Draw the 4:5 feed box (y 285–1635) on test frames.
3. **Text never covers the face.** Check frames across the whole clip; people move.
4. **No box behind hook text** unless asked. Two type families (heavy sans + big italic serif), white, soft shadow, dark gradient.
5. **Cut on real silence from the waveform, never on Whisper timestamps.** Whisper ends words early and eats syllables.
6. **No frozen frames.** A clip shorter than its slot holds its last frame; check every slot (clip length ≥ slot + offset).
7. **Check the frames around every splice and every meme** (last 2 / first 2 frames) for flashes of the previous shot or a cut caption.
8. **AI voice: no emotion tags, speed it up** (atempo 1.05–1.15). Tags like whisper/curious/excited sound fake.
9. **Instagram version: no background music** (the creator adds it in-app). **Exception:** a Reel that will be boosted ships with our own licensed track, because catalog music blocks boosting.
10. **Real people and real places beat cards and abstract graphics.** Graphics only on top, to explain.
11. **Never zoom a low-res frame for a cover/thumbnail.** Use a source ≥ the final size.
12. **Respect the cost cap of paid generators** and never generate images/video of a person without permission.
13. **Approve before posting.** Deliver files + caption; the human posts unless told otherwise.

## Map: open only what the step needs

| Step | File |
|---|---|
| ffmpeg recipes (cover-crop, overlay, zoom on photo, concat, HDR iPhone, rotation, contact sheets) | `references/ffmpeg-recipes.md` |
| Formats, durations, safe zones per platform | `references/formats-and-safe-zones.md` |
| Hook text and captions on screen | `references/on-screen-text.md` |
| Voice (TTS), speed, silence, music, ducking, SFX | `references/voice-and-audio.md` |
| Cuts, splices, memes, freeze/flash checks | `references/cuts-and-splices.md` |
| AI-generated footage and images (prompts, cost, what glitched) | `references/ai-footage.md` |
| Style: what worked, what was rejected | `references/style-direction.md` |
| Horizontal film → vertical cuts (crop per segment, lower-thirds, multi-speaker joins) | `references/vertical-cutdowns.md` |
| Long-form series workflow (script → voice → Remotion → cuts) | `references/series-workflow.md` |
| Publishing: limits, file size, boosting, cleanup | `references/publishing.md` |
| Final checklist before delivery | `references/qa-checklist.md` |
| Text overlay script (HTML → transparent PNG → ffmpeg + check sheet) | `scripts/text_overlay.py` |
