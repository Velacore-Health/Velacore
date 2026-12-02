"""Makes the pictures for the home page needle-free section: the four forms in one picture, in front of the headline.

Run from the repo root:  python -I tools/make_needlefree_hero.py
Nov 30 2026, Dourado asked for this section to be reimagined like the weight band: one picture end to end, the
products the hero, the headline behind them. The four needle-free forms were photographed one by one, each on the same
kind of studio backdrop but with the table edge at a different height, so they cannot simply be set side by side.

How it works: on a plain backdrop, every pixel is the backdrop colour of its row times a factor, 1 on empty
backdrop, less in a shadow, anything at all on the product. Each photo is turned into that factor, the factors are laid
out on one wide canvas with the products standing on the same line, and the canvas is filled with one shared backdrop.
Empty backdrop meets empty backdrop, so there are no seams, and every product keeps its own shadow.

Outputs, in public/images/products/:
  nfree-<w>.webp, nfree-<w>-front.webp              all four, wide screens
  nfree-a-<w>.webp, nfree-a-<w>-front.webp          the first two, phones, top row
  nfree-b-<w>.webp                                  the last two, phones, second row
The -front pictures hold only the products, so the page can slide the headline between the two.
Sources: assets-in/products/studio/<name>.jpg, 1792 by 2400. Uses ffmpeg and numpy.
"""
import subprocess
import sys
from collections import deque
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets-in" / "products" / "studio"
OUT = ROOT / "public" / "images" / "products"
NAMES = ["semaglutide-oral", "nad-nasal", "nad-oral", "microdosing-oral"]   # the order of the tiles on the page
W, H = 1792, 2400
PITCH = 690          # distance between product centres on the canvas, in source pixels
MARGIN = 140         # empty backdrop left and right of the row


def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(np.float32)


