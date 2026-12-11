#!/usr/bin/env python3
"""Hook text over a vertical video: HTML -> transparent PNG (headless Chrome) -> ffmpeg overlay -> check sheet.

Usage:
  python3 text_overlay.py input.mp4 out.mp4 "line one" "big italic middle" "line three" [--top 300] [--rotate cw|ccw]

- Look: heavy sans (Plus Jakarta Sans 800) + Instrument Serif italic, white with shadow, soft dark gradient, no box.
- --top: y of the text block (keep 300..1500; put it where the face is NOT).
- Writes out.check.jpg: 6 frames with the Instagram 4:5 feed box in red. Look at it before delivering.
- Needs Google Chrome and ffmpeg (PATH or `pip install imageio-ffmpeg`).
"""
import argparse, os, shutil, subprocess, sys, tempfile

CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
HTML = """<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@1&family=Plus+Jakarta+Sans:wght@800&display=swap" rel="stylesheet">
<style>
html,body{{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}}
.g{{position:absolute;left:0;right:0;top:{gt}px;height:900px;background:linear-gradient(0deg,rgba(0,0,0,0),rgba(0,0,0,.45) 50%,rgba(0,0,0,0))}}
.t{{position:absolute;left:40px;width:860px;top:{top}px;color:#fff;text-align:center;
   text-shadow:0 4px 24px rgba(0,0,0,.55),0 2px 4px rgba(0,0,0,.4)}}
.a,.c{{font:800 62px/1.05 'Plus Jakarta Sans';letter-spacing:-1.5px}}
.b{{font:italic 118px/.95 'Instrument Serif';letter-spacing:-2px;margin:8px 0 6px}}
</style></head><body><div class="g"></div><div class="t">
<div class="a">{0}</div><div class="b">{1}</div><div class="c">{2}</div></div></body></html>"""


def ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    import imageio_ffmpeg  # pip install imageio-ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("src"); p.add_argument("out"); p.add_argument("lines", nargs=3)
    p.add_argument("--top", type=int, default=300)
    p.add_argument("--rotate", choices=["cw", "ccw"])
    a = p.parse_args()
    if not 300 <= a.top <= 1500:
        sys.exit("--top outside the safe zone (300..1500)")
    ff, tmp = ffmpeg(), tempfile.mkdtemp()
    html, png = os.path.join(tmp, "t.html"), os.path.join(tmp, "t.png")
    open(html, "w").write(HTML.format(*a.lines, top=a.top, gt=max(0, a.top - 300)))
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--window-size=1080,1920",
                    "--default-background-color=00000000", "--virtual-time-budget=6000",
                    f"--screenshot={png}", f"file://{html}"], check=True, capture_output=True)
    rot = {"cw": "transpose=clock,", "ccw": "transpose=cclock,"}.get(a.rotate, "")
    pre = ["-display_rotation:v:0", "0"] if a.rotate else []
    subprocess.run([ff, "-v", "error", "-y", *pre, "-i", a.src, "-loop", "1", "-i", png, "-filter_complex",
                    f"[0:v]{rot}scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,fps=30[v];"
                    "[v][1:v]overlay=0:0:shortest=1,format=yuv420p[o]", "-map", "[o]", "-map", "0:a?",
                    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "160k",
                    "-movflags", "+faststart", a.out], check=True)
    sheet = os.path.splitext(a.out)[0] + ".check.jpg"
    subprocess.run([ff, "-v", "error", "-y", "-i", a.out, "-vf",
                    "fps=0.5,drawbox=0:285:1080:1350:red:4,scale=270:-1,tile=6x1", "-frames:v", "1", sheet], check=True)
    print(a.out, sheet)


if __name__ == "__main__":
    main()
