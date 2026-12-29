# -*- coding: utf-8 -*-
"""Refresh the data loaded by the local birthday, room and relationship pages."""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent
WORKSPACE = ROOT.parent

ROOM_IDS = {
    "暗影": "shadow", "阿尔法": "alpha", "贝塔": "beta", "伽马": "camma",
    "德尔塔": "delta", "伊普西龙": "epsilon", "泽塔": "zeta", "伊塔": "eta",
}

BIRTHDAY_ALIASES = {
    "暗影": "shadow", "姨妈": "beatrix", "尤洛": "hyoro", "贾卡": "jagga",
    "二公主": "alexiamid", "姐姐": "clare", "雪莉": "shelly",
    "萝兹": "rose", "爱丽丝": "irismid", "559": "victoria",
    # 生日表昵称 / 简称 → 档案 id（与 profiles.name_zh 不完全一致时）
    "不败金龙": "goldy", "梅莉": "mary", "吉米那": "mundane", "玛丽": "marie",
}

# 部门、直属名单与治疗线来自官网组织总图。
DEPARTMENTS = [
    {"name": "情报部", "head": "beta", "members": ["sigma"],
     "squad": ["664", "665", "rose"], "squad_name": "664 小队"},
    {"name": "经营部", "head": "camma", "members": ["iota", "nu"]},
    {"name": "军令部", "head": "delta", "members": ["lambda", "pai"]},
    {"name": "游击部", "head": "epsilon", "members": ["kai", "omega"]},
    {"name": "谍报部", "head": "zeta", "members": ["victoria"]},
    {"name": "研发部", "head": "eta", "members": []},
]

HEALERS = {
    "alpha": ["iota", "nu"],
    "epsilon": ["nu", "lambda", "pai", "sigma", "664", "665", "kai", "omega"],
}

PERSONAL_CHARTS = {
    "kai": "凯", "lambda": "拉姆达", "nu": "妞", "omega": "欧米伽",
    "pai": "派", "sigma": "西格玛", "iota": "伊奥塔",
}


def read_original_annotations(path):
    originals = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line:
            continue
        if line.startswith("# "):
            person = line[2:]
            continue
        other, outgoing, *incoming = line.split("|")
        chart = PERSONAL_CHARTS[person]
        originals[(person, other, not incoming)] = {"original": outgoing, "chart": chart}
        if incoming:
            originals[(other, person, False)] = {"original": incoming[0], "chart": chart}
    return originals


def relationship_edges(text, names, originals):
    # 索引每行是一对人物，斜线隔开独立的反向评语。
    index = text.split("## 个人关系索引", 1)[1]
    edges = []
    for line in index.splitlines():
        if not line.startswith("- "):
            continue
        for phrase in line[2:].split(" / "):
            person, direction, other, label = re.fullmatch(
                r"(.+?)\s+(→|↔)\s+(.+?)｜(.+)", phrase
            ).groups()
            start, end, mutual = names[person], names[other], direction == "↔"
            original = originals.get((start, end, mutual), originals.get((end, start, True), {}) if mutual else {})
            edges.append({
                "from": start, "to": end, "mutual": mutual,
                "label": label, "category": "interaction", **original,
            })

    # 总图还记录了个人图索引以外的跨部门互动。
    for person, other, mutual, label, original in [
        ("beta", "epsilon", True, "互为对手", "ライバル"),
        ("delta", "zeta", True, "水火不容", "犬猿の仲"),
        ("eta", "camma", False, "常来索要研究经费", "よく研究費をねだる"),
        ("eta", "beta", False, "常拿她做实验", "よく実験台にする"),
        ("epsilon", "eta", False, "平时关照她", "世話を焼く"),
        ("victoria", "zeta", False, "曾经的朋友", "元お友達"),
        ("victoria", "rose", False, "视为敌人", "敵視"),
        ("664", "rose", False, "新来的队友总让人操心", "何かと心配な新入り"),
        ("665", "rose", False, "新来的队友总让人操心", "何かと心配な新入り"),
    ]:
        edges.append({"from": person, "to": other, "mutual": mutual, "label": label,
                      "original": original, "category": "interaction"})
    for department in DEPARTMENTS:
        head = department["head"]
        edges.append({"from": "alpha", "to": head, "label": f"总指挥 → {department['name']}",
                      "original": "全体指揮", "original_kind": "组织图上的职务", "category": "organization"})
        for member in department["members"]:
            edges.append({"from": head, "to": member, "label": "部下",
                          "original": "部下", "category": "organization"})
        if department.get("squad"):
            leader, *members = department["squad"]
            edges.append({"from": head, "to": leader, "label": "下辖 664 小队",
                          "original": "部下", "category": "organization"})
            for member in members:
                edges.append({"from": leader, "to": member, "label": "小队成员",
                              "original": "664小隊", "original_kind": "组织图上的分组", "category": "organization"})
    for healer, people in HEALERS.items():
        for person in people:
            edges.append({
                "from": healer, "to": person, "category": "healing",
                "label": "共同治疗恶魔附体" if person == "nu" else "治疗恶魔附体",
                "original": "アルファと共に〈悪魔憑き〉を治療" if person == "nu" and healer == "epsilon" else "〈悪魔憑き〉を治療",
                "original_kind": "组织图上的治疗标注",
            })
    return edges


def main():
    times = json.loads((ROOT / "影实时间整理.json").read_text(encoding="utf-8"))
    records = json.loads(
        (WORKSPACE / "角色设定卡" / "profiles.json").read_text(encoding="utf-8")
    )["profiles"]
    brief_records = json.loads(
        (WORKSPACE / "角色设定卡" / "profiles_no_art.json").read_text(encoding="utf-8")
    )["profiles"]
    character_keys = ("name_zh", "icon", "title", "department", "true_name",
                      "public_name", "number_label", "alias")
    characters = {
        p["id"]: {key: p[key] for key in character_keys if key in p}
        for p in records
    }
    briefs = {
        p["id"]: {key: p[key] for key in character_keys if key in p}
        for p in brief_records
    }
    archive_names = {**{p["name_zh"]: p["id"] for p in records}, **BIRTHDAY_ALIASES}
    for birthday in times["birthdays"]:
        names = birthday["name"].split("（", 1)[0].split("/")
        birthday["profiles"] = [archive_names[name] for name in names if name in archive_names]
        birthday["names"] = names
    diagram_names = {**archive_names, **ROOM_IDS, "伊普西隆": "epsilon", "妞": "nu", "666": "rose"}
    sources = WORKSPACE / "手游官网关系图"
    relation_text = (sources / "关系整合.md").read_text(encoding="utf-8")
    originals = read_original_annotations(sources / "日文连线文字.txt")
    payload = {
        "times": times,
        "characters": characters,
        "briefs": briefs,
        "roomIds": ROOM_IDS,
        "network": {
            "head": "alpha",
            "departments": DEPARTMENTS,
            "charts": PERSONAL_CHARTS,
            "edges": relationship_edges(relation_text, diagram_names, originals),
        },
    }
    output = ROOT / "影实可视化数据.js"
    output.write_text(
        "// 由 _build_html.py 生成。\nwindow.shadowGardenData = "
        + json.dumps(payload, ensure_ascii=False, separators=(",", ":"))
        + ";\n",
        encoding="utf-8",
    )
    print(output.name)


if __name__ == "__main__":
    main()
