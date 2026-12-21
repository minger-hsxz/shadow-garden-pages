# -*- coding: utf-8 -*-
"""Add Chinese card names (name_zh) to profiles.json `cards` from the official Bilibili
account TeamCaravan (https://space.bilibili.com/3546788246063715/upload/video).

Video titles look like「角色介绍PV [卡面名]角色名」; the bracketed part is the CN card name.
- Cards already in profiles.json (matched by Altema id) get `name_zh`.
- Cards that only show up in video titles (Altema page not collected yet) are appended with
  name_zh only: no color/role, no age (age_state=unfetched), url = the Bilibili video.
  Their id is "bili:<BV号>". When the Altema page gets collected later, re-run
  merge_altema_cards.py, then fill in `name` (JP), role and age by hand / script.

Idempotent. Run: python add_card_names_zh.py   (then sync_html_profiles.py)
Input: bili_videos.json = [[title, url, date], ...] (optional, only used for new-card links).
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "profiles.json"
VIDEOS = Path(__file__).resolve().parent / "bili_videos.json"

# (CN card name, [profile ids], Altema id or None, title key used to find the video)
CARDS = [
    ("暗影中飞舞的双刀", ["iota"], 220, "[闇影中飞舞的双刀]伊奥塔"),
    ("魔人化强者", ["shadow"], 217, "[魔人化强者]暗影"),
    ("不可逆的英雄", ["freya"], 216, "[不可逆的英雄]芙蕾雅"),
    ("缜密", ["epsilon"], 212, "[缜密]艾普西隆"),
    ("魔人化公主", ["rose"], 202, "[魔人化公主]萝兹"),
    ("白影第六席", ["zeta"], 190, "[白影第六席]泽塔"),
    ("魔人化圣女", ["riri"], 187, "[魔人化圣女]莉莉"),
    ("救世圣女", ["riri"], 181, "[救世圣女]莉莉"),
    ("暴君", ["delta"], 178, "[暴君]德尔塔"),
    ("行走于暗影之人", ["victoria"], 177, "[行走于暗影之人]维多利亚"),
    ("魔人化妖狐", ["yukime"], 171, "[魔人化妖狐]雪姬"),
    ("宣告开辟之影", ["shadow"], 151, "[宣告开闢之影]暗影"),
    ("白影第二席", ["beta"], 147, "[白影第二席]贝塔"),
    ("魔人化圣骑士", ["ollivier"], 144, "[魔人化圣骑士]奥利维埃"),
    ("起始的圣骑士", ["ollivier"], 139, "[起始的圣骑士]奥利维埃"),
    ("统辖月夜之影", ["shadow"], 135, "[统辖月夜之影]暗影"),
    ("最佳劲敌拍档（联动同框）", ["beta", "epsilon"], 106, "[最佳劲敌拍档]艾普西隆＆贝塔"),
    ("白影第一席", ["alpha"], 103, "[白影第一席]阿尔法"),
    ("传说中的金毛九尾", ["yukime"], 99, "[传说中的金毛九尾]雪姬"),
    ("鲜红噬血女王", ["elizabeth"], 92, "[鲜红噬血女王]伊丽莎白"),
    ("月光指示的方向", ["rose"], 84, "[月光指示的方向]「萝兹」"),
    ("潜伏于暗影之中，狩猎暗影之人", ["shadow"], 60, "潜伏于暗影之中，狩猎暗影之人"),
    # --- only seen in video titles (not in Altema data yet) ---
    ("魔人化英雄", ["freya"], None, "[魔人化英雄]芙蕾雅"),
    ("恶梦", ["eta"], None, "[恶梦]伊塔"),
    ("魔人化第一席", ["alpha"], None, "[魔人化第一席]阿尔法"),
    ("最优秀", ["alpha"], None, "[最优秀]阿尔法"),
    ("魔人化第三席", ["camma"], None, "[魔人化第三席]伽玛"),
    ("魔人化第四席", ["delta"], None, "[魔人化第四席]德尔塔"),
    ("白影第五席", ["epsilon"], None, "[白影第五席]艾普西隆"),
    ("魔人化第五席", ["epsilon"], None, "[魔人化第五席]艾普西隆"),
    ("魔人化第六席", ["zeta"], None, "[魔人化第六席]泽塔"),
    ("魔人化第七席", ["eta"], None, "[魔人化第七席]伊塔"),
    ("魔人化狂信者", ["victoria"], None, "[魔人化狂信者]维多利亚"),
    ("魔人化第二公主", ["alexiamid"], None, "[魔人化第二公主]阿蕾克希亚"),
    ("平庸剑法", ["alexiamid"], None, "[平庸剑法]「阿蕾克希亚」"),
    ("魔人化附体者", ["clare"], None, "[魔人化附体者]克蕾娅"),
    ("存在左手的那股力量", ["clare"], None, "[存在左手的那股力量]「克蕾娅」"),
    ("游荡于月夜下", ["aurora"], None, "[游盪于月夜下]「奥萝拉」"),
    ("影之双始者（联动同框）", ["shadow", "alpha"], None, "[影之双始者]暗影＆阿尔法"),
    ("至高紫色光辉（联动同框）", ["shadow", "aurora"], None, "[至高紫色光辉]暗影＆奥萝拉"),
    ("暴天双牙（联动同框）", ["zeta", "delta"], None, "[暴天双牙]泽塔＆德尔塔"),
    ("缜密逻辑的二重奏（联动同框）", ["eta", "epsilon"], None, "[缜密逻辑的二重奏]伊塔＆艾普西隆"),
    ("我们也想成为主角（联动同框）", ["hyoro", "jagga"], None, "[我们也想成为主角]尤洛＆贾卡"),
]
NEW_NOTE = "卡名仅见于 B 站官方视频标题，Altema 卡页尚未收录；日文卡名、颜色、年龄待补。"


def norm(text):
    return re.sub(r"[\s\u3000]+", "", text)


def find_video(key, videos):
    hits = [v for v in videos if norm(key) in norm(v[0])]
    if not hits:
        return None
    hits.sort(key=lambda v: 0 if "角色介绍" in v[0] else 1)
    return hits[0][1]


def main():
    data = json.loads(PROFILES.read_text(encoding="utf-8"))
    videos = json.loads(VIDEOS.read_text(encoding="utf-8")) if VIDEOS.exists() else []
    profiles = {p["id"]: p for p in data["profiles"]}
    named = added = 0
    nolink = []
    for zh, pids, altema_id, key in CARDS:
        video = find_video(key, videos)
        for pid in pids:
            profile = profiles[pid]
            cards = profile.setdefault("cards", [])
            if altema_id is not None:
                hit = [c for c in cards if c["id"] == altema_id]
                if not hit:
                    print("MISSING altema card", pid, altema_id, zh)
                    continue
                hit[0]["name_zh"] = zh
                named += 1
                continue
            bv = re.search(r"/video/(BV\w+)", video or "")
            cid = "bili:%s" % bv.group(1) if bv else "bili:" + norm(key)
            hit = [c for c in cards if c["id"] == cid]
            if not hit:
                card = {"id": cid, "name": zh, "name_zh": zh, "age": None, "age_state": "unfetched",
                        "note": NEW_NOTE}
                if video:
                    card["url"] = video
                else:
                    nolink.append(zh)
                cards.append(card)
                added += 1
    for profile in data["profiles"]:
        cards = profile.get("cards")
        if cards:
            cards.sort(key=lambda c: (c["age"] is None, c["age"] or 0, isinstance(c["id"], str),
                                      c["id"] if isinstance(c["id"], int) else 0, str(c["id"])))
    PROFILES.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("named", named, "added", added, "no video link:", nolink)


if __name__ == "__main__":
    main()
