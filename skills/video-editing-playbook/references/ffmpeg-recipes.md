# ffmpeg recipes

All recipes output 1080×1920, 30 fps, H.264 (`-crf 18 -preset medium`), `yuv420p`, `-movflags +faststart`.
If `ffprobe` is missing, read duration from `ffmpeg -i file` stderr (`Duration: HH:MM:SS.xx`).
Portable ffmpeg without Homebrew: `pip install imageio-ffmpeg` → `imageio_ffmpeg.get_ffmpeg_exe()`.

## Cover-crop any source to 9:16
```
scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30
```
For 16:9 use `1920:1080`. For a vertical photo inside 16:9 use *contain + blurred copy behind*
(never cut a face in half):
```
[0:v]split[a][b];[a]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,boxblur=30[bg];
[b]scale=1920:1080:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2
```

## Transparent text/graphics overlay
Render the layer as a 1080×1920 PNG with alpha (HTML in headless Chrome or PIL), then:
```
ffmpeg -i video.mp4 -loop 1 -i layer.png -filter_complex "[0:v]<cover-crop>[v];[v][1:v]overlay=0:0:shortest=1,format=yuv420p[o]" -map "[o]" -map 0:a? ...
```
Always `-loop 1` + `shortest=1`: without it the single-frame PNG can vanish after the first scene of a concatenated
source (caught in testing: text only on the first 3.7 s of an 11 s reel).
Headless Chrome, transparent background:
```
"Google Chrome" --headless=new --disable-gpu --hide-scrollbars --window-size=1080,1920 \
  --default-background-color=00000000 --virtual-time-budget=6000 --screenshot=$PWD/layer.png file://$PWD/layer.html
```
`--virtual-time-budget` gives web fonts time to load. HTML `body{background:transparent}`.

## Slow push-in on a still photo (subtle motion)
Upscale first to avoid zoompan jitter, 1.00 → 1.06 over the shot:
```
-loop 1 -i photo.jpg -vf "<cover-crop>,scale=2160:3840,zoompan=z=1+0.06*on/N:x=iw/2-iw/zoom/2:y=ih/2-ih/zoom/2:d=1:s=1080x1920:fps=30" -t SECONDS
```
(N = frames in the shot.) More than ~6 % reads as "effect"; the creator wanted "only screen movement".

## Scenes → one file
Encode each scene with identical settings, then concat without re-encode and add a silent track
if the platform needs audio:
```
ffmpeg -f concat -safe 0 -i list.txt -f lavfi -i anullsrc=r=44100:cl=stereo -shortest -t 11 -c:v copy -c:a aac out.mp4
```
Assert every scene file is ≥ its slot length (−0.05 s) before concatenating: a short source = frozen frame.

## iPhone footage (HDR + rotation)
iPhone .MOV is often HLG HDR and carries a display-matrix rotation. Washed/grey colours or a sideways
video mean one of these was ignored:
```
-noautorotate -i IMG.MOV -filter_complex "[0:v]sidedata=mode=delete:type=DISPLAYMATRIX,transpose=1,
zscale=tin=arib-std-b67:min=bt2020nc:pin=bt2020:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,
tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,<cover-crop>[v]"
```
Check one frame for orientation first (transpose=1 clockwise, 2 counter-clockwise). WhatsApp-forwarded
video is already SDR: skip the tonemap, but still check rotation (`-display_rotation:v:0 0` + `transpose=clock`).

## Check sheets (look before you deliver)
Frames across the clip with the 4:5 feed box drawn in red:
```
ffmpeg -i out.mp4 -vf "fps=0.5,drawbox=0:285:1080:1350:red:4,scale=270:-1,tile=6x1" -frames:v 1 check.jpg
```
Exact frame N (seeking with `-ss` is imprecise around cuts): `-vf "select='eq(n\,N)'" -vframes 1`.
Scene-cut list: `-vf "select='gt(scene,0.3)',showinfo"` or `scdet`; flag shots < 0.9 s.

## Final mux: loudness + embedded cover
```
ffmpeg -i render.mkv -i cover.png -map 0:v -map 0:a -map 1:v -c:v:0 copy -c:v:1 png -disposition:v:1 attached_pic \
  -af loudnorm=I=-14:TP=-1:LRA=11 -c:a aac -b:a 320k -ar 48000 -movflags +faststart out.mp4
```
Cover = frame 0 of the video (`remotion still --frame=0`), also exported as JPG (`-q:v 2`).

## Shell gotchas
- zsh does not word-split `for x in $LIST`: use an array `"${A[@]}"` or run the loop in `bash -c`.
- ffmpeg inside `while read` eats stdin: add `-nostdin`.
- `drawtext` escapes like `%{pts\:hms}` break easily: avoid them in batch scripts.
- Never `rm` with a variable glob; never delete source films.

## Speed
Video and audio together: `setpts=PTS/1.05` + `atempo=1.05`. Squeeze a long meme into 2 s:
`setpts=PTS/k,atempo=k` (chain atempo filters if k > 2).

## Size for phones / uploads
Files > ~30 MB often fail to reach a phone by chat; target bitrate ≈ `25*8192/seconds - audio_kbps` kbps.
Browser-automation uploads may cap at ~10 MB per file: re-encode (crf 20) or split
(`split -b 9500000`) and rejoin on the page; verify byte size matches.

## Downloads
Memes/reference clips: `yt-dlp --ffmpeg-location <dir> -f "bv*+ba/b" URL`; always with audio.
Wikimedia Commons rate-limits: fetch standard thumb sizes (500/960/1280/2048 px) with 6–10 s pauses.
