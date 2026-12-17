# -*- coding: utf-8 -*-
"""Sync user-edited cutouts from 轻小说人物档案图/抠图 into assets/ln."""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "轻小说人物档案图" / "抠图"
OUT = ROOT / "assets" / "ln"
ALPHA_MIN = 12
PAD = 2

MAP = {
    "克里斯蒂娜.png": "christina",
    "妮娜.png": "nina",
    "奏.png": "kanade",
    "拉拉诺娅.webp": "lalanoa",
    "樱.webp": "sakura",
    "阿尔弗雷德.webp": "alfred",
    "影野实.png": "minoru",
    "纳佐诺.webp": "nazono",
}


def content_bbox(rgba):
    alpha = rgba[:, :, 3]
    rgb = rgba[:, :, :3].astype(np.int16)
    mask = (alpha >= ALPHA_MIN) & (rgb.sum(axis=2) > 18)
    ys, xs = np.where(mask)
    if len(xs) == 0:
        ys, xs = np.where(alpha >= ALPHA_MIN)
    if len(xs) == 0:
        return None
    y0, y1 = int(ys.min()), int(ys.max()) + 1
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    h, w = alpha.shape
    return (
        max(0, x0 - PAD),
        max(0, y0 - PAD),
        min(w, x1 + PAD),
        min(h, y1 + PAD),
    )


def tight_crop(im):
    box = content_bbox(np.array(im.convert("RGBA")))
    return im.crop(box) if box else im


def make_icon(art, size=128):
    w, h = art.size
    top = art.crop((0, 0, w, max(1, int(h * 0.48)))).convert("RGBA")
    top = tight_crop(top)
    top.thumbnail((size, size), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(top, ((size - top.width) // 2, (size - top.height) // 2), top)
    return canvas


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, pid in MAP.items():
        src = SRC / name
        if not src.exists():
            print("missing", src)
            continue
        im = tight_crop(Image.open(src).convert("RGBA"))
        art_path = OUT / ("%s-art.png" % pid)
        icon_path = OUT / ("%s-icon.png" % pid)
        im.save(art_path)
        make_icon(im).save(icon_path)
        print("ok", pid, im.size, "from", name)


if __name__ == "__main__":
    main()
