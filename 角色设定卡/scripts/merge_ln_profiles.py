# -*- coding: utf-8 -*-
"""Merge light-novel character cards into profiles.json and sync HTML."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILES_PATH = ROOT / "profiles.json"
HTML_PATH = ROOT / "影实角色档案.html"
LN_DIR = "轻小说人物档案图"
LN_ASSET = "assets/ln"
LN_SOURCE = {
    "label": "轻小说人物设定卡",
    "url": LN_DIR + "/",
}

# Parsed from 角色设定卡/轻小说人物档案图/*
LN_CARDS = [
    {
        "id": "shadow",
        "file": "希德.png",
        "age": "15 岁",
        "quote": "「路人也有路人的战斗」",
        "bio": "为成为「影之实力者」反复修行，却因悲剧事故转生异世界。正为在异世界实现前世未能完成的梦想而奋斗。他是暗影花园创立者「暗影」的正体——但只是建了组织，君临却不统治，只想变身暗影、演影之实力者。",
    },
    {
        "id": "alpha",
        "file": "阿尔法.png",
        "age": "15 岁",
        "quote": "「若是你所望，我愿献上此命……」",
        "bio": "经希德的治疗（实验）从腐肉块中苏醒的精灵少女。因获救而深深感激，并心醉于希德。是暗影花园第一位成员、七阴第一席；希德什么都不做，她便成了实质上的统治者。暗影花园急速成长，也因她能干得过头。",
    },
    {
        "id": "beta",
        "file": "贝塔.png",
        "age": "15 岁",
        "quote": "「月亮隐去的今夜，正是与我们相称的世界呢」",
        "bio": "七阴第二席。自封世界第一暗影信徒，人生目标是撰写《暗影大人战记完全版》——内容常被美化、为叙事方便而润色。她以笔名「夏目」活动，代表作有《罗密欧与朱丽叶》《灰姑娘》《小红帽》等。",
    },
    {
        "id": "camma",
        "file": "伽玛.png",
        "age": "17 岁",
        "quote": "「让您久等了，主上」",
        "bio": "七阴第三席，暗影花园的头脑与内政枢纽。表世界以三越商会会长「露娜」闻名。头脑出色，却严重运动音痴，战斗力居七阴之末。日夜锻炼梦想有朝一日与暗影并肩作战，但这份努力恐怕难以开花。",
    },
    {
        "id": "delta",
        "file": "德尔塔.png",
        "age": "15 岁",
        "quote": "「德尔塔很擅长打猎哦」",
        "bio": "七阴第四席，犬型兽人。凭依后被族群驱逐，获暗影所救。战斗本能出众，有「特攻兵器德尔塔」之称，单论战斗力甚至有人认为她是七阴最强。感官敏锐，擅于抹去气息狩猎；但对夸奖与宠溺毫无抵抗力，略显迟钝。",
    },
    {
        "id": "epsilon",
        "file": "伊普西龙.png",
        "age": "17 岁",
        "quote": "「怎么可能让人看穿啊啊啊啊啊啊！！」",
        "bio": "七阴第五席，小个子精灵。魔力操作精细到被称作「致密的伊普西龙」——为了复现「某物」的自然晃动才练成这手绝活。胸垫高、腰勒紧、秘密增高靴拉长腿，用史莱姆装复刻理想身材。",
    },
    {
        "id": "zeta",
        "file": "泽塔.jpg",
        "age": "17 岁",
        "quote": "「一切罪孽，由我来背负」",
        "bio": "七阴第六席，金豹族少女。寡言、冷静。战斗中挥洒剑与环刃等多种武器，天赋之高被称为「天赋的泽塔」，却因容易腻而不擅专精一事。在暗影花园发挥嗅觉担任间谍，各地有独立情报网与部下。",
    },
    {
        "id": "eta",
        "file": "伊塔.jpg",
        "age": "17 岁",
        "quote": "「阴之睿智的发展，本来就会伴随牺牲啊」",
        "bio": "七阴第七席，精灵。寡言、懒散、爱睡。在暗影花园主责研发，以「阴之睿智」为据发明各种东西。为研究不惜牺牲，执着于解开阴之睿智。希德觉得她「为少数所爱之物抛下其余」的生活方式与自己相似，却因对方总缠着要智慧而对她略显粗暴。",
    },
    {
        "id": "rose",
        "file": "萝兹.png",
        "age": "17 岁",
        "quote": "「为了幸福的未来，一起加油吧」",
        "bio": "艺术之国奥里亚那的公主。幼时遭绑架，被一名剑士所救，因而憧憬对方并留学米德加尔魔剑士学园。现为学生会长，细剑高手，有学园最强之传闻。被希德舍身护住后动心；一旦认定目标便一门心思，每天只想着希德。",
    },
    {
        "id": "alexiamid",
        "file": "阿雷克西亚.png",
        "age": "15 岁",
        "quote": "「真乖呢，波奇。来，去捡回来！」",
        "bio": "米德加尔王国公主，希德在魔剑士学园的同学。表面是温柔公主，实质是爱把希德当宠物耍的抖S公主。自幼被拿来与优秀姐姐比较，自卑感很重。并非厌恶希德，只是不擅长坦诚。",
    },
    {
        "id": "clare",
        "file": "克莱尔.png",
        "age": "17 岁",
        "quote": "「敢对希德怎样，我绝对不原谅」",
        "bio": "希德的姐姐，卡盖诺家的明日之星。幼时曾「凭依」，被希德悄悄治愈。剑术优秀，获骑士团挖角，却因担心弟弟而不愿离开身边。因若干事件开始怀疑自己并非凡人，而是特殊存在。",
    },
    {
        "id": "shelly",
        "file": "雪莉.png",
        "age": "16 岁",
        "quote": "「如果一切都结束了，你会听我说吗？」",
        "bio": "米德加尔学园生，副校长的养女。幼时目睹母亲遇害，沉浸于神器研究，成了国内首屈一指的神器研究者。学园里朋友很少，养父为此操心；研究之外的事大多不擅长。",
    },
    {
        "id": "annerose",
        "file": "安妮罗洁.png",
        "age": "21 岁",
        "quote": "「我承认。你很强」",
        "bio": "贝加尔塔帝国女骑士，曾位列贝加尔塔七武剑，却放弃地位踏上修行。为试刀参加武神祭并一路晋级，却被吉米那・塞涅一击打飞，为其深不可测的实力所折服，再次踏上修行，誓有朝一日追上他。",
    },
    {
        "id": "yukime",
        "file": "雪姬.png",
        "age": "??",
        "quote": "「会赢的，是妾身与暗影大人」",
        "bio": "君临无法都市「白塔」的妖狐。以铁扇为武器，舞姿般作战。九尾，在妖狐族中天赋极高。银发水色瞳，常着暴露和服。在无法都市主宰花街，对外也经营普通商会，是精明商人。",
    },
    {
        "id": "aurora",
        "file": "奥罗拉.jpg",
        "age": "??",
        "quote": "「稍微借你一点力量」",
        "bio": "紫瞳的神秘美女，实力足以在战斗中与希德对话；希德亲昵地称她「紫罗兰小姐」。真实身份据说是千年前的「灾厄魔女」。肉身某处被封印、行动受限，意识的一部分现寄于克莱尔，克莱尔能以「幽灵」与她交流。危机时借力，却常魔力告罄。",
    },
    {
        "id": "akane",
        "file": "西野茜.jpg",
        "age": "20 岁",
        "quote": "「回想以前的事…………有点怪呢」",
        "bio": "影野实高中时的同学。西野财阀之女，也曾当演员。拥有罕见魔力，被奉为「救世主」，本人却并不乐意。曾多次被影野所救，对「时髦暴汉杀手」的正体似乎已有所察觉……？",
    },
    {
        "id": "minoru",
        "file": "影野实.jpg",
        "age": "17 岁",
        "quote": "「早上好，西村同学」",
        "bio": "希德的前世。高中故意演成不起眼的平凡学生，成绩维持中下。空闲大半用来修行，却少有展示成果的机会，于是夜夜猎杀暴汉与暴走族。书包里常藏着撬棍。",
        "new": {
            "group": "日本",
            "name_zh": "影野实",
            "name_jp": "影野 実",
            "affiliation": "樱坂高中 · 希德前世",
            "birthday": None,
            "race": "人类",
            "cv": "山下诚一郎",
            "likes": None,
            "dislikes": None,
            "alias": ["Minoru Kageno", "影野ミノル", "时髦暴汉杀手"],
            "bio_zh": "希德的前世，高中里扮演不起眼学生，夜里以「时髦暴汉杀手」活动。",
            "relationships": [{"label": "转生后", "people": ["shadow"]}, {"label": "同学", "people": ["akane"]}],
            "search_terms": ["Minoru", "影野", "ミノル"],
        },
    },
    {
        "id": "nazono",
        "file": "纳佐诺.webp",
        "age": "25 岁",
        "quote": "「咕，旧伤在痛」",
        "bio": "表面是周游世界的流浪精灵，自称九千年暗杀剑法的末裔，一族遭迪亚波罗斯教团灭门后为复仇旅行……这是「设定」。正体是希德·卡盖诺：察觉「事件」将至，趁魔剑士学园春假潜入精灵国，想掺和王位继承战，于是联络候选人拉拉诺娅，现任其骑士兼师傅。",
        "new": {
            "group": "七影与暗影",
            "name_zh": "纳佐诺・塞涅",
            "name_jp": "ナゾノ・セーネン",
            "affiliation": "希德在精灵国继承战中的身份",
            "birthday": None,
            "race": "精灵（伪装）",
            "cv": None,
            "likes": None,
            "dislikes": None,
            "alias": ["Nazono Seinen", "纳佐诺", "谜之青年"],
            "bio_zh": "希德为参与精灵国王位继承战而使用的化名，现任拉拉诺娅的骑士兼师傅。",
            "field_note": "希德各化名在动画等多请不同声优（如吉米那、约翰·史密斯），纳佐诺尚未见公开配音，声优栏暂空。",
            "relationships": [
                {"label": "本体", "people": ["shadow"]},
                {"label": "弟子／候选人", "people": ["lalanoa"]},
            ],
            "search_terms": ["ナゾノ", "Nazono", "セーネン"],
        },
    },
    {
        "id": "alfred",
        "file": "阿尔弗雷德.webp",
        "age": "24 岁",
        "quote": "「这样就够了。不过是余兴」",
        "bio": "出身履历一切不明的精灵美青年魔剑士。王位继承战中，三越商会为支援「远之清流的樱」而派去的骑士。正体是潜入精灵国、阻止迪亚波罗斯教团阴谋的阿尔法。暗影花园成立前，阿尔法名为「远之清流的桔梗」，与樱同属「远之清流」一族，为各自目的而合作。",
        "new": {
            "group": "七影与暗影",
            "name_zh": "阿尔弗雷德",
            "name_jp": "陰の庭のアルフレッド",
            "affiliation": "阿尔法在精灵国继承战中的男装身份",
            "birthday": None,
            "race": "精灵",
            "cv": "濑户麻沙美",
            "likes": None,
            "dislikes": None,
            "alias": ["Alfred", "阴之庭的阿尔弗雷德", "Kagenoniwano Alfred"],
            "bio_zh": "阿尔法潜入精灵国时的男装骑士身份，受三越商会派遣支援樱。",
            "relationships": [
                {"label": "本体", "people": ["alpha"]},
                {"label": "支援对象", "people": ["sakura"]},
            ],
            "search_terms": ["アルフレード", "Alfred", "阴之庭"],
        },
    },
    {
        "id": "sakura",
        "file": "樱.webp",
        "age": "13 岁",
        "quote": "「拉拉诺娅若有万一，我绝不会原谅你」",
        "bio": "精灵王族。由自现王家分裂、一度从公众视野消失的另一王族推为王位继承战代表。有三越商会后盾，被视为继承战最有力候选人之一。幼时在王宫与拉拉诺娅相处，视其为妹妹；却因无意识的「从上往下看」态度，在受周围迫害的拉拉诺娅心中留下隔阂。",
        "new": {
            "group": "王国与学园",
            "name_zh": "樱",
            "name_jp": "遠き清流のサクラ",
            "affiliation": "精灵王族 · 远之清流",
            "birthday": None,
            "race": "精灵",
            "cv": None,
            "likes": None,
            "dislikes": None,
            "alias": ["远之清流的樱", "Sakura", "Tokiseiryuno Sakura"],
            "bio_zh": "精灵王族，王位继承战候选人，有三越商会支援。",
            "relationships": [
                {"label": "骑士（阿尔法）", "people": ["alfred", "alpha"]},
                {"label": "幼时玩伴", "people": ["lalanoa"]},
            ],
            "search_terms": ["サクラ", "远之清流", "Sakura"],
        },
    },
    {
        "id": "lalanoa",
        "file": "拉拉诺娅.webp",
        "age": "12 岁",
        "quote": "「请收我为徒！」",
        "bio": "精灵王族。已故精灵王阿诺里昂与「阳之泉的爱诺娅」之女。母亲曾居人类国度，拉拉诺娅因黑发——王族本不应有——被蔑为「混血」。视力异常出色，观察「纳佐诺」的动作后作为魔剑士急速成长。参加继承战主要为了报复曾鄙视母亲的人。",
        "new": {
            "group": "王国与学园",
            "name_zh": "拉拉诺娅",
            "name_jp": "陽の泉のララノア",
            "affiliation": "精灵王族 · 阳之泉",
            "birthday": None,
            "race": "精灵",
            "cv": None,
            "likes": None,
            "dislikes": None,
            "alias": ["阳之泉的拉拉诺娅", "Lalanoa", "Laranore", "Hinoizumino Lalanoa"],
            "bio_zh": "精灵王族继承战候选人，纳佐诺的弟子，因黑发遭王族歧视。",
            "relationships": [
                {"label": "师傅／骑士", "people": ["nazono", "shadow"]},
                {"label": "幼时玩伴", "people": ["sakura"]},
            ],
            "search_terms": ["ララノア", "阳之泉", "Lalanoa"],
        },
    },
    {
        "id": "omega",
        "file": "欧米伽.jpg",
        "age": "24 岁",
        "quote": "「您还记得我，不胜荣幸。我是欧米伽」",
        "bio": "金银异色瞳的美丽半精灵。安静的特工型，却会因无聊笑话立刻笑出来，这点令她烦恼。作为暗影花园 Numbers，与凯一同每日努力。",
    },
    {
        "id": "kai",
        "file": "凯.jpg",
        "age": "23 岁",
        "quote": "「让您久等了。伏特加马天尼」",
        "bio": "金发短发的男装丽人。认真刻板，却意外害羞、容易脸红。作为暗影花园 Numbers，与欧米伽一同每日努力。",
    },
    {
        "id": "kanade",
        "file": "奏.jpg",
        "age": "16 岁",
        "quote": "「待在阿蕾克西娅身边就没事……万不得已就拿她当盾……」",
        "bio": "与希德同学年、不同班。成绩普通，黑发黑瞳。表面文静实则厚脸皮，外表平凡实则地味可爱。对上位者谦卑，对下位者自然轻视——这就是她的活法。",
        "new": {
            "group": "王国与学园",
            "name_zh": "奏",
            "name_jp": "カナデ",
            "affiliation": "米德加尔魔剑士学园",
            "birthday": None,
            "race": "人类",
            "cv": None,
            "likes": None,
            "dislikes": None,
            "alias": ["Kanade"],
            "bio_zh": "与希德同学年的学园生，表面文静、实际势利的地味可爱少女。",
            "relationships": [{"label": "靠近对象", "people": ["alexiamid"]}],
            "search_terms": ["カナデ", "Kanade"],
        },
    },
    {
        "id": "christina",
        "file": "克里斯蒂娜.jpg",
        "age": "16 岁",
        "quote": "「太荒唐了……只会看夜剑脸色的父亲，与毫无力量的我自己……」",
        "bio": "希德的同班同学、侯爵令嬢。红发美少女，是在恐怖袭击中爆死的铃木·霍普的远亲。认真温柔，有时认真过头看不见周围。私下憧憬暗影的强大与处世方式。",
        "new": {
            "group": "王国与学园",
            "name_zh": "克里斯蒂娜·霍普",
            "name_jp": "クリスティーナ・ホープ",
            "affiliation": "米德加尔魔剑士学园 · 侯爵令嬢",
            "birthday": None,
            "race": "人类",
            "cv": None,
            "likes": None,
            "dislikes": None,
            "alias": ["Christina Hope", "克里斯蒂娜"],
            "bio_zh": "希德的同班同学、侯爵令嬢，暗中憧憬暗影。",
            "relationships": [{"label": "远亲（化名）", "people": ["shadow"], "note": "铃木·霍普"}],
            "search_terms": ["クリスティーナ", "Christina", "Hope", "霍普"],
        },
    },
    {
        "id": "nina",
        "file": "妮娜.jpg",
        "age": "18 岁",
        "quote": "「真是的，尽是吃亏的差事」",
        "bio": "克莱尔的挚友，魔剑士学园三年级。自称「ボク」。个子小身材却好，穿着突显曲线。心肠软，常请希德在食堂吃饭；别人拜托的事几乎照做——潜入禁书库偷禁书、代写作业、制作小抄都干过。实际是泽塔的直属部下，任务是监视克莱尔；并非暗影花园成员，独自行动。左胸有神秘大伤疤。",
        "new": {
            "group": "王国与学园",
            "name_zh": "妮娜·加尔多特尔",
            "name_jp": "ニーナ・ギャルドッテル",
            "affiliation": "米德加尔魔剑士学园 · 三年级／泽塔部下",
            "birthday": None,
            "race": "人类",
            "cv": None,
            "likes": None,
            "dislikes": None,
            "alias": ["Nina", "妮娜", "Nina Gjoldottel"],
            "bio_zh": "克莱尔的挚友，实为泽塔部下，负责监视克莱尔。手游《七影列传》第五部第 3 章（第 57 章）有登场。",
            "field_note": "曾检索手游官网角色页、App Store 卡司表、社区生日声优表与七影列传相关公开说明，均未找到可核对的声优；Namuwiki 写「日川花」但无此人公开履历与出处，暂不收录。",
            "relationships": [
                {"label": "直属上司", "people": ["zeta"]},
                {"label": "监视对象／朋友", "people": ["clare"]},
            ],
            "search_terms": ["ニーナ", "Nina", "ギャルドッテル", "加尔多特尔"],
        },
    },
    {
        "id": "victoria",
        "file": "维多利亚（559）.jpg",
        "age": "18 岁",
        "quote": "「不配追随那一位的人，一律排除」",
        "bio": "暗影花园 559 号。曾因凭依濒死，被暗影所救后对其异常崇拜。实力获七阴另眼相看，被寄予干部候补期望，也有人因其狂信而视为危险。出身多谜，据说曾被称作「圣女」。",
    },
    {
        "id": "664",
        "file": "664、665.jpg",
        "shared_art": True,
        "age": "18 岁",
        "quote": "「禁止独断，知道吗？」",
        "bio": "暗影花园新人，与萝兹同队。担任分队长，一本正经但本性温柔。经验尚浅，教官评价很高，被寄予将来期望。",
    },
    {
        "id": "665",
        "file": "664、665.jpg",
        "shared_art": True,
        "age": "17 岁",
        "quote": "「早啊～ 666 号酱」",
        "bio": "暗影花园新人，与萝兹同队。性格悠闲，擅长支援。经验尚浅，教官评价很高，被寄予将来期望。",
    },
]


def art_paths(card_id: str) -> dict:
    stem = card_id
    return {
        "ln_art": "%s/%s-art.png" % (LN_ASSET, stem),
        "ln_icon": "%s/%s-icon.png" % (LN_ASSET, stem),
        "ln_card": "%s/%s" % (LN_DIR, next(c["file"] for c in LN_CARDS if c["id"] == card_id)),
    }


def ensure_source(profile: dict) -> None:
    sources = profile.setdefault("sources", [])
    if not any(s.get("label") == LN_SOURCE["label"] for s in sources):
        sources.append(dict(LN_SOURCE))


def upsert_age(profile: dict, age: str, label: str) -> None:
    if not age or age in ("??", "未公开"):
        value = "未公开" if age in ("??", None, "") else age
    else:
        value = age if age.endswith("岁") or age.endswith(" 岁") else age + " 岁"
        value = value.replace("岁", " 岁").replace("  岁", " 岁")
    records = profile.setdefault("age_records", [])
    for rec in records:
        if rec.get("label") == label:
            rec["value"] = value
            rec["type"] = "轻小说设定卡 · 转录"
            return
    records.append(
        {
            "value": value,
            "label": label,
            "type": "轻小说设定卡 · 转录",
            "note": "人物介绍页资料栏年龄。",
            "url": LN_DIR + "/",
            "link_label": "轻小说设定卡 ↗",
        }
    )
    # refresh age_summary if only pending/empty
    summary = profile.get("age_summary")
    if not summary or summary in ("待查", "未公开"):
        profile["age_summary"] = value.replace(" 岁", "")
    elif value.replace(" 岁", "") not in summary and value not in ("未公开",):
        # append LN age if distinct
        short = value.replace(" 岁", "")
        if short not in summary:
            profile["age_summary"] = summary + "／" + short + "（轻小说卡）"


def merge_existing(profile: dict, card: dict) -> None:
    ensure_source(profile)
    paths = art_paths(card["id"])
    ln_entry = {
        "text": card["bio"],
        "quote": card.get("quote"),
        "age": card.get("age"),
        "sources": [dict(LN_SOURCE)],
    }
    bios = profile.setdefault("ln_bios", [])
    # replace prior LN bio from same source
    bios[:] = [b for b in bios if not any(s.get("label") == LN_SOURCE["label"] for s in b.get("sources", []))]
    bios.append(ln_entry)
    if card.get("quote") and not profile.get("quote_zh"):
        profile["quote_zh"] = card["quote"]
    elif card.get("quote"):
        profile["ln_quote_zh"] = card["quote"]
    upsert_age(profile, card.get("age", ""), "轻小说人物设定卡")
    # always keep path to original LN setting card; cutouts only when no官网立绘
    profile["ln_card"] = paths["ln_card"]
    art = str(profile.get("art") or "")
    has_official = art.startswith("assets/mog/") or art.startswith("assets/anime/")
    if has_official:
        profile.pop("ln_art", None)
        profile.pop("ln_icon", None)
    else:
        profile["ln_art"] = paths["ln_art"]
        profile["ln_icon"] = paths["ln_icon"]
        if not art:
            profile["art"] = paths["ln_art"]
            profile["icon"] = paths["ln_icon"]
            profile["art_source"] = LN_DIR + "/"
            profile["art_url"] = paths["ln_card"]


def make_new(card: dict) -> dict:
    base = dict(card["new"])
    base["id"] = card["id"]
    base["age_records"] = []
    base["age_summary"] = (card.get("age") or "待查").replace("岁", "").strip() or "待查"
    if base["age_summary"] == "??":
        base["age_summary"] = "未公开"
    base["sources"] = [dict(LN_SOURCE)]
    base["anime_bios"] = []
    merge_existing(base, card)
    if not base.get("bio_zh"):
        base["bio_zh"] = card["bio"]
    return base


def sync_html(data: dict) -> None:
    html = HTML_PATH.read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    pattern = r'(<script id="profiles-data" type="application/json">)(.*?)(</script>)'
    new_html, n = re.subn(pattern, r"\1" + payload.replace("\\", "\\\\") + r"\3", html, count=1, flags=re.S)
    if n != 1:
        raise SystemExit("failed to sync embedded profiles-data in HTML")
    # re.subn with replace of backslashes is wrong for JSON — write manually
    start = html.index('<script id="profiles-data" type="application/json">')
    start += len('<script id="profiles-data" type="application/json">')
    end = html.index("</script>", start)
    HTML_PATH.write_text(html[:start] + payload + html[end:], encoding="utf-8")


def patch_html_ui() -> None:
    """Add light-novel bio section next to anime bios."""
    html = HTML_PATH.read_text(encoding="utf-8")
    if 'id="ln-section"' not in html:
        html = html.replace(
            """        <section id="anime-section" hidden aria-labelledby="anime-title">
          <h3 class="sources-title" id="anime-title">动画官网介绍</h3>
          <div id="anime-bios" class="anime-bios"></div>
        </section>""",
            """        <section id="anime-section" hidden aria-labelledby="anime-title">
          <h3 class="sources-title" id="anime-title">动画官网介绍</h3>
          <div id="anime-bios" class="anime-bios"></div>
        </section>
        <section id="ln-section" hidden aria-labelledby="ln-title">
          <h3 class="sources-title" id="ln-title">轻小说设定卡介绍</h3>
          <div id="ln-bios" class="anime-bios"></div>
        </section>""",
        )
    # patch show() rendering
    if "ln_bios" not in html or "ln-section" not in html.split("function show")[1][:2500]:
        old = """  const existingBio = [profile.bio_zh, profile.bio_extra_zh].filter(Boolean).join(' ');
  const animeBios = profile.anime_bios || [];
  $('bio').textContent = existingBio || animeBios[0]?.text || '';
  $('bio-source').hidden = !animeBios.length;
  $('bio-source').textContent = existingBio ? '原档案介绍' : animeBios[0]?.sources.map(source => source.label).join(' · ') || '';
  $('anime-section').hidden = existingBio ? !animeBios.length : animeBios.length < 2;
  $('anime-bios').replaceChildren();
  for (const version of existingBio ? animeBios : animeBios.slice(1)) {
    const entry = node('article');
    const sources = node('div', null, 'sources');
    sources.append(...version.sources.map(source => link(source.url, source.label + ' ↗')));
    entry.append(sources, node('p', version.text));
    $('anime-bios').append(entry);
  }
  $('quote').textContent = profile.quote_zh || '';
  $('quote').hidden = !profile.quote_zh;"""
        new = """  const existingBio = [profile.bio_zh, profile.bio_extra_zh].filter(Boolean).join(' ');
  const animeBios = profile.anime_bios || [];
  const lnBios = profile.ln_bios || [];
  $('bio').textContent = existingBio || animeBios[0]?.text || lnBios[0]?.text || '';
  $('bio-source').hidden = !(animeBios.length || lnBios.length || existingBio);
  $('bio-source').textContent = existingBio ? '原档案介绍' : (animeBios[0] || lnBios[0])?.sources?.map(source => source.label).join(' · ') || '';
  $('anime-section').hidden = existingBio ? !animeBios.length : animeBios.length < 2;
  $('anime-bios').replaceChildren();
  for (const version of existingBio ? animeBios : animeBios.slice(1)) {
    const entry = node('article');
    const sources = node('div', null, 'sources');
    sources.append(...version.sources.map(source => link(source.url, source.label + ' ↗')));
    entry.append(sources, node('p', version.text));
    $('anime-bios').append(entry);
  }
  $('ln-section').hidden = !lnBios.length;
  $('ln-bios').replaceChildren();
  for (const version of lnBios) {
    const entry = node('article');
    const sources = node('div', null, 'sources');
    sources.append(...version.sources.map(source => link(source.url, source.label + ' ↗')));
    if (version.quote) entry.append(node('p', version.quote, 'quote'));
    if (version.age) entry.append(node('p', '设定卡年龄：' + version.age, 'stat-source'));
    entry.append(sources, node('p', version.text));
    $('ln-bios').append(entry);
  }
  $('quote').textContent = profile.quote_zh || profile.ln_quote_zh || lnBios[0]?.quote || '';
  $('quote').hidden = !$('quote').textContent;"""
        if old not in html:
            raise SystemExit("HTML show() block not found for LN patch")
        html = html.replace(old, new)
    # art toggle: allow ln art when present and no mog art preference change — keep simple: art-source label
    method = """<details class="method"><summary>资料口径</summary><p>动画介绍为中文转述，相同版本合列出处。好恶以官网等来源为准；意思相同、措辞略异的条目已合并为一条。立绘和头像优先使用手游官网素材。</p>"""
    method_new = """<details class="method"><summary>资料口径</summary><p>动画介绍为中文转述，相同版本合列出处。好恶以官网等来源为准；意思相同、措辞略异的条目已合并为一条。立绘和头像优先使用手游官网素材。轻小说人物设定卡的介绍与年龄单独列出。</p>"""
    if "轻小说人物设定卡的介绍与年龄单独列出" not in html:
        html = html.replace(method, method_new)
    HTML_PATH.write_text(html, encoding="utf-8")


def link_disguises(by_id: dict) -> None:
    shadow = by_id.get("shadow")
    if shadow:
        rels = shadow.setdefault("relationships", [])
        people_sets = {(r.get("label"), tuple(r.get("people") or [])) for r in rels}
        for label, pid in [("其他身份", "nazono"), ("前世", "minoru")]:
            key = (label, (pid,))
            if key not in people_sets:
                # try merge into existing 其他身份
                if label == "其他身份":
                    found = next((r for r in rels if r.get("label") == "其他身份"), None)
                    if found and pid not in found["people"]:
                        found["people"].append(pid)
                        continue
                rels.append({"label": label, "people": [pid]})
        if "纳佐诺" not in (shadow.get("public_name") or ""):
            pass  # already listed
    alpha = by_id.get("alpha")
    if alpha:
        rels = alpha.setdefault("relationships", [])
        found = next((r for r in rels if r.get("label") == "其他身份"), None)
        if found:
            if "alfred" not in found["people"]:
                found["people"].append("alfred")
        else:
            rels.append({"label": "其他身份", "people": ["alfred"]})
    zeta = by_id.get("zeta")
    if zeta and "nina" in by_id:
        rels = zeta.setdefault("relationships", [])
        if not any("nina" in (r.get("people") or []) for r in rels):
            rels.append({"label": "直属部下（非花园）", "people": ["nina"], "note": "监视克莱尔"})
    clare = by_id.get("clare")
    if clare and "nina" in by_id:
        rels = clare.setdefault("relationships", [])
        if not any("nina" in (r.get("people") or []) for r in rels):
            rels.append({"label": "挚友", "people": ["nina"]})
    akane = by_id.get("akane")
    if akane:
        if not akane.get("bio_zh"):
            akane["bio_zh"] = "影野实高中同学，西野财阀之女，曾被奉为救世主。"
        if not akane.get("age_summary") or akane.get("age_summary") == "待查":
            pass
        rels = akane.setdefault("relationships", [])
        if not any("minoru" in (r.get("people") or []) for r in rels):
            rels.append({"label": "同学", "people": ["minoru", "shadow"]})


def main() -> None:
    data = json.loads(PROFILES_PATH.read_text(encoding="utf-8"))
    by_id = {p["id"]: p for p in data["profiles"]}
    added = []
    updated = []
    for card in LN_CARDS:
        pid = card["id"]
        if pid in by_id:
            merge_existing(by_id[pid], card)
            updated.append(pid)
        else:
            if "new" not in card:
                raise SystemExit("missing new profile for " + pid)
            profile = make_new(card)
            data["profiles"].append(profile)
            by_id[pid] = profile
            added.append(pid)
    link_disguises(by_id)
    note = data.get("source_note", "")
    if "轻小说人物设定卡" not in note:
        data["source_note"] = note + " 轻小说人物设定卡介绍与年龄单独收录于 ln_bios。"
    PROFILES_PATH.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    patch_html_ui()
    sync_html(data)
    print("updated:", ", ".join(updated))
    print("added:", ", ".join(added) if added else "(none)")


if __name__ == "__main__":
    main()
