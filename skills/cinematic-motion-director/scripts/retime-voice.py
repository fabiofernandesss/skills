#!/usr/bin/env python3
"""Re-timing map between two takes of the same narration.

Cues are written in seconds of the OLD voice; this builds anchors so F(t) gives the time in
the NEW voice. Inputs are Whisper-style word lists: JSON array of {"word": str, "start": float}
(or {"text":..., "start":...}). Output: {"anchors": [[old, new], ...]} - monotonic.

    python3 retime-voice.py old_words.json new_words.json --out tmap.json
    python3 retime-voice.py --selftest

In the composition: F(t) = linear interpolation over anchors, slope 1 before the first and
after the last anchor. Cues >= 1000 are new-voice-only times written as t + 1000: F returns
t - 1000. Warnings flag long unanchored stretches and odd local slopes - check those by ear.
See references/speech-editing.md section 4.
"""
import argparse
import difflib
import json
import re
import sys
import unicodedata


def norm(w):
    w = unicodedata.normalize("NFKD", w.lower())
    w = "".join(c for c in w if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9%]", "", w)


def load(path):
    with open(path) as f:
        data = json.load(f)
    if isinstance(data, dict):  # {"words": [...]} or {"segments": [{"words": [...]}]}
        data = data.get("words") or [w for s in data.get("segments", []) for w in s.get("words", [])]
    # WhisperX omits "start" on unaligned tokens (numbers, symbols): skip them
    words = [(norm(w.get("word") or w.get("text") or ""), float(w["start"]))
             for w in data if isinstance(w.get("start"), (int, float))]
    if not words:
        sys.exit(f"{path}: no words with a numeric start")
    return words


def anchors(old, new):
    a, b = [w for w, _ in old], [w for w, _ in new]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    pairs = []
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            if a[blk.a + k]:
                pairs.append([round(old[blk.a + k][1], 3), round(new[blk.b + k][1], 3)])
    out = []  # keep strictly monotonic in both axes (after rounding)
    for o, n in pairs:
        if not out or (o > out[-1][0] and n > out[-1][1]):
            out.append([o, n])
    return out


def warnings(anc, gap=4.0):
    for (o0, n0), (o1, n1) in zip(anc, anc[1:]):
        slope = (n1 - n0) / (o1 - o0)
        if o1 - o0 > gap or not 0.6 < slope < 1.6:
            yield f"check {o0:.2f}-{o1:.2f}s old -> {n0:.2f}-{n1:.2f}s new (slope {slope:.2f})"


def F(t, anc):
    if t >= 1000:  # new-voice-only cue
        return t - 1000
    if not anc:
        return t
    if t <= anc[0][0]:
        return anc[0][1] + (t - anc[0][0])
    if t >= anc[-1][0]:
        return anc[-1][1] + (t - anc[-1][0])
    lo, hi = 0, len(anc) - 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if anc[mid][0] <= t:
            lo = mid
        else:
            hi = mid
    (o0, n0), (o1, n1) = anc[lo], anc[hi]
    return n0 + (t - o0) * (n1 - n0) / (o1 - o0)


def selftest():
    old = [(w, i * 0.5) for i, w in enumerate("o codigo foi escrito por alguem".split())]
    # new take: two words inserted after "foi", everything later shifted by +1.0 s
    new_words = "o codigo foi muito antes escrito por alguem".split()
    new = [(w, i * 0.5) for i, w in enumerate(new_words)]
    anc = anchors(old, new)
    assert [o for o, _ in anc] == [0.0, 0.5, 1.0, 1.5, 2.0, 2.5], anc
    assert abs(F(1.5, anc) - 2.5) < 1e-9  # "escrito" moved by +1 s
    assert abs(F(0.5, anc) - 0.5) < 1e-9  # unchanged before the insert
    assert abs(F(3.0, anc) - 4.0) < 1e-9  # slope 1 past the last anchor
    assert abs(F(1002.0, anc) - 2.0) < 1e-9  # new-voice-only marker
    assert len(list(warnings(anc))) == 1  # the insert is flagged
    print("selftest ok")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("old", nargs="?")
    ap.add_argument("new", nargs="?")
    ap.add_argument("--out", default="tmap.json")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        selftest()
        sys.exit(0)
    if not (a.old and a.new):
        ap.error("old and new word files are required")
    anc = anchors(load(a.old), load(a.new))
    if not anc:
        sys.exit("no matching words between the two takes")
    for w in warnings(anc):
        print("warning:", w)
    with open(a.out, "w") as f:
        json.dump({"anchors": anc}, f)
    print(f"{len(anc)} anchors -> {a.out}")
