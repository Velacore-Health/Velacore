"""Makes the picture at the top of each program page: the product on a wide studio backdrop, in two layers.

Run from the repo root:  python -I tools/make_program_hero.py
Nov 30 2026, Dourado approved the layered style for the program pages: one picture end to end, the program name in
spaced capitals behind the product. Each program gets a wide picture for desktop and a square one for phones, and for
each a -front copy that holds only the product, so the page can set the name between the two.

The studio photo is tall and the stage is wide, so the photo's plain backdrop is carried on to the left and right,
row by row. The product is found with the same code as tools/make_needlefree_hero.py.

Outputs, in public/images/products/:
  phero-<slug>-1600.webp, phero-<slug>-1600-front.webp        1600 by 640
  phero-<slug>-phone-800.webp, phero-<slug>-phone-800-front.webp   800 by 800
Sources: assets-in/products/studio/<slug>.jpg, 1792 by 2400. Uses ffmpeg and numpy.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I leaves the tools folder off the path
from make_needlefree_hero import H, OUT, SRC, W, analyse, load, save

SLUGS = ["tirzepatide", "semaglutide", "microdosing", "nad", "glutathione", "sermorelin"]
# Dec 1 2026, Dourado: the six newer program pages looked different from the first six, so they get the same top.
# Name them on the command line to make only theirs and leave the first six files untouched:
#   python -I tools/make_program_hero.py sexual-health womens-hrt b12 l-carnitine hair-men hair-women
NEW_SLUGS = ["sexual-health", "womens-hrt", "b12", "l-carnitine", "hair-men", "hair-women"]
# The needle-free forms that have a Start page of their own. Their top picture shows the form, under the program's name.
FORM_SLUGS = ["semaglutide-oral", "nad-nasal", "nad-oral"]
# A hair program shows its dropper and its pill jar together: the pair picture from tools/make_draft_images.py.
SOURCE = {"hair-men": "_pair-hair-men.webp", "hair-women": "_pair-hair-women.webp"}
# Dec 1 2026, night: Sexual Health and Women's HRT show their forms together too.
SOURCE.update({"sexual-health": "_pair-sexual-health.webp", "womens-hrt": "_pair-womens-hrt.webp"})
# name: (width over height, share of the height the product takes, where its top sits, output width)
CUTS = {"": (2.5, 0.70, 0.235, 1600), "-phone": (1.0, 0.70, 0.215, 800)}
# Dec 1 2026: four products in a row are wider than the square phone stage, so that row is drawn smaller there.
CUTS_FOR = {"womens-hrt": {"-phone": (1.0, 0.54, 0.27, 800)}}   # the group photo is closer to square than the old row


def smooth_cols(a, k=41):
    """Blur each row sideways a little, so a stretched edge column carries no grain."""
    pad = np.pad(a, ((0, 0), (k // 2, k // 2), (0, 0)), mode="edge")
    c = np.cumsum(np.concatenate([np.zeros((a.shape[0], 1, 3), np.float32), pad], 1), 1)
    return (c[:, k:] - c[:, :-k]) / k


def compose(img, mask, cx, top, base, r, share, top_at):
    """Cut a wide stage out of the tall photo. Where the stage runs past the photo, its plain backdrop is carried on:
    each row continues in the colour it has at the photo's edge, so the table line stays where the camera saw it."""
    ph = base - top
    sh = int(round(ph / share)); sw = int(round(sh * r))
    y0 = int(round(top - top_at * sh)); x0 = cx - sw // 2
    pad = max(0, -x0, -y0, x0 + sw - W, y0 + sh - H)
    soft = img.copy()
    soft[:, :60] = smooth_cols(img)[:, :60]; soft[:, -60:] = smooth_cols(img)[:, -60:]
    for x in range(60):                                   # ease the outer columns into the edge colour of each row
        k = x / 60.0
        soft[:, x] = soft[:, x] * k + np.median(img[:, :40], axis=1) * (1 - k)
        soft[:, W - 1 - x] = soft[:, W - 1 - x] * k + np.median(img[:, W - 40:], axis=1) * (1 - k)
    big = np.pad(soft, ((pad, pad), (pad, pad), (0, 0)), mode="edge")
    # The shadow falls to the right and reaches the photo's edge. Carried on, it would run to the end of the stage,
    # so past the right edge each row eases over 500 pixels into its colour at the left edge, which has no shadow.
    if pad:
        d = np.arange(pad, dtype=np.float32)
        k = np.clip(d / 500, 0, 1); k = (k * k * (3 - 2 * k))[None, :, None]
        left = big[:, pad:pad + 1]
        big[:, pad + W:] = big[:, pad + W:] * (1 - k) + left * k
    bigm = np.pad(mask, ((pad, pad), (pad, pad)), mode="constant")
    sl = (slice(y0 + pad, y0 + pad + sh), slice(x0 + pad, x0 + pad + sw))
    m = bigm[sl]
    for axis in (0, 1):
        m = (np.roll(m, 1, axis) + m * 2 + np.roll(m, -1, axis)) / 4
    return np.clip(big[sl], 0, 255).astype(np.uint8), np.clip(m * 255, 0, 255).astype(np.uint8)


def main():
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    for s in (only or SLUGS):
        assert s in SLUGS + NEW_SLUGS + FORM_SLUGS, s
        src = SRC / SOURCE.get(s, f"{s}.jpg")
        img = load(src if src.exists() else SRC / f"{s}.jpg")
        _, _, mask, cx, top, base = analyse(img)
        # Dec 1 2026, Dourado saw a ragged cap edge on the Women's HRT page where the name passes behind it: the finder's
        # mask is coarse. A single product among the newer six takes the row by row outline the card cut-outs use.
        if s in NEW_SLUGS + FORM_SLUGS and s not in SOURCE:
            from make_card_cutouts import silhouette
            mask = silhouette(img, cx, top, base)
            first = int(np.argmax((mask > 0.5).any(1)))          # the outline starts a hair above the cap: drop that sliver of wall
            mask[:first + 4] = 0
        outline = SRC / f"_pair-{s}-outline.npy"
        if s in SOURCE and outline.exists():              # a pair: the outline made with it by tools/make_draft_images.py
            mask = np.load(outline)
            rows = np.where((mask > 0.5).any(1))[0]; cols = np.where((mask > 0.5).any(0))[0]
            top, base, cx = int(rows[0]), int(rows[-1]), int((cols[0] + cols[-1]) // 2)
        for suffix, (r, share, top_at, wd) in {**CUTS, **CUTS_FOR.get(s, {})}.items():
            pic, m = compose(img, mask.astype(np.float32), cx, top, base, r, share, top_at)
            save(pic, OUT / f"phero-{s}{suffix}-{wd}.webp", wd)
            save(pic, OUT / f"phero-{s}{suffix}-{wd}-front.webp", wd, alpha=m)
    return 0


if __name__ == "__main__":
    sys.exit(main())
