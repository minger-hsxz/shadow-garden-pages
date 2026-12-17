# -*- coding: utf-8 -*-
"""Tight-crop transparent margins on assets/ln/*-art.png and rebuild icons."""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "ln"
ALPHA_MIN = 12
PAD = 2


def content_bbox(rgba: np.ndarray):
    alpha = rgba[:, :, 3]
    rgb = rgba[:, :, :3].astype(np.int16)
    # Keep visible pixels; ignore near-black opaque pads that sometimes remain.
    mask = (alpha >= ALPHA_MIN) & (rgb.sum(axis=2) > 18)
    ys, xs = np.where(mask)
    if len(xs) == 0:
        ys, xs = np.where(alpha >= ALPHA_MIN)
    if len(xs) == 0:
        return None
    y0, y1 = int(ys.min()), int(ys.max()) + 1
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    h, w = alpha.shape
    y0 = max(0, y0 - PAD)
    x0 = max(0, x0 - PAD)
    y1 = min(h, y1 + PAD)
    x1 = min(w, x1 + PAD)
    return x0, y0, x1, y1


def make_icon(art: Image.Image, size=128) -> Image.Image:
    w, h = art.size
    top = art.crop((0, 0, w, max(1, int(h * 0.48)))).convert("RGBA")
    box = content_bbox(np.array(top))
    if box:
        top = top.crop(box)
    top.thumbnail((size, size), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(top, ((size - top.width) // 2, (size - top.height) // 2), top)
    return canvas


def trim_one(path: Path) -> None:
    im = Image.open(path).convert("RGBA")
    before = im.size
    box = content_bbox(np.array(im))
    if not box:
        print("skip empty", path.name)
        return
    cropped = im.crop(box)
    # Also re-sync from 抠图 source if this pid has a fresher source? art file only.
    cropped.save(path)
    pid = path.name[: -len("-art.png")]
    make_icon(cropped).save(OUT / ("%s-icon.png" % pid))
    print("trim", path.name, before, "->", cropped.size)


def main() -> None:
    arts = sorted(OUT.glob("*-art.png"))
    for path in arts:
        trim_one(path)


if __name__ == "__main__":
    main()
