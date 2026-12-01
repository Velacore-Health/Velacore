"""Makes the small product cut-outs for the four cards under the home page picture and for the menu.

Run from the repo root:  python -I tools/make_card_cutouts.py
Nov 30 2026, Dourado: the cards showed a square photo with its own pale backdrop, which read as a white box on the
coloured card. Each card now carries the product alone, cut from its studio photo, standing on the card and rising a
little above it. Output: public/images/products/card-<name>.webp, 400 pixels tall, clear around the product.
Sources: assets-in/products/studio/<name>.jpg. Uses the product finder of tools/make_needlefree_hero.py.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I leaves the tools folder off the path
from make_needlefree_hero import OUT, ROOT, SRC, analyse, load, save

NAMES = ["tirzepatide", "semaglutide", "microdosing", "nad", "glutathione", "sermorelin",
         "semaglutide-oral", "nad-nasal", "nad-oral", "microdosing-oral"]


def smooth(v, k=7):
    """Median over k rows, so a stray pixel does not put a notch in the edge."""
    pad = np.pad(v, k // 2, mode="edge")
    return np.median(np.stack([pad[i:i + len(v)] for i in range(k)]), 0)


def silhouette(img, cx, top, base):
    """The outline of the product at full sharpness, row by row. The first cut used the finder's coarse mask and a
    straight trim at the foot, and Dourado did not like the edge it left. Here each row is read on its own: the left
    edge is the first pixel that differs from the plain backdrop. The shadow falls to the right, so in the lower part
    the right edge is the left edge mirrored about the product's centre line; higher up it is read directly."""
    h, w = img.shape[:2]
    a = img.astype(np.float32)
    lbg = np.median(a[:, 40:260], axis=1)[:, None, :]; rbg = np.median(a[:, w - 260:w - 40], axis=1)[:, None, :]
    dl = np.abs(a - lbg).max(2) > 16; dr = np.abs(a - rbg).max(2) > 16
    dl[:, :300] = False; dr[:, w - 300:] = False
    for d in (dl, dr):                                    # ignore specks: a pixel counts only with its neighbours
        d &= np.roll(d, 1, 1) & np.roll(d, -1, 1)
    rows = np.arange(top - 2, base + 3)
    left = np.array([np.argmax(dl[y]) if dl[y].any() else -1 for y in rows], np.float32)
    right = np.array([w - 1 - np.argmax(dr[y, ::-1]) if dr[y].any() else -1 for y in rows], np.float32)
    good = (left >= 0) & (right >= 0)
    upper = good & (rows < base - 260)
    centre = float(np.median((left[upper] + right[upper])[-300:] / 2))      # the body, not the cap
    # A white label on the pale table barely differs from the backdrop, so in those rows the edge is found late or
    # not at all. The body is a cylinder, its sides straight: wherever a row of the body reads narrower than the
    # body's own edge, it is set to that edge. The rounded foot, the last 70 rows, is left as read.
    # the body's own sides, read below the cap and shoulders, which on the jar are wider than the body
    win = good & (rows > top + 0.36 * (base - top)) & (rows < base - 260)
    bl = float(np.percentile(left[win], 8)); br = float(np.percentile(right[win], 92))
    centre = (bl + br) / 2
    # the body starts where the shoulders have reached its full width; on a dropper or spray that is well down
    start = np.where(good & (rows > top + 0.2 * (base - top)) & (left <= bl + 6) & (right >= br - 6))[0]
    if len(start):
        body = (np.arange(len(rows)) >= start[0]) & (rows < base - 70)
        left = np.where(body & ((left < 0) | (left > bl + 1)), bl, left)
        right = np.where(body & ((right < 0) | (right < br - 1)), br, right)
        good = good | body
    lower = rows >= base - 260
    right = np.where(lower & (left >= 0), 2 * centre - left, right)
    # Clear glass against the plain wall is nearly invisible at the shoulders, so there a row can read the edge late,
    # which left small notches. A missed edge is always read too far in, never too far out, so each row takes the
    # outermost reading among itself and the 14 rows above and below it.
    k = 14
    lpad = np.pad(np.where(left < 0, 1e9, left), k, mode="edge"); rpad = np.pad(right, k, mode="edge")
    left = np.min(np.stack([lpad[i:i + len(left)] for i in range(2 * k + 1)]), 0)
    right = np.max(np.stack([rpad[i:i + len(right)] for i in range(2 * k + 1)]), 0)
    good = left < 1e8
    left, right = smooth(left), smooth(right)
    m = np.zeros((h, w), np.float32)
    x = np.arange(w, dtype=np.float32)[None, :]
    band = np.clip(x - left[:, None] + 0.5, 0, 1) * np.clip(right[:, None] - x + 0.5, 0, 1)
    m[rows] = band * good[:, None]
    for _ in range(1):                                    # one pixel in, so no rim of backdrop comes along
        m = np.minimum(m, np.minimum(np.minimum(np.roll(m, 1, 0), np.roll(m, -1, 0)),
                                     np.minimum(np.roll(m, 1, 1), np.roll(m, -1, 1))))
    for axis in (0, 1):
        m = (np.roll(m, 1, axis) + m * 2 + np.roll(m, -1, axis)) / 4
    return m


def main():
    for n in NAMES:
        img = load(SRC / f"{n}.jpg")
        _, _, _, cx, top, base = analyse(img)
        m = silhouette(img, cx, top, base)
        cols = np.where((m > 0.5).any(0))[0]; rws = np.where((m > 0.5).any(1))[0]
        x0, x1, y0, y1 = cols[0] - 6, cols[-1] + 7, rws[0] - 6, rws[-1] + 7
        crop = img[y0:y1, x0:x1].astype(np.uint8); al = (m[y0:y1, x0:x1] * 255).astype(np.uint8)
        width = max(2, int(round(400 * crop.shape[1] / crop.shape[0] / 2)) * 2)
        save(crop, OUT / f"card-{n}.webp", width, alpha=al)
    return 0


if __name__ == "__main__":
    sys.exit(main())
