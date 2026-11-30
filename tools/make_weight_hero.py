"""Makes the pictures for the home page weight band, where the vials stand in front of the headline.

Run from the repo root:  python -I tools/make_weight_hero.py
Nov 30 2026, Dourado: the band must be one picture end to end, the vials much bigger and the hero, overlapping the
words the way Hims layers its product over type. So the band is built from two pictures that line up exactly:
  wband-<size>.webp        the whole studio photo, cut wide, its plain backdrop stretched out to the edges
  wband-<size>-front.webp  the same cut with everything but the vials made clear
The page puts the headline between the two, so the vials pass in front of the letters. Because both come from the same
photo, the front picture is invisible except where it covers the words.
Source: assets-in/lifestyle/goal-weight.jpg, 2400 by 1792. Output: public/images/products/. Uses ffmpeg and numpy.
"""
import subprocess
import sys
from collections import deque
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets-in" / "lifestyle" / "goal-weight.jpg"
OUT = ROOT / "public" / "images" / "products"
W, H = 2400, 1792
# The three vials in the source, measured Nov 30 2026: left, right, top of the caps, bottom of the bases.
VX0, VX1, VY0, VY1 = 754, 1645, 525, 1277
# name: (stage width over height, share of the stage height the vials take, where their top sits, output widths)
CUTS = {
    "wband": (1.6, 0.64, 0.315, (1280, 2000)),         # desktop and tablet
    "wband-phone": (0.75, 0.56, 0.335, (800,)),        # phones, a tall stage
}


def load():
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(SRC), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)


def vial_mask(img):
    """1 where a vial is. The backdrop is plain along each row, so a pixel that differs from the row's backdrop colour
    is vial. Holes inside the glass are filled by flooding the backdrop in from the edges at quarter size."""
    a = img.astype(np.int16)
    side = np.concatenate([a[:, :520], a[:, 1880:]], axis=1)
    bg = np.median(side, axis=1)[:, None, :]
    diff = np.abs(a - bg).max(2)
    raw = diff > 12
    box = np.zeros_like(raw)
    box[VY0 - 30:VY1 + 20, VX0 - 40:VX1 + 40] = True
    raw &= box
    q = raw[::4, ::4]
    hq, wq = q.shape
    outside = np.zeros_like(q)
    dq = deque()
    for x in range(wq):
        dq.append((0, x)); dq.append((hq - 1, x))
    for y in range(hq):
        dq.append((y, 0)); dq.append((y, wq - 1))
    while dq:
        y, x = dq.popleft()
        if y < 0 or x < 0 or y >= hq or x >= wq or outside[y, x] or q[y, x]:
            continue
        outside[y, x] = True
        dq.extend(((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)))
    filled = np.repeat(np.repeat(~outside, 4, 0), 4, 1)[:H, :W]
    m = (raw | (filled & box)).astype(np.float32)
    # feather the edge by two pixels so the vials sit softly on the letters
    for axis in (0, 1):
        m = (np.roll(m, 1, axis) + m * 2 + np.roll(m, -1, axis)) / 4
    return np.clip(m * 255, 0, 255).astype(np.uint8)


def cut(img, mask, ratio, share, top):
    vh = VY1 - VY0
    sh = int(round(vh / share)); sw = int(round(sh * ratio))
    y0 = int(round(VY0 - top * sh)); x0 = int(round((VX0 + VX1) / 2 - sw / 2))
    pad = max(0, -x0, -y0, x0 + sw - W, y0 + sh - H)
    big = np.pad(img, ((pad, pad), (pad, pad), (0, 0)), mode="edge")
    bigm = np.pad(mask, ((pad, pad), (pad, pad)), mode="constant")
    sl = (slice(y0 + pad, y0 + pad + sh), slice(x0 + pad, x0 + pad + sw))
    return big[sl], bigm[sl]


def save(arr, path, width, alpha=None):
    h, w = arr.shape[:2]
    oh = int(round(width * h / w / 2)) * 2
    if alpha is None:
        fmt, data = "rgb24", arr
    else:
        fmt, data = "rgba", np.dstack([arr, alpha])
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", fmt, "-s", f"{w}x{h}", "-i", "-",
                    "-vf", f"scale={width}:{oh}:flags=lanczos", "-c:v", "libwebp", "-quality", "86", str(path)],
                   input=np.ascontiguousarray(data).tobytes(), check=True)
    print("wrote", path.relative_to(ROOT).as_posix(), f"{width} by {oh}")


def main():
    img = load()
    mask = vial_mask(img)
    for name, (ratio, share, top, widths) in CUTS.items():
        rgb, m = cut(img, mask, ratio, share, top)
        for wd in widths:
            save(rgb, OUT / f"{name}-{wd}.webp", wd)
            save(rgb, OUT / f"{name}-{wd}-front.webp", wd, alpha=m)
    return 0


if __name__ == "__main__":
    sys.exit(main())
