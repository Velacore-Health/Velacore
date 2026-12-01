"""Makes the pictures for the home page weight band, where the vials stand in front of the headline.

Run from the repo root:  python -I tools/make_weight_hero.py
Nov 30 2026, Dourado: the band must be one picture end to end, the vials much bigger and the hero, overlapping the
words the way Hims layers its product over type. So the band is built from two pictures that line up exactly:
  wband-<size>.webp        the whole studio photo, cut wide, its plain backdrop stretched out to the edges
  wband-<size>-front.webp  the same cut with everything but the vials made clear
The page puts the headline between the two, so the vials pass in front of the letters. Because both come from the same
photo, the front picture is invisible except where it covers the words.
Source: assets-in/lifestyle/goal-weight.jpg, 2400 by 1792. Output: public/images/products/. Uses ffmpeg and numpy.

The same evening Dourado asked for the style across the site, so the tool also makes the top of the home page from
the six-vial photo, assets-in/lifestyle/hero-group.jpg: hub-<size>.webp and hub-phone-800.webp with their fronts.
On phones six vials would be too small, so only the four middle ones are placed. Since late Nov 30 the vials of
the hub are saved one by one, hub-<name>.webp and hub-phone-<name>.webp, and the hub picture itself is empty backdrop.
"""
import subprocess
import sys
from collections import deque
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "public" / "images" / "products"
W, H = 2400, 1792
OVERLAP = 4        # source pixels a hub cut-out reaches into its neighbour, see split_pieces
# Each job: the photo, the box around the products (left, right, top of the caps, bottom of the bases, measured
# Nov 30 2026), how many columns at each side are plain backdrop, and the cuts.
# A cut is name: (stage width over height, share of the stage height the products take, where their top sits,
# output widths, and optionally the left and right limits to keep, everything outside painted out).
# The three goal tiles in the chooser: a tall card, the goal's name behind the caps.
TILE = (0.74, 0.5, 0.125, (720,), None)
JOBS = [
    {"src": "goal-weight.jpg", "box": (754, 1645, 525, 1277), "side": 520, "cuts": {
        "wband": (1.6, 0.64, 0.315, (1280, 2000), None),          # desktop and tablet
        "wband-phone": (0.75, 0.56, 0.335, (800,), None),         # phones, a tall stage
        "gtile-weight": TILE,
    }},
    {"src": "goal-vitality.jpg", "box": (705, 1694, 322, 1436), "side": 400, "cuts": {"gtile-vitality": TILE}},
    {"src": "goal-hormone.jpg", "box": (974, 1433, 271, 1437), "side": 400, "cuts": {"gtile-hormone": TILE}},
    {"src": "hero-group.jpg", "box": (284, 2133, 527, 1297), "side": 200,
     "pieces": ["microdosing", "semaglutide", "tirzepatide", "nad", "glutathione", "sermorelin"], "cuts": {
        "hub": (1.9, 0.55, 0.325, (1280, 2000), None),
        "hub-phone": (0.95, 0.5, 0.40, (800,), (588, 1836)),      # the four middle vials
    }},
]


def load(src):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W, 3)


def row_backdrop(img, side):
    """The backdrop colour of every row, running evenly from the colour at the left edge to the one at the right."""
    a = img.astype(np.float32)
    left = np.median(a[:, :side], axis=1); right = np.median(a[:, W - side:], axis=1)
    t = np.clip((np.arange(W, dtype=np.float32) - side / 2) / (W - side), 0, 1)[None, :, None]
    return left[:, None, :] * (1 - t) + right[:, None, :] * t


