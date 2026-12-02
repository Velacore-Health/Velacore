"""The pictures on the home page goal tiles, two per tile: the product on white for the resting tile and the same
product on the tile's hover colour. The site fades from one to the other, so nothing is cut out.

Dec 1 2026, Dourado: the cut-outs on the tiles looked poor on the hover colour. A clear glass vial cut from a photo on
a pale backdrop carries that backdrop inside the glass, and no trimming removes it. Gemini photographs the product
twice instead, the second as an edit of the first so the product does not move.

Run from the repo root:  python -I tools/make_tile_shots.py            every pair found
Sources: assets-in/products/tiles/<goal>-white.jpg and <goal>-on.jpg, square.
Writes public/images/products/tile-<goal>.webp and tile-<goal>-on.webp, 600 by 800, and prints the hover colour read
from the second picture. That colour goes in public/styles.css as the tile's --hov, so picture and tile are one colour.
"""
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "assets-in" / "products" / "tiles"
OUT = ROOT / "public" / "images" / "products"
# Each pair is framed on its own product, measured on the white picture: the product takes 84 percent of the height and
# stands a little left of centre, 44 percent across, which leaves room for its shadow on the right. public/styles.css relies on these two numbers for where the glow sits.
TALL, ACROSS = 0.84, 0.44


def frame(a, bg):
    """Where the product stands in one picture. Each picture of a pair is framed on its own product, because an edit
    in Gemini can leave the product a little larger or smaller than before, and the two must sit exactly on each other.
    The shadow is left out: the sides are read in the upper 70 percent of the product, above where the shadow lies, and
    the foot is read only between those sides."""
    d = np.abs(a - bg).max(2) > 28
    rows = np.where(d.sum(1) > 20)[0]
    y0 = int(rows[0]); upper = d[y0:y0 + int((rows[-1] - y0) * 0.7)]
    cols = np.where(upper.sum(0) > 20)[0]
    x0, x1 = int(cols[0]), int(cols[-1])
    inner = np.where(d[:, x0:x1 + 1].sum(1) > (x1 - x0) * 0.5)[0]
    y1 = int(inner[-1])
    ch = int(round((y1 - y0) / TALL)); cw = int(round(ch * 0.75))
    x = int(round((x0 + x1) / 2 - ACROSS * cw)); y = int(round(y0 - (1 - TALL) * 0.45 * ch))
    return x, y, cw, ch, round((x1 - x0) / ch, 3)


def load(path):
    w, h = [int(v) for v in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(path)],
                                            capture_output=True, text=True).stdout.strip().split(",")]
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(h, w, 3).astype(np.float32)


def flat(a, bg):
    """Set the plain background to one exact colour. A photo's flat colour still wavers by a few levels, which would
    show as a faint box on the tile. Pixels within a few levels of the background become it; the shadow keeps its fade."""
    d = np.abs(a - bg).max(2)
    k = np.clip((d - 3.0) / 7.0, 0, 1); k = k * k * (3 - 2 * k)
    return bg + (a - bg) * k[:, :, None]


def save(a, path):
    h, w = a.shape[:2]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-i", "-",
                    "-vf", "scale=600:800:flags=lanczos", "-c:v", "libwebp", "-lossless", "1", str(path)],
                   input=np.clip(a, 0, 255).astype(np.uint8).tobytes(), check=True)
    print("wrote", path.relative_to(ROOT).as_posix())


def main():
    only = sys.argv[1:]
    for white in sorted(SRC.glob("*-white.jpg")):
        goal = white.name[:-len("-white.jpg")]
        on = SRC / f"{goal}-on.jpg"
        if (only and goal not in only) or not on.exists():
            continue
        box = None
        for src, name, fixed in ((white, f"tile-{goal}.webp", np.array([255.0, 255.0, 255.0], np.float32)), (on, f"tile-{goal}-on.webp", None)):
            a = load(src); h, w = a.shape[:2]
            edge = np.concatenate([a[:30].reshape(-1, 3), a[-30:].reshape(-1, 3), a[:, :30].reshape(-1, 3)])
            bg = np.median(edge, 0)
            if fixed is not None:
                a = a + (fixed - bg)             # a white that reads 253 is lifted to 255, the tile's own white
                bg = fixed
            bg = np.round(bg)
            a = flat(a, bg)
            box = frame(a, bg)
            print(goal, name, "product width over picture height", box[4])
            x, y, cw, ch = box[:4]
            pad = max(0, -x, -y, x + cw - w, y + ch - h)
            if pad:                                       # the frame may reach past the photo: the flat background carries on
                big = np.empty((h + 2 * pad, w + 2 * pad, 3), np.float32); big[:] = bg; big[pad:pad + h, pad:pad + w] = a
                a, x, y = big, x + pad, y + pad
            crop = a[y:y + ch, x:x + cw]
            # the last trace of shadow eases to the background over the outer 60 pixels, so the rim is the exact colour
            ry = np.minimum(np.arange(ch), ch - 1 - np.arange(ch)); rx = np.minimum(np.arange(cw), cw - 1 - np.arange(cw))
            win = np.clip(np.minimum(ry[:, None], rx[None, :]) / 60.0, 0, 1)[:, :, None]
            crop = bg + (crop - bg) * win
            rim = np.concatenate([crop[0], crop[-1], crop[:, 0], crop[:, -1]])
            print(goal, name, "background", "#%02X%02X%02X" % tuple(int(v) for v in bg), "rim off background by", float(np.abs(rim - bg).max()))
            save(crop, OUT / name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
