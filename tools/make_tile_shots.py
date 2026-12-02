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
CROP = (0.23, 0.10, 0.60, 0.80)      # left, top, width, height as shares of the square: the product and its whole shadow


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
        for src, name, fixed in ((white, f"tile-{goal}.webp", np.array([255.0, 255.0, 255.0], np.float32)), (on, f"tile-{goal}-on.webp", None)):
            a = load(src); h, w = a.shape[:2]
            edge = np.concatenate([a[:30].reshape(-1, 3), a[-30:].reshape(-1, 3), a[:, :30].reshape(-1, 3)])
            bg = np.median(edge, 0)
            if fixed is not None:
                a = a + (fixed - bg)             # a white that reads 253 is lifted to 255, the tile's own white
                bg = fixed
            bg = np.round(bg)
            a = flat(a, bg)
            x, y, cw, ch = int(CROP[0] * w), int(CROP[1] * h), int(CROP[2] * w), int(CROP[3] * h)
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