def vial_mask(img, box, side):
    """1 where a vial is. The backdrop is plain along each row, so a pixel that differs from the row's backdrop colour
    is vial. Holes inside the glass are filled by flooding the backdrop in from the edges at quarter size."""
    VX0, VX1, VY0, VY1 = box
    a = img.astype(np.int16)
    sides = np.concatenate([a[:, :side], a[:, W - side:]], axis=1)
    bg = np.median(sides, axis=1)[:, None, :]
    diff = np.abs(a - bg).max(2)
    raw = diff > 12
    area = np.zeros_like(raw)
    area[VY0 - 30:VY1 + 20, VX0 - 40:VX1 + 40] = True
    raw &= area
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
    m = (raw | (filled & area)).astype(np.float32)
    # feather the edge by two pixels so the vials sit softly on the letters
    for axis in (0, 1):
        m = (np.roll(m, 1, axis) + m * 2 + np.roll(m, -1, axis)) / 4
    return np.clip(m * 255, 0, 255).astype(np.uint8)


def paint_out(img, mask, bgrow, keep):
    """Replace everything left and right of the kept span with plain backdrop, over a short soft edge."""
    x = np.arange(W, dtype=np.float32)
    k = np.clip((x - keep[0]) / 14 + .5, 0, 1) * np.clip((keep[1] - x) / 14 + .5, 0, 1)
    out = img.astype(np.float32) * k[None, :, None] + bgrow * (1 - k[None, :, None])
    return np.clip(out, 0, 255).astype(np.uint8), (mask * k[None, :]).astype(np.uint8)


def cut(img, mask, box, ratio, share, top):
    VX0, VX1, VY0, VY1 = box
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


def split_pieces(img, mask, bgrow, names):
    """Nov 30 2026, Dourado: each vial at the top of the home page is its own link and comes forward when pointed
    at. So each vial is saved as its own cut-out and the page lays the six over the picture, exactly where they
    stand in it. At rest nothing changes; pointed at, one cut-out grows a little from its base and covers its own
    copy in the picture. Emptying the picture instead was tried and left ghosts, the wall is not even enough.
    Later the same night the copy showed beside the grown neck, so the picture is emptied after all, see empty_backdrop.
    Returns a list of (name, left, right, top, bottom, fade left, fade right) in source pixels."""
    solid = mask > 128
    prof = solid.sum(0).astype(np.float32)
    cols = np.where(prof > 3)[0]
    x0, x1 = int(cols[0]), int(cols[-1]) + 1
    n = len(names); step = (x1 - x0) / n
    # the vials stand shoulder to shoulder, so each border is the thinnest column near where an even split would fall
    cuts = [x0]
    for i in range(1, n):
        c = int(x0 + i * step); w = int(step * 0.3)
        cuts.append(c - w + int(np.argmin(prof[c - w:c + w])))
        print("  border", i, "at", cuts[-1], "mask height there", int(prof[cuts[-1]]))
    cuts.append(x1)
    runs = [np.arange(cuts[i], cuts[i + 1]) for i in range(n)]
    boxes = []
    # Neighbours touch, and the picture under them is now empty, so each cut-out reaches OVERLAP pixels past its
    # border into the neighbour and fades out over that reach. Under every fade the neighbour is solid, so no wall
    # shows through the join. The outer sides of the first and last vial have no neighbour and are not faded.
    for i, (name, r) in enumerate(zip(names, runs)):
        l = int(r[0]) - (OVERLAP if i else 0); rr = int(r[-1]) + 1 + (OVERLAP if i < n - 1 else 0)
        rows = np.where(solid[:, l:rr].sum(1) > 0)[0]
        boxes.append((name, l, rr, int(rows[0]) - 4, int(rows[-1]) + 5, bool(i), i < n - 1))
    return boxes


