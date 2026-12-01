"""Makes the small product cut-outs for the four cards under the home page picture.

Run from the repo root:  python -I tools/make_card_cutouts.py
Nov 30 2026, Dourado: the cards showed a square photo with its own pale backdrop, which read as a white box on the
coloured card. Each card now carries the product alone, cut from its studio photo, standing on the card and rising a
little above it. Output: public/images/products/card-<name>.webp, 300 pixels tall, clear around the product.
Sources: assets-in/products/studio/<name>.jpg. Uses the product finder of tools/make_needlefree_hero.py.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I leaves the tools folder off the path
from make_needlefree_hero import OUT, ROOT, SRC, analyse, load, save

NAMES = ["tirzepatide", "sermorelin", "nad", "semaglutide-oral"]


def main():
    for n in NAMES:
        img = load(SRC / f"{n}.jpg")
        _, ratio, mask, cx, top, base = analyse(img)
        m = mask.astype(np.float32)
        # the finder's mask spreads at the foot, where the shadow joins the base: hold the lower part to the width of
        # the body above it, and at the rounded base keep only what clearly differs from the backdrop
        st = m[max(0, base - 400):max(1, base - 200)] > 0.5
        ok = st.any(1)
        lefts = np.argmax(st, 1)[ok]; rights = (st.shape[1] - 1 - np.argmax(st[:, ::-1], 1))[ok]
        lo = int(np.median(lefts)) + 6; hi = int(np.median(rights)) - 6
        m[base - 200:, :lo] = 0; m[base - 200:, hi + 1:] = 0
        dev = np.abs(ratio - 1).max(2)
        m[base - 60:] *= np.clip((dev[base - 60:] - 0.10) / 0.06, 0, 1)
        m[base + 6:] = 0
        for _ in range(2):                                   # two pixels in, so no rim of backdrop comes along
            m = np.minimum(m, np.minimum(np.minimum(np.roll(m, 1, 0), np.roll(m, -1, 0)),
                                         np.minimum(np.roll(m, 1, 1), np.roll(m, -1, 1))))
        for axis in (0, 1):
            m = (np.roll(m, 1, axis) + m * 2 + np.roll(m, -1, axis)) / 4
        cols = np.where((m > 0.5).any(0))[0]
        x0, x1, y0, y1 = cols[0] - 6, cols[-1] + 7, top - 6, base + 8
        crop = img[y0:y1, x0:x1].astype(np.uint8); al = (m[y0:y1, x0:x1] * 255).astype(np.uint8)
        width = max(2, int(round(300 * crop.shape[1] / crop.shape[0] / 2)) * 2)
        save(crop, OUT / f"card-{n}.webp", width, alpha=al)
    return 0


if __name__ == "__main__":
    sys.exit(main())
