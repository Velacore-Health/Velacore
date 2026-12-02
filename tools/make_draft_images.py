"""Makes every site picture for the programs that started as hidden drafts, from their studio shots.

Run from the repo root:  python -I tools/make_draft_images.py            all six
                         python -I tools/make_draft_images.py b12 hair-men   only the ones named

Dec 1 2026, Dourado: the six programs get their pictures so they can be seen on the site. The older tools remake the six
first programs and their forms; running them again can change files that are live, so the new programs have this tool
of their own and nothing it writes belongs to another program. Source: assets-in/products/studio/<name>.jpg, 1792 by 2400.
It writes, under public/images/products:
  <name>.webp and <name>-800.webp   the program page photo, same recipe as tools/prepare_images.py
  sq/<name>-800 and -1200.webp      the square home card photo, same recipe as prepare_images.py --home
  thumbs/<name>.webp                the label cut for menus, box measured on each shot: left, top, side
  thumbs/<name>-full.webp           the whole product for the price box on phones, same recipe as tools/make_thumbs.py
  card-<name>.webp                  the cut-out for the goal cards and menus, from tools/make_card_cutouts.py
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))   # python -I leaves the tools folder off the path
from make_card_cutouts import silhouette
from make_needlefree_hero import OUT, ROOT, SRC, analyse, compose, load, save
from make_thumbs import SIZE, STUDIO_CROP

# The label cut for each shot: from the logo band down to the short line under the name, above the fine print.
BOXES = {
    "sexual-health": (585, 920, 640),   # the pouch, Dec 1 2026
    "womens-hrt": (576, 895, 660),
    "b12": (576, 890, 650),
    "l-carnitine": (590, 920, 680),
    "hair-men": (600, 1080, 580),
    "hair-women": (615, 1080, 550),
}


# Dec 1 2026, Dourado asked whether hair is only a dropper. It is not: both hair programs have topical options and
# options taken by mouth. So the program photo and the home card for each show its dropper bottle and its pill jar side
# by side, set on one shared backdrop by the same method as the needle-free picture. The small label cut and the
# cut-out stay the dropper alone, since two products do not fit a 56 pixel square.
PAIRS = {"hair-men": ["hair-men", "hair-men-foam", "hair-men-oral"], "hair-women": ["hair-women", "hair-women-foam", "hair-women-oral"]}
# Dec 1 2026, night: Sexual Health shows its tablet pouch and its daily jar, never the injection style vial, whose source
# is kept only as _old-vial-sexual-health.jpg; sexual-health.jpg is now the pouch. Women's HRT shows its four forms.
PAIRS.update({"sexual-health": ["sexual-health", "sexual-health-daily"],
              "womens-hrt": ["womens-hrt", "womens-hrt-patch", "womens-hrt-gel", "womens-hrt-cream"]})
# Later the same day he asked for the foam spray too, so each hair program shows three forms: dropper, foam, pill jar.
FITTED = {"sexual-health", "womens-hrt"}   # set by each product's own width, see pair_photo
FIT_GAP, FIT_MARGIN = 70, 110
GROUP_SIDE = 70                   # backdrop added at each side of a group photo for the square home card cut
GROUP_FILL = 0.92                 # how much of the picture's width a group photo's products take, see group_photo
PITCH, MARGIN = 640, 100          # distance between product centres and the empty backdrop at each side, in source pixels


def pair_photo(name):
    """The forms of one program on one canvas, saved beside the studio shots as _pair-<name>.webp at 1792 by 2400. The
    canvas is as wide as the row needs and keeps the 3 by 4 shape, so three products are drawn a little smaller than two."""
    parts = []
    for n in PAIRS[name]:
        photo = load(SRC / f"{n}.jpg")
        bg, ratio, mask, cx, top, base = analyse(photo)
        # A white bottle on the pale table barely differs from its backdrop, so the finder's mask can miss part of its
        # body and compose() then trims the foot to the wrong width. The row by row outline fills the body in.
        mask = np.maximum(mask.astype(np.float32), (silhouette(photo, cx, top, base) > 0.5).astype(np.float32))
        parts.append((bg, ratio, mask, cx, top, base, photo))
    wall = np.median(np.stack([p[0][120] for p in parts]), 0)
    table = np.median(np.stack([p[0][2300] for p in parts]), 0)
    tallest = max(p[5] - p[4] for p in parts)
    centres = [MARGIN + PITCH // 2 + i * PITCH for i in range(len(parts))]
    cw = MARGIN * 2 + PITCH * len(parts)
    if name in FITTED:
        # Products of very different widths, a carton beside a slim pump bottle: each stands a fixed gap from its
        # neighbour, measured from its own outline, so no room is wasted and none is cut by the edge.
        sils = [silhouette(p[6], p[3], p[4], p[5]) > 0.5 for p in parts]
        ext = [(p[3] - int(np.where(s.any(0))[0][0]), int(np.where(s.any(0))[0][-1]) - p[3]) for p, s in zip(parts, sils)]
        x = FIT_MARGIN; centres = []
        for l, r in ext:
            centres.append(x + l); x += l + r + FIT_GAP
        cw = (x - FIT_GAP + FIT_MARGIN) // 2 * 2
        print(name, "widths", [l + r for l, r in ext], "canvas", cw)
    ch = int(round(cw * 2400 / 1792 / 2)) * 2
    base_y = (ch + tallest) // 2 - 40     # high enough that the square home cut keeps every base
    pic, _ = compose([(p[1], p[2], p[3], p[5], p[6]) for p in parts], ch, base_y, base_y - int(tallest * 0.56), wall, table, MARGIN, PITCH, centres, cw)
    dst = SRC / f"_pair-{name}.webp"
    # The exact outline of the products on this canvas, for the page top, where the program name passes behind them:
    # each product's row by row outline, moved to where compose() stood it, then brought to the saved picture's size.
    outline = np.zeros((ch, cw), np.float32)
    for i, p in enumerate(parts):
        m = silhouette(p[6], p[3], p[4], p[5])
        first = int(np.argmax((m > 0.5).any(1))); m[:first + 4] = 0
        if PAIRS[name][i].endswith(("-foam", "-gel")):
            # The white bottle's foot is read late against the pale table, which left a step. Its body is a straight
            # cylinder with a rounded foot, so the last 70 rows are drawn: the body's width, eased in by a 34 pixel corner.
            body = m[p[5] - 400:p[5] - 200] > 0.5
            bl = int(np.median(np.argmax(body, 1))); br = int(np.median(body.shape[1] - 1 - np.argmax(body[:, ::-1], 1)))
            for y in range(p[5] - 70, p[5] + 1):
                t = max(0, y - (p[5] - 34)) / 34.0
                c = int(round(34 * (1 - (1 - min(1, t) ** 2) ** 0.5)))
                m[y] = 0; m[y, bl + c:br - c + 1] = 1
        dx, dy = centres[i] - p[3], base_y - p[5]
        ys = slice(max(0, dy), min(ch, 2400 + dy)); xs = slice(max(0, dx), min(cw, 1792 + dx))
        outline[ys, xs] = np.maximum(outline[ys, xs], m[ys.start - dy:ys.stop - dy, xs.start - dx:xs.stop - dx])
        # compose() rebuilds a product's edge from how it differs from its backdrop, which leaves a step at the foot of a
        # white bottle. Inside the exact outline the product's own pixels go back as photographed.
        a = m[ys.start - dy:ys.stop - dy, xs.start - dx:xs.stop - dx][:, :, None]
        pic[ys, xs] = (pic[ys, xs] * (1 - a) + p[6][ys.start - dy:ys.stop - dy, xs.start - dx:xs.stop - dx] * a).astype(np.uint8)
    save(pic, dst, 1792)
    yi = np.minimum((np.arange(2400) * ch / 2400).astype(int), ch - 1); xi = np.minimum((np.arange(1792) * cw / 1792).astype(int), cw - 1)
    np.save(SRC / f"_pair-{name}-outline.npy", outline[yi][:, xi])
    return dst


def group_photo(name):
    """Dec 1 2026, Dourado: the row stitched from separate photos had shadows that did not agree and soft cut edges, so
    Gemini photographed the forms together in one shot, _group-<name>.jpg, 2400 by 1792. This sets that photo on the
    tall 1792 by 2400 canvas the other tools expect: the photo across the full width, its top row carried up as wall
    and its bottom row carried down as table. It also saves the outline of the group for the page top, where the name
    passes behind the products: a pixel belongs to the group when anything above it in its column differs from the
    backdrop, which is exact along the tops, the only place the name reaches."""
    import subprocess as sp
    src = SRC / f"_group-{name}.jpg"
    w, h = [int(v) for v in sp.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(src)],
                                    capture_output=True, text=True).stdout.strip().split(",")]
    def read(cx0, cy0, cw_, ch_):
        """One part of the photo, brought to 1792 wide, with the mask of what stands in front of the backdrop."""
        gh = int(round(1792 * ch_ / cw_ / 2)) * 2
        raw = sp.run(["ffmpeg", "-v", "error", "-i", str(src), "-vf", f"crop={cw_}:{ch_}:{cx0}:{cy0},scale=1792:{gh}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                     capture_output=True, check=True).stdout
        g = np.frombuffer(raw, np.uint8).reshape(gh, 1792, 3).astype(np.float32)
        # the backdrop of each row, read at the two empty sides and run straight across between them
        left = np.median(g[:, 8:48], axis=1); right = np.median(g[:, -48:-8], axis=1)
        t = np.linspace(0, 1, 1792, dtype=np.float32)[None, :, None]
        bg = left[:, None, :] * (1 - t) + right[:, None, :] * t
        dev = np.abs(g / np.maximum(bg, 1) - 1).max(2)
        hit = dev > 0.05
        run = hit.copy()
        for k in range(1, 6):                      # six rows in a line, so grain is not taken for a product
            run[:-k] &= hit[k:]
        run[:int(gh * 0.12)] = False               # nothing stands in the top of the wall
        return gh, g, run

    # Dec 1 2026, Dourado: the group looked small on its card beside the other programs, zoom in and make it a hero.
    # The whole photo is read once to find the group, then the photo is cut so the group takes GROUP_FILL of the width,
    # with the cut centred on the group and kept inside the photo.
    gh, g, run = read(0, 0, w, h)
    k = w / 1792.0
    cols = np.where(run.sum(0) > 12)[0]; rws = np.where(run.sum(1) > 12)[0]
    gx0, gx1, gy0, gy1 = cols[0] * k, cols[-1] * k, rws[0] * k, rws[-1] * k
    cw_ = int(min(w, (gx1 - gx0) / GROUP_FILL) // 2 * 2)
    ch_ = int(min(h, cw_ * 2000 / 1792) // 2 * 2)
    cx0 = int(min(max(0, (gx0 + gx1) / 2 - cw_ / 2), w - cw_))
    cy0 = int(min(max(0, (gy0 + gy1) / 2 - ch_ * 0.56), h - ch_))     # a little more wall above than table below
    print(name, "group takes", round((gx1 - gx0) / w, 3), "of the photo's width; cut", cw_, "by", ch_, "at", cx0, cy0)
    gh, g, run = read(cx0, cy0, cw_, ch_)
    m = (np.cumsum(run, axis=0) > 0).astype(np.float32)
    y0 = (2400 - gh) // 2 + 120
    pic = np.empty((2400, 1792, 3), np.float32)
    pic[:y0] = g[2:6].mean(0)[None]; pic[y0 + gh:] = g[-6:-2].mean(0)[None]; pic[y0:y0 + gh] = g
    outline = np.zeros((2400, 1792), np.float32)
    outline[y0:y0 + gh] = m
    rows = np.where(run.any(1))[0]
    outline[y0 + rows[-1] + 1:] = 0            # nothing below the lowest product pixel
    dst = SRC / f"_pair-{name}.webp"
    save(pic.astype(np.uint8), dst, 1792)
    np.save(SRC / f"_pair-{name}-outline.npy", outline)
    return dst


def ff(src, vf, dst, q="92"):
    dst.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vf", vf, "-c:v", "libwebp", "-quality", q, str(dst)],
                       capture_output=True, text=True)
    print(("FAILED " if r.returncode else "wrote ") + dst.relative_to(ROOT).as_posix() + (" " + r.stderr.strip()[:160] if r.returncode else ""))


def main():
    only = [a for a in sys.argv[1:] if not a.startswith("-")]
    for name, (x, y, side) in BOXES.items():
        if only and name not in only:
            continue
        src = SRC / f"{name}.jpg"
        if not src.exists():
            print(f"MISSING {src.relative_to(ROOT).as_posix()}")
            continue
        big = src
        if (SRC / f"_group-{name}.jpg").exists():
            big = group_photo(name)
        elif name in PAIRS and all((SRC / f"{n}.jpg").exists() for n in PAIRS[name]):
            big = pair_photo(name)
        ff(big, "scale=1200:-2:flags=lanczos,unsharp=5:5:0.5:5:5:0", OUT / f"{name}.webp")
        ff(big, "scale=800:-2:flags=lanczos,unsharp=5:5:0.6:5:5:0", OUT / f"{name}-800.webp")
        # The square home card cut. A single product or a stitched row gets 204 px of backdrop added at each side.
        # A group photo is a wide, low row, so that much side room left it small on its card: Dec 2 2026, Dourado asked
        # for more without making it tight. It gets GROUP_SIDE at each side, and the square is set so the group's
        # middle stands 57 percent of the way down.
        side_pad, sq_top = 204, 0
        if (SRC / f"_group-{name}.jpg").exists():
            side_pad = GROUP_SIDE
            rows = np.where(np.load(SRC / f"_pair-{name}-outline.npy").any(1))[0]
            sq = 1792 + 2 * side_pad
            sq_top = int(min(max(0, 95 + (rows[0] + rows[-1]) / 2 - 0.57 * sq), 2495 - sq))
        sq = 1792 + 2 * side_pad
        for w in (800, 1200):
            ff(big, f"pad={sq}:2495:{side_pad}:95,fillborders=left={side_pad}:right={side_pad}:top=95:mode=smear,crop={sq}:{sq}:0:{sq_top},"
                    f"scale={w}:{w}:flags=lanczos,unsharp=5:5:0.5:5:5:0", OUT / "sq" / f"{name}-{w}.webp", "90")
        ff(src, f"crop={side}:{side}:{x}:{y},scale={SIZE}:{SIZE}:flags=lanczos,unsharp=3:3:0.7:3:3:0", OUT / "thumbs" / f"{name}.webp")
        ff(src, STUDIO_CROP, OUT / "thumbs" / f"{name}-full.webp", "90")
        img = load(src)
        _, _, _, cx, top, base = analyse(img)
        m = silhouette(img, cx, top, base)
        cols = np.where((m > 0.5).any(0))[0]; rws = np.where((m > 0.5).any(1))[0]
        x0, x1, y0, y1 = cols[0] - 6, cols[-1] + 7, rws[0] - 6, rws[-1] + 7
        crop = img[y0:y1, x0:x1].astype(np.uint8); al = (m[y0:y1, x0:x1] * 255).astype(np.uint8)
        save(crop, OUT / f"card-{name}.webp", max(2, int(round(400 * crop.shape[1] / crop.shape[0] / 2)) * 2), alpha=al)
        print(f"wrote public/images/products/card-{name}.webp")
    return 0


if __name__ == "__main__":
    sys.exit(main())