def empty_backdrop(img, mask):
    """Nov 30 2026, Dourado: when a vial comes forward, its old copy showed at the neck, beside the grown cut-out.
    So the picture under the cut-outs is now empty. The first try at emptying it filled the gap with one modelled
    wall colour and left ghosts. This one fills each row of the gap by running evenly from the real wall just left
    of the vials to the real wall just right of them, then softens the fill up and down, so it meets the photo
    with no step. Outside the gap the photo is untouched."""
    hole = mask > 8
    # widen the gap by a few pixels all round, and close the slivers between neighbouring vials
    for axis, reach in ((1, 26), (0, 8)):
        grown = hole.copy()
        for s in range(1, reach + 1):
            grown |= np.roll(hole, s, axis) | np.roll(hole, -s, axis)
        hole = grown
    a = img.astype(np.float32)
    out = a.copy()
    xs = np.arange(W, dtype=np.float32)
    for y in np.where(hole.any(1))[0]:
        cols = np.where(hole[y])[0]
        l, r = int(cols[0]), int(cols[-1]) + 1
        lv = a[y, max(0, l - 16):l].mean(0); rv = a[y, r:min(W, r + 16)].mean(0)
        k = ((xs[l:r] - l) / max(1, r - l))[:, None]
        out[y, l:r] = lv * (1 - k) + rv * k
        hole[y, l:r] = True
    # soften the fill up and down so no row stands out, without touching the photo around it
    soft = out.copy()
    pad = np.pad(out, ((12, 12), (0, 0), (0, 0)), mode="edge")
    acc = np.zeros_like(out)
    for s in range(25):
        acc += pad[s:s + H]
    soft = acc / 25
    out = np.where(hole[:, :, None], soft, out)
    return np.clip(out, 0, 255).astype(np.uint8)


def stage_origin(box, ratio, share, top):
    VX0, VX1, VY0, VY1 = box
    sh = int(round((VY1 - VY0) / share)); sw = int(round(sh * ratio))
    return int(round((VX0 + VX1) / 2 - sw / 2)), int(round(VY0 - top * sh)), sw, sh


def main():
    for job in JOBS:
        img = load(ROOT / "assets-in" / "lifestyle" / job["src"])
        mask = vial_mask(img, job["box"], job["side"])
        pieces = job.get("pieces")
        if pieces:
            bgrow = row_backdrop(img, job["side"])
            boxes = split_pieces(img, mask, bgrow, pieces)
        for name, (ratio, share, top, widths, keep) in job["cuts"].items():
            if pieces:
                empty = empty_backdrop(img, mask)
                pic, _ = (empty, mask) if keep is None else paint_out(empty, mask, bgrow, keep)
                rgb, _ = cut(pic, mask, job["box"], ratio, share, top)
                for wd in widths:
                    save(rgb, OUT / f"{name}-{wd}.webp", wd)
                x0, y0, sw, sh = stage_origin(job["box"], ratio, share, top)
                wd = max(widths)
                for pname, l, r, t, b, fade_l, fade_r in boxes:
                    if keep and not (keep[0] < (l + r) / 2 < keep[1]):
                        continue
                    al = mask[t:b, l:r].astype(np.float32)
                    xs = np.arange(r - l, dtype=np.float32)
                    edge = np.ones(r - l, np.float32)
                    if fade_l:
                        edge *= np.clip(xs / OVERLAP, 0, 1)
                    if fade_r:
                        edge *= np.clip(xs[::-1] / OVERLAP, 0, 1)
                    al = (al * edge[None, :]).astype(np.uint8)      # soft sides, where a vial meets its neighbour
                    out = max(2, int(round(wd * (r - l) / sw / 2)) * 2)
                    save(img[t:b, l:r], OUT / f"{name}-{pname}.webp", out, alpha=al)
                    print(f"  {name} {pname}: left {100 * (l - x0) / sw:.2f}% top {100 * (t - y0) / sh:.2f}% width {100 * (r - l) / sw:.2f}%")
                continue
            pic, m = (img, mask) if keep is None else paint_out(img, mask, row_backdrop(img, job["side"]), keep)
            rgb, mm = cut(pic, m, job["box"], ratio, share, top)
            for wd in widths:
                save(rgb, OUT / f"{name}-{wd}.webp", wd)
                save(rgb, OUT / f"{name}-{wd}-front.webp", wd, alpha=mm)
    return 0


if __name__ == "__main__":
    sys.exit(main())
