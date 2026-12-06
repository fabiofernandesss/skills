# Asset sourcing: browser, Canva, Commons, YouTube, documents

Real images and real footage beat motion graphics for engagement. This is how to get them
fast, legally, and without breaking the user's accounts. Rights rules from
`voiceover-and-footage.md` §1 still apply to everything here.

## 1. Driving the user's browser

When the user's own logged-in browser is available to you (a Chrome extension such as Claude
in Chrome, or a desktop-control tool), use it for sites where the user has an account
(Canva, ElevenLabs, YouTube Studio). Rules that kept it working:

- Open a **new tab** for your work; never reuse or close the user's tabs. Close yours at the end.
- Say in one line what you are about to do before a long browser stretch ("generating the voice
  in ElevenLabs, ~3 min"). Users interrupt with "where is the video?" when the chat goes quiet.
- Read state with page text, not screenshots, whenever you can (faster, exact).
- Never type passwords or 2FA codes, never accept terms, never pay. Hand those back to the user.
- Coordinates from screenshots are in the screenshot's scale; after a resize, take a new one.
- Avoid elements that open native `alert/confirm` dialogs: they freeze the automation.

### Uploading large files from a browser extension
Extension upload tools are often capped (~10 MB per file). Options that worked:
- show the file in Finder/Explorer and let the user drag it into the page, then you fill the
  form (title, description, tags, language, category, "not made for kids");
- or `split -b 9500000` the file, upload each part to an extra `<input type=file>` you add to the
  page, rebuild it in page JS with `new File(parts)` + `DataTransfer`, dispatch `change` on the
  site's own input, and check the byte size equals the original. Upload parts **one at a
  time** — in parallel the connection drops.

## 2. Canva stock video and photos (user's Pro account)

Canva Pro's stock library is licensed to the account holder for their projects — good for
"real life" B-roll (hands typing, a city at night, a landscape). Flow:

1. Create a design at the output size (1920×1080 or 1080×1920). One clip per page.
2. Search, click the result, then right-click it → **"Set video as background"** (fills the page
   without cropping logic of your own). Add a page with Cmd/Ctrl+Enter.
3. **One take per search**: after you add a clip, the panel inserts "magic recommendations" and
   shifts the results; re-search before picking the next one.
4. Share → Download → MP4 1080p, "pages as separate files" → a zip in Downloads. Unzip into
   `public/clips/` with sequential names (`v01.mp4…`) and keep a catalogue line per clip
   (what it shows, where it is used). Never delete the zip in the same command as the unzip.
5. Stills for covers/thumbnails: a design at 3840×2160 with the photo as background, download
   PNG — never upscale a video frame for a cover (clients rejected it as low quality).
6. Prefer clips of the real places and objects the script names over generic stock.

## 3. Wikimedia Commons and Openverse (CC images)

- Commons rate-limits fast (HTTP 429 / "You are making too many requests" after ~12 API calls).
  Space requests 5–10 s and handle non-JSON responses.
- Download without the API: `https://commons.wikimedia.org/wiki/Special:FilePath/<urlencoded
  name>?width=2400` (SVG → transparent PNG, good for logos at `width=900`), or a standard thumb
  width (500/960/1280) instead of the original.
- Always `file x.jpg`: a wrong name returns an HTML page saved as `.jpg`.
- Shrink huge files: `sips -Z 2400 -s formatOptions 82` (macOS) or ffmpeg scale.
- Licence: public domain / CC0 / CC BY. Avoid BY-SA in paid work unless you accept share-alike.
  Credit every photo on screen in one fixed spot (≥ 22 px, bottom-left) and in the description.
- Openverse API (no key): `https://api.openverse.org/v1/images/?q=...&license_type=commercial`
  when Commons blocks you; licence already filtered.
- Panoramas (4000×1350) don't fill a vertical frame: use them in a horizontal card.
- A logo with white text disappears on a white card: find another version of the logo, don't
  change the card colour (clients reject the odd card out).
- Tell the user when a photo is illustrative (same kind of event, not the event named).

## 4. YouTube: studying references and fetching audio

- Study a reference without downloading it: `yt-dlp --list-formats URL` shows storyboard
  formats `sb0/sb1/sb2` (sprite sheets of keyframes); `--write-auto-subs --sub-langs "pt.*,en.*"
  --skip-download` gives timing and wording. Measure rhythm, pauses and camera; copy only
  the method.
- yt-dlp often needs `--ffmpeg-location <dir-or-binary>` (the system may have no ffmpeg on PATH)
  and a JavaScript runtime for signature challenges; warnings about "n challenge" are usually
  harmless if the download completes.
- Memes / reaction clips: always picture + sound (never a mute GIF, never sound alone), ≤ 2 s
  (speed up with `setpts`+`atempo` to fit), framed inside the design, without the show's music.
  TV clips are what Rights Manager catches most. Give the joke a setup line and ~1 s of silence
  in the narration before the clip; check the first and last 2 frames of every clip with
  `select='eq(n,N)'` (`-ss` is imprecise) — some packs open on a title-card frame.

### Music from YouTube "free beats"
Read the description before using any "free" instrumental. Common terms:
- "free for profit on YouTube and SoundCloud only" → **not** valid for Instagram/TikTok;
- "credit the producer" → put `Beat: "<title>" (prod. <name>)` in the caption;
- no terms → don't use it in paid work.
Renaming a file or stripping metadata does not fool Content ID (it matches the sound). Songs
with famous lyrics cannot be uploaded to YouTube at all; swap them and keep the licence link.

## 5. Documents and tools that may be missing

- PDF → images without poppler (macOS): a small Swift script with PDFKit
  (`PDFDocument`, `page.thumbnail`, `page.string` for text).
- `.docx` text: `unzip -p file.docx word/document.xml` + strip tags.
- No PIL / no ffprobe: contact sheets with ffmpeg only — one labelled thumb per file
  (`scale+pad+drawtext`), then `tile=8x2`; tiling a glob of mixed sizes fails.
- Static HTML → PNG (cards, overlays, covers) without Remotion:
  `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1080,1920
  --default-background-color=00000000 --virtual-time-budget=8000 --screenshot=out.png file://…`
  (`--virtual-time-budget` waits for web fonts and images; the transparent background lets
  you overlay the PNG on video with ffmpeg `overlay`). One process per slide (`?n=3`).

## 6. Generated voices in a browser app (e.g. ElevenLabs)

- The page keeps the last voice/model/settings: read them from the page text instead of
  re-configuring.
- Replace text: click the editor, select all, delete, click again, type the whole text;
  verify the character count in the page text.
- "Generate" may produce two takes and start playing: pause it. The download icon appears only
  when a take finishes, and the displayed duration changes during generation — never estimate
  timing before the file exists. Move the file from Downloads to the project with a versioned
  name.
