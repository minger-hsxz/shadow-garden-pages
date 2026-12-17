# -*- coding: utf-8 -*-
"""Cut character figures from light-novel profile cards into assets/ln/."""
from __future__ import annotations

import json
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
LN_DIR = ROOT / "轻小说人物档案图"
OUT_DIR = ROOT / "assets" / "ln"
PROFILES = ROOT / "profiles.json"

# Rough crop boxes as fractions (x0, y0, x1, y1) of full card — character-dominant region.
CROPS = {
    "shadow": (0.02, 0.05, 0.58, 0.98),
    "alpha": (0.35, 0.02, 0.98, 0.98),
    "beta": (0.02, 0.05, 0.55, 0.98),
    "camma": (0.35, 0.02, 0.98, 0.98),
    "delta": (0.02, 0.05, 0.55, 0.98),
    "epsilon": (0.30, 0.02, 0.98, 0.98),
    "zeta": (0.02, 0.05, 0.55, 0.98),
    "eta": (0.30, 0.02, 0.98, 0.98),
    "rose": (0.02, 0.05, 0.55, 0.98),
    "alexiamid": (0.02, 0.05, 0.55, 0.98),
    "clare": (0.02, 0.05, 0.55, 0.98),
    "shelly": (0.35, 0.05, 0.98, 0.98),
    "annerose": (0.35, 0.02, 0.98, 0.98),
    "yukime": (0.25, 0.02, 0.98, 0.98),
    "aurora": (0.02, 0.05, 0.55, 0.98),
    "akane": (0.25, 0.05, 0.85, 0.98),
    "minoru": (0.15, 0.05, 0.70, 0.98),
    "nazono": (0.02, 0.05, 0.58, 0.98),
    "alfred": (0.35, 0.02, 0.98, 0.98),
    "sakura": (0.02, 0.05, 0.58, 0.98),
    "lalanoa": (0.35, 0.02, 0.98, 0.98),
    "omega": (0.30, 0.02, 0.90, 0.98),
    "kai": (0.02, 0.05, 0.55, 0.98),
    "kanade": (0.35, 0.05, 0.98, 0.98),
    "christina": (0.02, 0.05, 0.55, 0.98),
    "nina": (0.30, 0.02, 0.95, 0.98),
    "victoria": (0.02, 0.05, 0.58, 0.98),
    "664": (0.15, 0.08, 0.52, 0.98),
    "665": (0.45, 0.05, 0.88, 0.98),
}

FILE_BY_ID = {
    "shadow": "希德.png",
    "alpha": "阿尔法.png",
    "beta": "贝塔.png",
    "camma": "伽玛.png",
    "delta": "德尔塔.png",
    "epsilon": "伊普西龙.png",
    "zeta": "泽塔.jpg",
    "eta": "伊塔.jpg",
    "rose": "萝兹.png",
    "alexiamid": "阿雷克西亚.png",
    "clare": "克莱尔.png",
    "shelly": "雪莉.png",
    "annerose": "安妮罗洁.png",
    "yukime": "雪姬.png",
    "aurora": "奥罗拉.jpg",
    "akane": "西野茜.jpg",
    "minoru": "影野实.jpg",
    "nazono": "纳佐诺.webp",
    "alfred": "阿尔弗雷德.webp",
    "sakura": "樱.webp",
    "lalanoa": "拉拉诺娅.webp",
    "omega": "欧米伽.jpg",
    "kai": "凯.jpg",
    "kanade": "奏.jpg",
    "christina": "克里斯蒂娜.jpg",
    "nina": "妮娜.jpg",
    "victoria": "维多利亚（559）.jpg",
    "664": "664、665.jpg",
    "665": "664、665.jpg",
}


def load_session():
    try:
        from rembg import new_session, remove

        session = new_session("u2net")
        return session, remove
    except Exception as exc:
        print("rembg unavailable:", exc)
        return None, None


def crop_box(img: Image.Image, box):
    w, h = img.size
    x0, y0, x1, y1 = box
    return img.crop((int(w * x0), int(h * y0), int(w * x1), int(h * y1)))


def grabcut_cutout(rgb: np.ndarray) -> Image.Image:
    """Fallback GrabCut on already-cropped character region."""
    h, w = rgb.shape[:2]
    mask = np.zeros((h, w), np.uint8)
    rect = (max(2, w // 20), max(2, h // 40), max(1, w - w // 10), max(1, h - h // 20))
    bgd = np.zeros((1, 65), np.float64)
    fgd = np.zeros((1, 65), np.float64)
    cv2.grabCut(rgb, mask, rect, bgd, fgd, 5, cv2.GC_INIT_WITH_RECT)
    mask2 = np.where((mask == 2) | (mask == 0), 0, 255).astype("uint8")
    # soft edge
    mask2 = cv2.GaussianBlur(mask2, (5, 5), 0)
    rgba = np.dstack([rgb, mask2])
    return Image.fromarray(rgba, "RGBA")


def make_icon(art: Image.Image, size=128) -> Image.Image:
    # focus upper body
    w, h = art.size
    top = art.crop((0, 0, w, int(h * 0.45)))
    top = top.convert("RGBA")
    # trim transparent
    bbox = top.getbbox()
    if bbox:
        top = top.crop(bbox)
    top.thumbnail((size, size), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.paste(top, ((size - top.width) // 2, (size - top.height) // 2), top)
    return canvas


def process_one(pid: str, session, remove_fn) -> None:
    src = LN_DIR / FILE_BY_ID[pid]
    if not src.exists():
        print("missing", src)
        return
    img = Image.open(src).convert("RGB")
    cropped = crop_box(img, CROPS[pid])
    if remove_fn is not None:
        out = remove_fn(cropped, session=session)
        if not isinstance(out, Image.Image):
            out = Image.open(out).convert("RGBA")
        else:
            out = out.convert("RGBA")
    else:
        out = grabcut_cutout(np.array(cropped))
    # trim
    bbox = out.getbbox()
    if bbox:
        out = out.crop(bbox)
    art_path = OUT_DIR / ("%s-art.png" % pid)
    icon_path = OUT_DIR / ("%s-icon.png" % pid)
    out.save(art_path)
    make_icon(out).save(icon_path)
    print("ok", pid, out.size)


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    session, remove_fn = load_session()
    for pid in FILE_BY_ID:
        process_one(pid, session, remove_fn)
    # sanity: ensure profiles point to existing files
    data = json.loads(PROFILES.read_text(encoding="utf-8"))
    for p in data["profiles"]:
        if p.get("ln_art"):
            path = ROOT / p["ln_art"]
            if not path.exists():
                print("WARN missing art for", p["id"], path)


if __name__ == "__main__":
    main()
