# -*- coding: utf-8 -*-
"""Merge Altema card pages (scripts/altema_cards.json) into profiles.json as `cards`.

altema_cards.json: {altema_id: {char, card, age, role, profile_fetched, ...}}
Each profile gets `cards`: [{id, name, age, age_state, role, note, url}], sorted by age then id.
Old Altema entries in `age_records` are converted into cards (keeping their notes) and removed.
Run: python merge_altema_cards.py   (then sync_html_profiles.py and 可视化/_build_html.py)
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILES = ROOT / "profiles.json"
CARDS = Path(__file__).resolve().parent / "altema_cards.json"

CHAR_TO_ID = {
    "アルファ": "alpha", "ベータ": "beta", "ガンマ": "camma", "デルタ": "delta",
    "イプシロン": "epsilon", "ゼータ": "zeta", "イータ": "eta", "イオタ": "iota",
    "ラムダ": "lambda", "ニュー": "nu", "ウィクトーリア": "victoria", "ローズ": "rose",
    "アレクシア": "alexiamid", "アイリス": "irismid", "クレア": "clare", "シェリー": "shelly",
    "ベアトリクス": "beatrix", "ユキメ": "yukime", "アンネローゼ": "annerose",
    "アウロラ": "aurora", "エリザベート": "elizabeth", "オリヴィエ": "ollivier",
    "リリ": "riri", "フレイヤ": "freya", "シャドウ": "shadow", "シド": "shadow",
    "ジミナ・セーネン": "mundane", "ジョン・スミス": "john-smith",
}
PREFIXES = ("正月", "バレンタイン", "水着", "ハロウィン", "クリスマス", "浴衣")
ALIASES = {"クレア・カゲノー": "クレア", "ローズ・オリアナ": "ローズ"}
GENERIC_NOTES = {"早期造型对应卡。数字按卡面资料记录。", "对应卡牌资料栏年龄。"}
ROLE = {"アタッカー": "攻击", "タンク": "坦克", "サポート": "辅助"}
ATTR = {"赤": "红", "青": "蓝", "緑": "绿", "黄": "黄"}


def role_zh(role):
    if not role or "/" not in role:
        return ""
    kind, attr = role.split("/", 1)
    return "%s·%s" % (ATTR.get(attr, attr), ROLE.get(kind, kind))


def url_of(cid):
    return "https://altema.jp/kagemasu/chara/%d" % cid


def char_key(name):
    name = ALIASES.get(name, name)
    for prefix in PREFIXES:
        if name.startswith(prefix) and name[len(prefix):] in CHAR_TO_ID:
            return name[len(prefix):]
    return name


def parse_age(raw):
    if raw is None:
        return None, "unfetched"
    m = re.match(r"^\s*(\d+)\s*[歳岁]", raw)
    if m:
        return int(m.group(1)), None
    return None, "empty"


def main():
    data = json.loads(PROFILES.read_text(encoding="utf-8"))
    raw = json.loads(CARDS.read_text(encoding="utf-8"))
    by_profile = {}

    def put(pid, card):
        bucket = by_profile.setdefault(pid, {})
        old = bucket.get(card["id"])
        if old is None:
            bucket[card["id"]] = card
            return
        # same Altema id seen twice: keep the hand-written note, take name/role from the
        # freshly parsed page, and prefer whichever record actually has an age number
        merged = dict(old)
        if card.get("name"):
            merged["name"] = card["name"]
        if card.get("role"):
            merged["role"] = card["role"]
        if old["age"] is None and card["age"] is not None:
            merged["age"], merged["age_state"] = card["age"], card.get("age_state")
        elif old["age"] is None and old.get("age_state") == "unfetched":
            merged["age_state"] = card.get("age_state")
        if card.get("note") and not merged.get("note"):
            merged["note"] = card["note"]
        bucket[card["id"]] = merged

    # 1) legacy Altema entries from age_records (hand-checked, keep notes)
    for p in data["profiles"]:
        for c in p.get("cards", []):  # keep earlier merge results (idempotent re-runs)
            put(p["id"], dict({"age_state": None, "role": "", "note": ""}, **c))
        keep = []
        for rec in p.get("age_records", []):
            m = re.search(r"altema\.jp/kagemasu/chara/(\d+)", rec.get("url") or "")
            if not m:
                keep.append(rec)
                continue
            age, state = parse_age(rec["value"].replace(" ", ""))
            put(p["id"], {
                "id": int(m.group(1)), "name": rec["label"].strip("［］"), "age": age,
                "age_state": state, "role": "", "note": rec.get("note", ""),
                "url": url_of(int(m.group(1))),
            })
        p["age_records"] = keep

    # 2) newly collected cards
    unknown = set()
    for key, rec in raw.items():
        age, state = parse_age(rec["age"])
        name = rec["card"]
        if "&" in rec["char"] or "＆" in rec["char"]:
            targets = [CHAR_TO_ID[c] for c in re.split("[&＆]", rec["char"]) if c in CHAR_TO_ID]
            name = name + "（联动同框）"
        else:
            pid = CHAR_TO_ID.get(char_key(rec["char"]))
            targets = [pid] if pid else []
        if not targets:
            unknown.add(rec["char"])
            continue
        for t in targets:
            put(t, {
                "id": int(key), "name": name, "age": age, "age_state": state,
                "role": role_zh(rec.get("role")), "note": "", "url": url_of(int(key)),
            })
    if unknown:
        print("unmapped:", sorted(unknown))

    total = 0
    for p in data["profiles"]:
        cards = list(by_profile.get(p["id"], {}).values())
        if not cards:
            p.pop("cards", None)
            continue
        # ids are Altema ints; cards only seen in Bilibili titles use "bili:<BV>" strings (kept last)
        cards.sort(key=lambda c: (c["age"] is None, c["age"] or 0, isinstance(c["id"], str),
                                  c["id"] if isinstance(c["id"], int) else 0, str(c["id"])))
        for c in cards:
            if c.get("note") in GENERIC_NOTES:
                c["note"] = ""
            for key in ("note", "role", "age_state"):
                if not c.get(key):
                    c.pop(key, None)
        p["cards"] = cards
        total += len(cards)
        ages = sorted({c["age"] for c in cards if c["age"] is not None})
        for rec in p.get("age_records", []):
            m = re.match(r"^(\d+)\s*岁$", rec["value"])
            if m:
                ages.append(int(m.group(1)))
        ages = sorted(set(ages))
        if ages:
            p["age_summary"] = "／".join(str(a) for a in ages) if len(ages) <= 3 else "%d–%d" % (ages[0], ages[-1])
        print(p["id"], len(cards), p.get("age_summary"))
    data["source_note"] = data["source_note"].replace(
        "年龄字段 age_records 可包含多个时点。",
        "年龄字段 age_records 可包含多个时点；手游每套造型算一张卡，已收集的 Altema 卡页单独放在 cards 字段（年龄抄自卡页资料栏，空栏记 age_state=empty，未取到卡页资料记 unfetched）。",
        1,
    )
    PROFILES.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("cards total", total)


if __name__ == "__main__":
    main()
