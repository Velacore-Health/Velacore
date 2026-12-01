"""Cuts the two people out of the walk photo, so the home page can set its headline behind them.

Run from the repo root:  python -I tools/make_why_hero.py
Nov 30 2026, Dourado asked for the Why headline to sit behind the couple, the way program names sit behind the vials.
The vials stand on a plain studio wall and are found by colour. People in front of trees are not, so this tool uses
an open source model that finds people, u2net human segmentation, run on this computer with onnxruntime. The model
file is not in the repo: _models/u2net_human_seg/u2net_human_seg.onnx, see docs/installs.md for the source.

The model looks at a 320 pixel square, so each person is cut from a close crop of their own for a sharp edge.
Output: public/images/lifestyle/wellness-front.webp, the same 1600 by 894 as wellness.webp, clear except the top of
the man's hair.
Source: assets-in/lifestyle/wellness.jpg, 2752 by 1536. Uses ffmpeg, numpy and onnxruntime.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np
import onnxruntime as ort

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets-in" / "lifestyle" / "wellness.jpg"
MODEL = ROOT / "_models" / "u2net_human_seg" / "u2net_human_seg.onnx"
OUT = ROOT / "public" / "images" / "lifestyle" / "wellness-front.webp"
W, H = 2752, 1536
# close crops, left, top, size: the man, the woman, measured Nov 30 2026. They overlap so nothing between is lost.
CROPS = [(950, 130, 520)]      # a close crop around the man's head, the only part the headline reaches
# Later Nov 30 2026, Dourado: with both people cut out whole you could see the outline, it looked pasted on. Only the
# top of the man's hair meets the letters, so only that is laid over: these source rows and columns, fading out
# downward well before the face.
KEEP_X = (1090, 1330)
FADE_Y = (285, 335)            # fully there above the first row, gone by the second


def ff(args, data=None):
    return subprocess.run(["ffmpeg", "-v", "error", *args], input=data, capture_output=True, check=True).stdout


def resize(arr, w, h, fmt):
    ah, aw = arr.shape[:2]
    raw = ff(["-f", "rawvideo", "-pix_fmt", fmt, "-s", f"{aw}x{ah}", "-i", "-", "-vf", f"scale={w}:{h}:flags=bicubic",
              "-f", "rawvideo", "-pix_fmt", fmt, "-"], np.ascontiguousarray(arr).tobytes())
    return np.frombuffer(raw, np.uint8).reshape((h, w, 3) if fmt == "rgb24" else (h, w))


def main():
    img = np.frombuffer(ff(["-i", str(SRC), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]), np.uint8).reshape(H, W, 3)
    sess = ort.InferenceSession(str(MODEL), providers=["CPUExecutionProvider"])
    name = sess.get_inputs()[0].name
    mask = np.zeros((H, W), np.float32)
    for x, y, s in CROPS:
        small = resize(img[y:y + s, x:x + s], 320, 320, "rgb24").astype(np.float32)
        small = small / max(1.0, small.max())
        small = (small - np.array([0.485, 0.456, 0.406], np.float32)) / np.array([0.229, 0.224, 0.225], np.float32)
        pred = sess.run(None, {name: small.transpose(2, 0, 1)[None]})[0][0, 0]
        pred = (pred - pred.min()) / max(1e-6, pred.max() - pred.min())
        big = resize((pred * 255).astype(np.uint8), s, s, "gray").astype(np.float32) / 255
        mask[y:y + s, x:x + s] = np.maximum(mask[y:y + s, x:x + s], big)
    # Later still, Dourado saw letters showing through the edge of the hair. A white letter peeking through dark hair
    # is far easier to see than a hair's width of background carried along, so the edge is no longer pulled in. The
    # model's own edge is kept as it is, and any dark pixel within five pixels of it counts as hair too, which
    # catches the loose strands the model rounds off.
    a = np.clip((mask - 0.3) / 0.3, 0, 1); a = a * a * (3 - 2 * a)
    near = (mask > 0.3).astype(np.float32)
    for _ in range(5):
        near = np.maximum(near, np.maximum(np.maximum(np.roll(near, 1, 0), np.roll(near, -1, 0)),
                                           np.maximum(np.roll(near, 1, 1), np.roll(near, -1, 1))))
    lum = img.astype(np.float32) @ np.array([0.299, 0.587, 0.114], np.float32)
    a = np.maximum(a, near * np.clip((112 - lum) / 30, 0, 1))
    for axis in (0, 1):                                    # one soft pixel, so the edge is not jagged
        a = (np.roll(a, 1, axis) + a * 2 + np.roll(a, -1, axis)) / 4
    yy = np.clip((FADE_Y[1] - np.arange(H, dtype=np.float32)) / (FADE_Y[1] - FADE_Y[0]), 0, 1)
    xx = np.zeros(W, np.float32); xx[KEEP_X[0]:KEEP_X[1]] = 1
    a = a * (yy * yy * (3 - 2 * yy))[:, None] * xx[None, :]
    alpha = (a * 255).astype(np.uint8)
    data = np.dstack([img, alpha])
    ff(["-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-i", "-", "-vf", "scale=1600:894:flags=lanczos",
        "-c:v", "libwebp", "-quality", "88", str(OUT)], np.ascontiguousarray(data).tobytes())
    print("wrote", OUT.relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main())