def smooth_rows(v, k=31):
    pad = np.pad(v, ((k // 2, k // 2), (0, 0)), mode="edge")
    c = np.cumsum(np.vstack([np.zeros((1, v.shape[1]), np.float32), pad]), 0)
    return (c[k:] - c[:-k]) / k


def analyse(img):
    """Backdrop colour per row, the factor picture, the product mask, and where the product stands."""
    side = np.concatenate([img[:, :300], img[:, 1500:]], axis=1)
    bg = smooth_rows(np.median(side, axis=1))
    ratio = img / np.maximum(bg[:, None, :], 1)
    # The studio light is not perfectly even, so the factor drifts a little from 1 toward the edges of each photo.
    # Ease it back to exactly 1 at the left, right and top edges, so one photo's backdrop melts into the next.
    def ramp(n, width):
        r = np.clip(np.arange(n, dtype=np.float32) / width, 0, 1)
        return r * r * (3 - 2 * r)
    wx = np.minimum(ramp(W, 300), ramp(W, 300)[::-1])[None, :, None]
    wy = ramp(H, 170)[:, None, None]
    ratio = 1 + (ratio - 1) * wx * wy
    # For the mask, allow for the light falling off from left to right: the backdrop of a row runs evenly from the
    # colour at its left edge to the colour at its right edge.
    left = smooth_rows(np.median(img[:, :300], axis=1)); right = smooth_rows(np.median(img[:, 1500:], axis=1))
    t = np.clip((np.arange(W, dtype=np.float32) - 150) / (1646 - 150), 0, 1)[None, :, None]
    bg2 = left[:, None, :] * (1 - t) + right[:, None, :] * t
    diff = np.abs(img - bg2).max(2)
    strong = diff > 30
    strong[:, :360] = False; strong[:, 1440:] = False
    rows = np.where(strong.sum(1) > 6)[0]
    top = int(rows.min())
    cols = np.where(strong[top:top + 500].sum(0) > 4)[0]
    cx = int((cols.min() + cols.max()) / 2)
    base = int(np.where(strong[:, cx - 40:cx + 40].sum(1) > 10)[0].max())
    raw = diff > 9
    raw[:, :360] = False; raw[:, 1440:] = False
    raw[base + 12:] = False                      # nothing below the base is product; that is shadow
    q = raw[::4, ::4]; hq, wq = q.shape
    # the inside of the product: whatever the backdrop cannot reach when flooded in from the edges
    outside = np.zeros_like(q); dq = deque()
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
    solid = ~outside
    # keep only the piece that holds the product itself, so stray specks on the wall never cover the headline
    keep = np.zeros_like(q); dq = deque([((top + base) // 8, cx // 4)])
    while dq:
        y, x = dq.popleft()
        if y < 0 or x < 0 or y >= hq or x >= wq or keep[y, x] or not solid[y, x]:
            continue
        keep[y, x] = True
        dq.extend(((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)))
    mask = np.repeat(np.repeat(keep, 4, 0), 4, 1)[:H, :W]
    return bg, ratio, mask, cx, top, base


def backdrop(height, horizon, wall, table, soft=70):
    """One shared backdrop: wall colour above the table edge, table colour below, a soft edge between."""
    y = np.arange(height, dtype=np.float32)
    t = np.clip((y - horizon) / soft + 0.5, 0, 1)[:, None]
    grad = np.clip(y / max(1, horizon), 0, 1)[:, None]
    wall_col = wall * (1 - 0.035 * (1 - grad))      # the wall is a touch deeper toward the top
    return wall_col * (1 - t) + table * t


def compose(items, height, base_y, horizon, wall, table, margin=None, pitch=None, centres=None, width=None):
    margin = MARGIN if margin is None else margin
    pitch = PITCH if pitch is None else pitch
    """items: list of (ratio, mask, cx, base, photo). Returns the picture and the product mask on one canvas.
    The factor carries the shadows and the backdrop. The products themselves are put back from their own photos,
    pixel for pixel: run through the factor, a white label picked up a magenta cast wherever its old backdrop row and
    its new one differed, which Dourado spotted on Nov 30 2026."""
    # Dec 1 2026: products of very different widths can be given their own centres and a canvas width.
    width = width or margin * 2 + pitch * len(items)
    fac = np.ones((height, width, 3), np.float32)
    msk = np.zeros((height, width), np.float32)
    orig = np.zeros((height, width, 3), np.float32)
    wt = np.zeros((height, width), np.float32)
    dist = np.full((height, width), 1e9, np.float32)
    for i, (ratio, mask, cx, base, photo) in enumerate(items):
        ccx = centres[i] if centres else margin + pitch // 2 + i * pitch
        dx, dy = ccx - cx, base_y - base
        x0s, x1s = max(0, -dx), min(W, width - dx)
        y0s, y1s = max(0, -dy), min(H, height - dy)
        ys, xs = slice(y0s + dy, y1s + dy), slice(x0s + dx, x1s + dx)
        fac[ys, xs] *= ratio[y0s:y1s, x0s:x1s]
        sub = mask[y0s:y1s, x0s:x1s]
        prev = msk[ys, xs].copy()
        msk[ys, xs] = np.maximum(msk[ys, xs], sub)
        # true colours go back only where the photo is really product: the mask also takes in a little bare table
        # beside each base, and putting that back would wipe out the neighbour's shadow lying across it
        # Which pixels are product and which are shadow or bare table caught in the mask. The mask is true higher
        # up; only near the foot does it spread, where the shadow joins the base. Every product here has upright
        # sides, so the foot can be no wider than the body just above it: the body's left and right edges are read
        # from the mask in the rows between 400 and 200 above the base, and the part below is held to them.
        st = mask[max(0, base - 400):max(1, base - 200)] > 0.5
        ok = st.any(1)
        lefts = np.argmax(st, 1)[ok]; rights = (st.shape[1] - 1 - np.argmax(st[:, ::-1], 1))[ok]
        sil = np.ones(mask.shape, np.float32)
        if len(lefts):
            # the mask runs a few pixels wide of the glass; held 8 pixels inside it, no sliver of bare table comes
            # back beside the base, which Dourado marked on three bottles on Nov 30 2026
            lo = int(np.median(lefts)) + 8; hi = int(np.median(rights)) - 8
            sil[max(0, base - 200):, :max(0, lo)] = 0; sil[max(0, base - 200):, hi + 1:] = 0
        w = sub * sil[y0s:y1s, x0s:x1s]
        # the base is rounded: in its last 60 rows the corners inside the body's width are bare table, so there only
        # pixels that clearly differ from the backdrop count as product
        dev = np.abs(ratio[y0s:y1s, x0s:x1s] - 1).max(2)
        foot = (np.arange(y0s, y1s) > base - 60)[:, None]
        w = np.where(foot, w * np.clip((dev - 0.10) / 0.06, 0, 1), w)
        # where two products' masks overlap, the pixel belongs to the one whose centre line is nearer
        d = np.abs(np.arange(x0s, x1s, dtype=np.float32) - cx)[None, :] + np.zeros((y1s - y0s, 1), np.float32)
        mine = (w > 0) & (d < dist[ys, xs])
        orig[ys, xs] = np.where(mine[:, :, None], photo[y0s:y1s, x0s:x1s], orig[ys, xs])
        wt[ys, xs] = np.where(mine, w, wt[ys, xs])
        dist[ys, xs] = np.where(mine, d, dist[ys, xs])
    bg = backdrop(height, horizon, wall, table)
    pic = np.clip(bg[:, None, :] * fac, 0, 255)
    inner = wt
    for axis in (0, 1):                 # put the true colours back a pixel inside the edge, so no rim shows
        inner = np.minimum(inner, np.minimum(np.roll(inner, 1, axis), np.roll(inner, -1, axis)))
    for axis in (0, 1):
        inner = (np.roll(inner, 1, axis) + inner * 2 + np.roll(inner, -1, axis)) / 4
    pic = (pic * (1 - inner[:, :, None]) + orig * inner[:, :, None]).astype(np.uint8)
    for axis in (0, 1):
        msk = (np.roll(msk, 1, axis) + msk * 2 + np.roll(msk, -1, axis)) / 4
    return pic, np.clip(msk * 255, 0, 255).astype(np.uint8)


def save(arr, path, width, alpha=None):
    h, w = arr.shape[:2]
    oh = int(round(width * h / w / 2)) * 2
    fmt, data = ("rgb24", arr) if alpha is None else ("rgba", np.dstack([arr, alpha]))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", fmt, "-s", f"{w}x{h}", "-i", "-",
                    "-vf", f"scale={width}:{oh}:flags=lanczos", "-c:v", "libwebp", "-quality", "86", str(path)],
                   input=np.ascontiguousarray(data).tobytes(), check=True)
    print("wrote", path.relative_to(ROOT).as_posix(), f"{width} by {oh}")


# The forms of one program, side by side, for the Forms section of its program page. Added late Nov 30 2026 when
# Dourado asked for that section in the same style: forms-<slug>-1600 wide for desktop, forms-<slug>-phone-800.
FORM_SETS = {"semaglutide": ["semaglutide", "semaglutide-oral"], "nad": ["nad", "nad-nasal", "nad-oral"]}


def build_forms(parts_by_name, wall, table):
    for slug, names in FORM_SETS.items():
        sel = [parts_by_name[n] for n in names]
        tallest = max(p[6] - p[5] for p in sel)
        # desktop: a wide stage, the forms set well apart so a line of text fits under each; phones: shoulder to shoulder
        for suffix, ratio, pitch, top_share, tall_share, tail, wd in (("", 2.3, 1150, 0.27, 0.64, 0.09, 1600), ("-phone", None, PITCH, 0.30, 0.62, 0.08, 800)):
            height = int(round(tallest / tall_share))
            base_y = int(round(top_share * height + tallest))
            height = base_y + int(round(tail * height))
            margin = MARGIN // 2 if ratio is None else max(MARGIN, int((height * ratio - pitch * len(sel)) / 2))
            pic, m = compose([(p[2], p[3], p[4], p[6], p[7]) for p in sel], height, base_y, base_y - int(tallest * 0.56), wall, table, margin, pitch)
            save(pic, OUT / f"forms-{slug}{suffix}-{wd}.webp", wd)
            save(pic, OUT / f"forms-{slug}{suffix}-{wd}-front.webp", wd, alpha=m)
            print(f"  {slug}{suffix}: products span {100 * margin / pic.shape[1]:.2f}% to {100 * (margin + pitch * len(sel)) / pic.shape[1]:.2f}% of the width")


def main():
    parts = []
    extra = [n for names in FORM_SETS.values() for n in names if n not in NAMES]
    for n in NAMES + extra:
        photo = load(SRC / f"{n}.jpg")
        bg, ratio, mask, cx, top, base = analyse(photo)
        parts.append((n, bg, ratio, mask.astype(np.float32), cx, top, base, photo))
        print(n, "centre", cx, "top", top, "base", base, "height", base - top)
    every = {p[0]: p for p in parts}
    parts = parts[:len(NAMES)]
    wall = np.median(np.stack([p[1][120] for p in parts]), 0)
    table = np.median(np.stack([p[1][2300] for p in parts]), 0)
    print("panel colour under the picture:", "#%02X%02X%02X" % tuple(int(round(v)) for v in table))
    build_forms(every, wall, table)
    tallest = max(p[6] - p[5] for p in parts)

    def build(sel, top_share, tall_share, tail):
        # tall_share: the share of the picture height the tallest product takes; tail: backdrop below the bases
        height = int(round(tallest / tall_share))
        base_y = int(round(top_share * height + tallest))
        height = base_y + int(round(tail * height))
        horizon = base_y - int(tallest * 0.56)
        items = [(p[2], p[3], p[4], p[6], p[7]) for p in sel]
        return compose(items, height, base_y, horizon, wall, table)

    # Late Nov 30 2026, Dourado: this section must run edge to edge like the others. So the desktop picture is wide
    # now, the four set further apart, and the page reads where the row starts and ends from the line printed here.
    wide_pitch, wide_ratio = 960, 2.15
    height = int(round(tallest / 0.66)); base_y = int(round(0.25 * height + tallest)); height = base_y + int(round(0.08 * height))
    margin = max(MARGIN, int((height * wide_ratio - wide_pitch * len(parts)) / 2))
    pic, m = compose([(p[2], p[3], p[4], p[6], p[7]) for p in parts], height, base_y, base_y - int(tallest * 0.56), wall, table, margin, wide_pitch)
    print(f"  home wide: {pic.shape[1]} by {pic.shape[0]}, products span {100 * margin / pic.shape[1]:.2f}% to {100 * (margin + wide_pitch * len(parts)) / pic.shape[1]:.2f}%")
    for wd in (1280, 2000):
        save(pic, OUT / f"nfree-{wd}.webp", wd)
        save(pic, OUT / f"nfree-{wd}-front.webp", wd, alpha=m)
    pa, ma = build(parts[:2], 0.24, 0.68, 0.06)
    save(pa, OUT / "nfree-a-800.webp", 800)
    save(pa, OUT / "nfree-a-800-front.webp", 800, alpha=ma)
    pb, _ = build(parts[2:], 0.07, 0.86, 0.06)
    save(pb, OUT / "nfree-b-800.webp", 800)
    return 0


if __name__ == "__main__":
    sys.exit(main())
