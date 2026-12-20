# -*- coding: utf-8 -*-
"""One-shot: write abilities into profiles.json for selected characters."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "profiles.json"

ABILITIES = {
    "shadow": {
        "abilities_note": "剑法系列多为个人起名；ATOMIC 系列与其他技能据原作出场整理，描述可后续再核。",
        "abilities": [
            {
                "category": "剑法系列",
                "note": "个人起名",
                "items": [
                    {
                        "name": "平凡之剑",
                        "desc": "把基本功练到极致的剑法。拯救阿雷克西亚时传授给她。",
                    },
                    {
                        "name": "吉米那之剑",
                        "desc": "外人看来速度极快，可使部分对手产生「幻觉」。",
                    },
                    {
                        "name": "自然而然之剑",
                        "desc": "与贝阿多丽丝对战时使用。",
                    },
                    {
                        "name": "舞蹈之剑",
                        "desc": "拯救米莉亚时的剑法，动作看上去像在跳舞。",
                    },
                    {
                        "name": "传承了九千年的一脉单传的暗杀剑",
                        "desc": "暗影伪装成纳佐诺时构思出的剑法。",
                    },
                ],
            },
            {
                "category": "ATOMIC 系列",
                "items": [
                    {
                        "name": "I AM ATOMIC·仿版",
                        "desc": "暗影救泽塔时使用的 ATOMIC，属于未完成版本。",
                    },
                    {
                        "name": "RISING ATOMIC",
                        "desc": "对战谢尔盖时使用。朝单一方向（多为上方）释放；反作用力巨大，常会打出一个大坑。",
                    },
                    {
                        "name": "ARCHETYPE ATOMIC",
                        "desc": "讨伐兽神尔瓦时使用，可视为 ATOMIC 的原型版本。明确具有敌我识别能力。",
                    },
                    {
                        "name": "I AM ATOMIC",
                        "desc": "动画首次登场的 ATOMIC，可视为基础版本。",
                    },
                    {
                        "name": "I AM THE ALL RANGE ATOMIC",
                        "desc": "在圣域中使用的广域破坏核弹。",
                    },
                    {
                        "name": "I AM RECOVERY ATOMIC",
                        "desc": "治疗核弹：可广域疗伤、治愈魔力暴走等。",
                    },
                    {
                        "name": "I AM ATOMIC SWORD",
                        "desc": "将 ATOMIC 附着在刀刃上横扫。",
                    },
                    {
                        "name": "空蝉·ATOMIC",
                        "desc": "对战芬里尔时使用：完善芬里尔的「空蝉」并与 ATOMIC 结合。漫画中视觉表现为大量魔力形成的龙。",
                    },
                    {
                        "name": "I AM CATASTROPHE ATOMIC",
                        "desc": "魔人化暗影的核弹。",
                    },
                ],
            },
            {
                "category": "其他",
                "items": [
                    {
                        "name": "暗之鸟笼",
                        "desc": "对战第四魔王时使用。以细微魔力丝线（动画中为附着魔力的钢丝）切割对手。",
                    },
                    {
                        "name": "液体控制",
                        "desc": "控制体外液体。与奥罗拉对战时从其「血枪」学得，并扩展到水和史莱姆等。伊丽莎白、奥罗拉也会，多以血（血枪）为主。",
                    },
                    {
                        "name": "飞行",
                        "desc": "与伊丽莎白对战时得到证实。",
                    },
                    {
                        "name": "空气手指",
                        "desc": "用手指将空气击打出去。",
                    },
                    {
                        "name": "魔力斩击",
                        "desc": "直接将魔力发射出去。",
                    },
                    {
                        "name": "超载",
                        "desc": "小时候救姐姐时使用。当时身体强度还不够的「妥协式」技能，可暂时超载。",
                    },
                ],
            },
        ],
    },
    "beta": {
        "abilities": [
            {
                "category": "合体技",
                "items": [
                    {
                        "name": "漆黑旋·螺旋式",
                        "desc": "贝塔与伊普西龙的合体技：伊普西龙以精密魔力控制，操控贝塔射出的大量箭矢。",
                        "partners": ["beta", "epsilon"],
                    }
                ],
            }
        ],
    },
    "alpha": {
        "abilities_note": "七影核弹多各自复现暗影核弹的部分特点。",
        "abilities": [
            {
                "category": "ATOMIC",
                "items": [
                    {
                        "name": "阿尔法版 I AM ATOMIC",
                        "desc": "对战拉吉塔时使用。复现暗影核弹的魔力压缩效果；释放后有巨大反噬。",
                    }
                ],
            }
        ],
    },
    "delta": {
        "abilities": [
            {
                "category": "ATOMIC",
                "items": [
                    {
                        "name": "德尔塔版 I AM ATOMIC",
                        "desc": "复现暗影核弹的增益（buff）能力，可为同伴提供强化。",
                    }
                ],
            }
        ],
    },
    "epsilon": {
        "abilities": [
            {
                "category": "ATOMIC／技能",
                "items": [
                    {
                        "name": "伊普西龙版 I AM ATOMIC",
                        "desc": "复现暗影核弹的敌我识别；借空间识别实现。对战辛莫拉时使用。",
                    },
                    {
                        "name": "魔力斩击",
                        "desc": "直接将魔力发射出去。",
                    },
                ],
            },
            {
                "category": "合体技",
                "items": [
                    {
                        "name": "漆黑旋·螺旋式",
                        "desc": "贝塔与伊普西龙的合体技：伊普西龙以精密魔力控制，操控贝塔射出的大量箭矢。",
                        "partners": ["beta", "epsilon"],
                    }
                ],
            },
        ],
    },
    "eta": {
        "abilities": [
            {
                "category": "ATOMIC",
                "items": [
                    {
                        "name": "伊塔版 I AM ATOMIC",
                        "desc": "复现暗影核弹的大规模破坏能力。",
                    }
                ],
            }
        ],
    },
    "riri": {
        "abilities": [
            {
                "category": "能力",
                "items": [
                    {
                        "name": "治疗",
                        "desc": "治疗能力特别强。",
                    }
                ],
            }
        ],
    },
    "freya": {
        "abilities": [
            {
                "category": "能力",
                "items": [
                    {
                        "name": "魔力探测",
                        "desc": "即使相隔一段距离，也能感知魔力性质的变化，并分辨出是谁的魔力。",
                    }
                ],
            }
        ],
    },
    "aurora": {
        "abilities": [
            {
                "category": "技能",
                "items": [
                    {
                        "name": "血枪",
                        "desc": "以血为媒介操控液体并射出攻击。暗影在对战中从她处学得「血枪」，并扩展为可控制水、史莱姆等更多液体。",
                    }
                ],
            }
        ],
    },
    "elizabeth": {
        "abilities": [
            {
                "category": "技能",
                "items": [
                    {
                        "name": "血枪",
                        "desc": "以血为媒介操控液体并射出攻击（血枪）。与奥罗拉同属液体控制系能力，主要控制血液。",
                    }
                ],
            }
        ],
    },
}


def main() -> None:
    data = json.loads(PATH.read_text(encoding="utf-8"))
    note = data.get("source_note", "")
    if "abilities" not in note:
        data["source_note"] = (
            note.rstrip()
            + " 能力／技能／技术（abilities）为粉丝整理条目，剑法名等多属个人起名；待逐条对照原作。"
        )
    by_id = {p["id"]: p for p in data["profiles"]}
    missing = [pid for pid in ABILITIES if pid not in by_id]
    if missing:
        raise SystemExit("missing profiles: " + ", ".join(missing))
    for pid, payload in ABILITIES.items():
        profile = by_id[pid]
        profile["abilities"] = payload["abilities"]
        if payload.get("abilities_note"):
            profile["abilities_note"] = payload["abilities_note"]
        # searchable names
        names = []
        for group in payload["abilities"]:
            for item in group.get("items", []):
                names.append(item["name"])
                names.extend(item.get("alias") or [])
        terms = list(profile.get("search_terms") or [])
        for name in names:
            if name not in terms:
                terms.append(name)
        if terms:
            profile["search_terms"] = terms
    PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print("updated", ", ".join(ABILITIES))


if __name__ == "__main__":
    main()
