# -*- coding: utf-8 -*-
"""Build restored Excel + visual timeline HTML from DrZhou1996 timeline."""
from __future__ import annotations

import json
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

ROOT = Path(__file__).resolve().parent
BIRTHDAY_JSON = Path(__file__).resolve().parents[1] / "可视化" / "影实时间整理.json"

# event line substring → birthday table name (影实时间整理.json)
BIRTH_EVENT_MAP = [
    ("拉姆达出生", "拉姆达"),
    ("爱丽丝·米德加尔出生", "爱丽丝"),
    ("伊奥塔出生", "伊奥塔"),
    ("纽（妮可莱塔·马尔克斯）出生", "纽"),
    ("伽马出生", "伽马"),
    ("伊普西龙出生", "伊普西龙"),
    ("泽塔（莉莉姆）出生", "泽塔"),
    ("伊塔出生", "伊塔"),
    ("克莱尔出生", "姐姐"),
    ("萝兹（666）出生", "萝兹（666）"),
    ("雪莉·巴奈特出生", "雪莉"),
    ("希德·卡盖诺出生", "暗影"),
    ("影野实转生为希德·卡盖诺", "暗影"),
    ("阿尔法出生", "阿尔法/奥莉薇"),
    ("贝塔出生", "贝塔"),
    ("德尔塔（萨拉）出生", "德尔塔"),
    ("阿蕾克西娅出生", "二公主"),
]


def load_birthdays():
    data = json.loads(BIRTHDAY_JSON.read_text(encoding="utf-8"))
    by_name = {}
    for b in data.get("birthdays") or []:
        if b.get("source") != "影实":
            continue
        by_name[b["name"]] = {
            "month": int(b["month"]),
            "day": int(b["day"]),
            "name": b["name"],
            "md": "{}/{}".format(int(b["month"]), int(b["day"])),
        }
    return by_name


def birthday_for_line(line, birthdays):
    for needle, bname in BIRTH_EVENT_MAP:
        if needle in line:
            return birthdays.get(bname)
    return None


def annotate_line(line, birthdays):
    b = birthday_for_line(line, birthdays)
    if not b:
        return line, None
    # avoid double-annotating
    if "（{}/".format(b["month"]) in line or "（{}".format(b["md"]) in line:
        return line, b
    return "{}（生日 {}）".format(line, b["md"]), b


# Each row mirrors the original sheet: time + 5 event columns (newlines inside cell).
# Columns: 国家/社会事件 | 人物事件 | 暗影庭院 | 迪亚波罗斯教团 | 其他
ROWS = [
    {
        "time": "1000-10 BC",
        "era": "远古",
        "nation": "\n".join([
            "三英雄奥莉薇、莉莉、芙蕾雅击败并封印魔人迪亚波罗斯。奥罗拉与此事相关",
            "学术都市「拉瓦加斯」建立",
            "红月之夜惨剧",
            "贝卡达帝国被奥里亚那王国一夜反杀",
            "亚历山德里亚灭亡",
            "奥里亚那王国与米德加尔王国结盟",
        ]),
        "person": "\n".join([
            "伊丽莎白建立「安息之地」",
            "洛德·拉瓦加斯成为首任学院长",
        ]),
        "garden": "",
        "cult": "\n".join([
            "教团进行「迪亚波罗斯细胞」适应者的人体实验",
            "教团研制出强化肉体成为「觉醒者」的药物",
            "拉瓦加斯被教团招揽为圆桌骑士第11席",
            "拉瓦加斯研制出「迪亚波罗斯精华」不完全版",
            "拉瓦加斯捕获第十二魔界之主「尼德霍格」",
            "拉瓦加斯因对教团未来发展方向失望而离开",
            "尼尔森继任圆桌第十一席，但无力进一步改良「迪亚波罗斯精华」",
            "教团在主要城市修建「恶魔凭依者」中转站",
            "芬里尔控制米德加尔王国",
            "教团控制奥里亚那王国",
            "圣堂武士借「异端审判」秘密虐杀「恶魔凭依者」，并与教团争夺凭依者",
            "司书长被芬里尔重伤，受要挟后被迫加入教团",
        ]),
        "other": "\n".join([
            "雾之龙摧毁亚历山德里亚",
            "克里姆森设计诱使伊丽莎白暴走",
            "伊丽莎白悔恨自尽",
            "「漆黑蔷薇」横扫贝卡达帝国十万大军，随后肆虐奥里亚那",
        ]),
    },
    {
        "time": "BC 8",
        "era": "BC",
        "nation": "",
        "person": "拉姆达出生",
        "garden": "",
        "cult": "",
        "other": "",
    },
    {
        "time": "BC 5",
        "era": "BC",
        "nation": "",
        "person": "\n".join(
            [
                # 同岁档按生日月日排序
                # 手游资料卡年龄 20（以 CC 15 口径反推：15+5=20，同拉姆达/纽推算）
                "伊奥塔出生",  # 4/18
                "爱丽丝·米德加尔出生",  # 9/5
            ]
        ),
        "garden": "",
        "cult": "",
        "other": "",
    },
    {
        "time": "BC 3",
        "era": "BC",
        "nation": "",
        "person": "纽（妮可莱塔·马尔克斯）出生",
        "garden": "",
        "cult": "",
        "other": "",
    },
    {
        "time": "BC 2",
        "era": "BC",
        "nation": "",
        "person": "\n".join(
            [
                # 同岁档按生日月日排序
                "伊普西龙出生",  # 2/2
                "泽塔（莉莉姆）出生",  # 2/22
                "伽马出生",  # 5/20
                "克莱尔出生",  # 6/2
                "萝兹（666）出生",  # 8/7
                "伊塔出生",  # 11/10
            ]
        ),
        "garden": "",
        "cult": "奥里亚那国王拒绝将萝兹交给教团",
        "other": "",
    },
    {
        "time": "BC 1",
        "era": "BC",
        "nation": "",
        "person": "雪莉·巴奈特出生",
        "garden": "",
        "cult": "",
        "other": "",
    },
    {
        "time": "CC 1",
        "era": "CC早期",
        "nation": "",
        "person": "\n".join(
            [
                # 同岁档按生日月日排序
                "希德·卡盖诺出生",  # 1/10
                "阿蕾克西娅出生",  # 4/6
                "德尔塔（萨拉）出生",  # 4/29
                "阿尔法出生",  # 7/23
                "贝塔出生",  # 10/27
            ]
        ),
        "garden": "影野实转生为希德·卡盖诺",
        "cult": "",
        "other": "",
    },
    {
        "time": "CC 3",
        "era": "CC早期",
        "nation": "",
        "person": "露娜商会会长孙女患上「恶魔凭依」，被圣教「保护」",
        "garden": "",
        "cult": "教会和其他商会将露娜商会会长全家迫害致死",
        "other": "露娜商会某位女员工假扮会长接手商会并坚持经营",
    },
    {
        "time": "CC 6",
        "era": "CC早期",
        "nation": "",
        "person": "克莱尔与希德讨伐盗贼团",
        "garden": "",
        "cult": "",
        "other": "",
    },
    {
        "time": "CC 7-9",
        "era": "CC早期",
        "nation": "月丹与雪姬的部落被屠灭",
        "person": "\n".join(
            [
                "萝兹随父出访期间遭绑架",
                "月丹杀害雪姬之母，重伤雪姬",
                "雪姬沦为娼妓，将自己卖入无法都市",
            ]
        ),
        "garden": "希德修行途中分别救下萝兹、雪姬",
        "cult": "教团拉拢并教唆月丹作乱",
        "other": "",
    },
    {
        "time": "CC 10",
        "era": "暗影庭院成立",
        "nation": "金豹族惨遭灭族",
        "person": "\n".join(
            [
                "阿尔法患上「恶魔凭依」，被国家驱逐，后被奴隶商人捕获",
                "贝塔患上「恶魔凭依」，被国家通缉",
                "伽马患上「恶魔凭依」，被国家流放",
                "德尔塔（萨拉）患上「恶魔凭依」，被族群驱逐",
                "伊普西龙患上「恶魔凭依」，被国家流放",
                "莉莉姆患上「恶魔凭依」，惨遭圣教灭门",
                "伊塔患上「恶魔凭依」",
            ]
        ),
        "garden": "\n".join(
            [
                "暗影成功治愈恶魔凭依者，揭露迪亚波罗斯教团真相",
                "暗影庭院成立",
                "暗影与阿尔法救治并收留恶魔凭依者，暗影向女孩们传授「护身术」",
                "暗影以 I AM ATOMIC·仿版救下莉莉姆（泽塔）",
                "七影聚首",
            ]
        ),
        "cult": "圣教祭司佩斯特将金豹族屠殆尽",
        "other": "",
    },
    {
        "time": "CC 12",
        "era": "暗影庭院成立",
        "nation": "领民控诉卡盖诺家族治理盗贼不力，被王国警告",
        "person": "克莱尔出现身体不适症状，后逐渐康复",
        "garden": "暗影剿灭代官及其雇佣的盗贼团",
        "cult": "教团授意卡盖诺爵领代官推翻卡盖诺家族",
        "other": "希德治愈克莱尔的「恶魔凭依」",
    },
    {
        "time": "CC 13",
        "era": "三越与早期行动",
        "nation": "\n".join([
            "克莱尔绑架案",
            "露娜商会推出「鲔当劳」",
            "露娜商会改组为三越商会",
        ]),
        "person": "\n".join([
            "克莱尔前往米德加尔王都学园就读",
            "拉姆达患上「恶魔凭依」",
            "钢琴家西隆出道",
            "作家夏目·卡夫卡出道",
            "马尔克斯家族宣称妮可莱塔去世并为其举办葬礼",
        ]),
        "garden": "\n".join([
            "暗影击杀奥尔巴，救出克莱尔",
            "七影启程",
            "拉姆达加入暗影庭院",
            "暗影击败雾之龙，与之签订盟约",
            "暗影庭院在古都亚历山德里亚建立总部",
            "暗影庭院袭击林德布尔姆的教团地下中转站，并首度与圣堂武士交锋",
            "贝塔和伊普西龙破坏菊港遗迹，盗走圣教密文石板",
            "泽塔侦知圣堂武士「异端审判」的残酷行径",
            "暗影庭院荒村激战圣女维多利亚及其麾下圣堂武士，反被暗影庭院击溃",
            "七影解救人类「恶魔凭依者」妮可莱塔",
            "妮可莱塔成为第一位加入暗影庭院的人类成员（93号；不算暗影）",
            "暗影以 RISING ATOMIC 击杀圆桌第十席谢尔盖",
        ]),
        "cult": "\n".join([
            "奥尔巴绑架克莱尔",
            "圣堂武士将暗影庭院视为「异端」",
            "教团、圣堂武士同时对妮可莱塔展开争夺",
            "维多利亚任务失败，只身逃回圣教",
        ]),
        "other": "\n".join([
            "露娜女士（伪）将商会股份和土地全权转让给伽马",
            "「平平无奇商会网」对三越商会及伽马本人发动多次袭击",
        ]),
    },
    {
        "time": "CC 14",
        "era": "学园前期",
        "nation": "",
        "person": "\n".join([
            "萝兹前往米德加尔留学",
        ]),
        "garden": "暗影治愈维多利亚，维多利亚加入暗影庭院",
        "cult": "",
        "other": "绯红骑士团覆灭",
    },
    {
        "time": "CC 14–CC 15",
        "era": "学园前期",
        "nation": "",
        "person": "",
        "garden": "93号获得阿尔法肯定，称号晋升为「纽」",
        "cult": "",
        "other": "",
    },
    {
        "time": "CC 15",
        "era": "学园前期",
        "nation": "\n".join([
            "阿蕾克西娅绑架案",
            "米德加尔王都大规模袭击事件",
            "三越商会商业版图扩张",
            "「暗影庭院人魔」事件",
            "第一次学园恐怖袭击事件",
            "米德加尔王国通缉暗影庭院",
            "圣城林德布尔姆举办「女神的考验」",
            "林德布尔姆发生水灾",
            "三越商会着手开发贝卡达帝国边境城市马多里",
        ]),
        "person": "\n".join([
            "希德前往米德加尔学园就读",
            "希德被捕入狱，后被释放",
            "爱丽丝成立「绯红骑士团」",
            "希德因挺身保护萝兹而受伤；副学园长鲁斯兰被害",
            "雪莉前往拉瓦加斯留学",
            "安内罗塞击败召出的古代战士",
            "萝兹刺伤未婚夫都艾姆后潜逃",
        ]),
        "garden": "\n".join([
            "暗影庭院对王都芬里尔派多处据点发动大规模袭击",
            "暗影击杀杰诺·古力菲，摧毁王都地下研究设施",
            "暗影击杀鲁斯兰；暗影庭院尽数击杀教团成员并回收古遗物",
            "暗影召唤出奥罗拉并将其击败；暗影庭院调查圣域",
            "暗影炸毁圣域，击杀尼尔森；解放迪亚波罗斯左臂",
            "泽塔与伊塔探索拉瓦加斯研究所遗址",
            "暗影击杀尼德霍格，摧毁拉瓦加斯研究所遗址",
        ]),
        "cult": "\n".join([
            "杰诺·古力菲绑架阿蕾克西娅",
            "芬里尔派在王都的活动被迫停摆",
            "鲁斯兰策划夺取「强欲之眼」，发动恐怖袭击并栽赃于暗影庭院",
            "教团「迪亚波罗斯精华」产量持续下降",
            "奥里亚那国王被都艾姆下毒，沦为傀儡",
        ]),
        "other": "三越商会在马多里发现石油",
    },
    {
        "time": "CC 15 · 武心祭",
        "era": "CC15",
        "nation": "\n".join(
            [
                "米德加尔举办武心祭",
                "魔人暗影闹王都",
            ]
        ),
        "person": "\n".join(
            [
                "黑马吉米那・塞涅连胜安内罗塞、爱丽丝",
                "武神贝阿朵莉克斯现身王都",
                "萝兹出现「恶魔凭依」症状，被暗影治愈",
                "萝兹弑父",
                "克莱尔获得该届武心祭优胜",
                "萝兹加入暗影庭院",
            ]
        ),
        "garden": "\n".join(
            [
                "暗影现身助萝兹逃走",
                "暗影碾压式击败贝阿朵莉克斯与爱丽丝，威震米德加尔",
            ]
        ),
        "cult": "\n".join(
            [
                "都艾姆阴谋借萝兹之父杀害米德加尔国王以引发两国战争",
                "都艾姆引发两国战争的企图破灭，仓皇逃回奥里亚那",
            ]
        ),
        "other": "\n".join(
            [
                "米德加尔疯狂搜捕暗影，无暇干预奥里亚那王国政变",
                "三越商会入股学园修缮工程",
            ]
        ),
    },
    {
        "time": "CC 15 · 红月之夜再临（秋）",
        "era": "CC15",
        "nation": "红月之夜再临",
        "person": "\n".join(
            [
                "克莱尔、希德随魔剑士协会讨伐嗜血女王",
                "梅莉和克莱尔通过新挖的地道潜入红塔",
                "克莱尔右手出现魔法阵图案",
            ]
        ),
        "garden": "\n".join(
            [
                "暗影击杀克里姆森",
                "暗影拿走深红高塔的金币；与伊丽莎白对战时丢失一部分。这些金币其实是辛莫拉的",
                "暗影治愈伊丽莎白的嗜血暴走",
                "贝塔成功采集吸血鬼始祖之血",
            ]
        ),
        "cult": "",
        "other": "奥罗拉附体于克莱尔，助众人脱险",
    },
    {
        "time": "CC 15 · 假钞篇（冬）",
        "era": "CC15",
        "nation": "\n".join(
            [
                "三越银行和大商会联盟分别发行纸币",
                "王都假币案",
                "王都爆发严重挤兑",
                "大商会联盟旗下多家商户宣告破产",
                "三越银行与王国签订合作协议",
            ]
        ),
        "person": "",
        "garden": "\n".join(
            [
                "暗影与雪姬联手制造并散播大量假币，扰乱王都金融市场",
                "暗影庭院借助暗影积攒的大量金币渡过信用危机",
                "暗影击杀月丹，再次挽救雪姬性命",
                "暗影庭院与雪狐商会合作",
            ]
        ),
        "cult": "\n".join(
            [
                "教团与大商会联盟合作打压三越商会",
                "教团策划以假币制造信用危机，意图彻底击垮三越商会",
                "芬里尔派为首的教团资产遭到重创",
            ]
        ),
        "other": "\n".join(
            [
                "大商会联盟多次袭击三越商会，均告失败",
                "大商会联盟因挤兑迅速崩溃",
            ]
        ),
    },
    {
        "time": "CC 15 · 婚闹篇（冬）",
        "era": "CC15",
        "nation": "\n".join(
            [
                "萝兹与都艾姆举行婚礼",
                "都艾姆与蕾娜王妃在婚礼现场被杀",
                "魔物潮袭击奥里亚那王国",
            ]
        ),
        "person": "559、664、665 在赛修城与关德伊集团血战，被暗影所救",
        "garden": "\n".join(
            [
                "暗影盗走「继承戒指」，后被萝兹意外获得",
                "贝塔、伊普西龙击败莫德雷德",
                "暗影击杀拉纳洛克和莫德雷德",
                "贝塔将西野茜带回异世界",
                "暗影和贝塔游历末世日本",
            ]
        ),
        "cult": "\n".join(
            [
                "莫德雷德杀掉都艾姆、蕾娜灭口",
                "迪亚波罗斯精华已近枯竭",
            ]
        ),
        "other": "",
    },
    {
        "time": "CC 16 · 泽塔篇",
        "era": "CC16",
        "nation": "\n".join(
            [
                "三越银行开展定额分期付款业务",
                "米德加尔学园学生失踪案",
                "学园夜间骚动事件",
                "米德加尔学园穿刺行刑案",
                "司书长遇害案",
                "米德加尔王国撕毁盟约",
                "圣教将奥里亚那王国视为异端",
                "萝兹称帝",
                "第二次学园恐怖袭击事件",
            ]
        ),
        "person": "\n".join(
            [
                "克莱尔再次失踪，后平安返回",
                "克莱尔与阿蕾克西娅联手",
                "猫狗大战",
            ]
        ),
        "garden": "\n".join(
            [
                "维多利亚在克莱尔体内确认奥罗拉的存在",
                "泽塔破解学园地下遗址",
                "伊塔发明魔力回路可视化古遗物",
                "暗影击杀司书长",
                "泽塔完全解析圣域构造",
                "暗影庭院加强奥里亚那王国据点的建设",
                "泽塔解放迪亚波罗斯右臂",
                "暗影击杀芬里尔",
            ]
        ),
        "cult": "\n".join(
            [
                "芬里尔派逐渐失势",
                "洛基派牵头教团展开『狩影之颚』计划",
                "教团无法入手「恶魔凭依」，只能依靠绑架学园学生充当「素体」采集魔力",
                "芬里尔授意司书长劫持克莱尔和阿蕾克西娅",
                "芬里尔借古遗物「项圈」发动恐怖袭击",
            ]
        ),
        "other": "三越商会撤出奥里亚那王国",
    },
]

EXTRACT_DIR = ROOT / "sources" / "event_extracts"
QIYIN_EXTRACT_DIR = ROOT / "七影列传" / "event_extracts"
QIYIN_SKIP_TEXTS = {
    "暗影治愈维多利亚的恶魔附体症状，并接纳她进入暗影庭院。",
    "暗影击杀自称下任圆桌第十二席的杰诺·古力菲，庭院随后压制并回收据点。",
}
SANCTUARY_MARK = "暗影炸毁圣域，击杀尼尔森；解放迪亚波罗斯左臂"
EVENT_QUESTIONS = {
    "伊丽莎白悔恨自尽": "这里的自尽并非真正死亡。伊丽莎白可以复活，后文红月事件中她仍会再次出现。",
}

# volume, chapter_id, time label (表头「时间」列)
VOL67_CHAPTERS = [
    # 展示用大事件汇总（细碎章回 json 仍保留，不入库）；时间列不写「卷第几」
    (6, "summary", "CC 16 · 开膛手杰克"),
    (7, "summary", "CC 16 · 精灵国王位继承战（春）"),
]

BUCKET_TO_COL = {
    "表世界：国家/社会": "nation",
    "表世界：人物": "person",
    "暗影庭院": "garden",
    "教团": "cult",
    "其他": "other",
}


def load_vol67_rows():
    """Append chapter rows from sources/event_extracts/*.json."""
    rows = []
    for vol, cid, time_label in VOL67_CHAPTERS:
        path = EXTRACT_DIR / ("vol%d_%s.json" % (vol, cid))
        if not path.exists():
            continue
        obj = json.loads(path.read_text(encoding="utf-8"))
        buckets = {k: [] for k in ("nation", "person", "garden", "cult", "other")}
        seen = set()
        for ev in obj.get("events") or []:
            text = (ev.get("text") or "").strip()
            if not text:
                continue
            col = BUCKET_TO_COL.get(ev.get("bucket") or "", "other")
            key = (col, text)
            if key in seen:
                continue
            seen.add(key)
            buckets[col].append(text)
        if not any(buckets.values()):
            continue
        rows.append(
            {
                "time": time_label,
                "era": "CC16",
                "nation": "\n".join(buckets["nation"]),
                "person": "\n".join(buckets["person"]),
                "garden": "\n".join(buckets["garden"]),
                "cult": "\n".join(buckets["cult"]),
                "other": "\n".join(buckets["other"]),
            }
        )
    return rows


ROWS.extend(load_vol67_rows())


def load_qiyin_row(arc, time_label, era):
    """Build one timeline row from 七影列传 chapter extracts."""
    buckets = {k: [] for k in ("nation", "person", "garden", "cult", "other")}
    seen = set()
    paths = sorted(
        QIYIN_EXTRACT_DIR.glob("%s-*.json" % arc),
        key=lambda p: int(p.stem.split("-")[1]),
    )
    for path in paths:
        obj = json.loads(path.read_text(encoding="utf-8"))
        for ev in obj.get("events") or []:
            text = (ev.get("text") or "").strip()
            if not text or text in QIYIN_SKIP_TEXTS:
                continue
            col = BUCKET_TO_COL.get(ev.get("bucket") or "", "other")
            key = (col, text)
            if key in seen:
                continue
            seen.add(key)
            buckets[col].append(text)
    return {
        "time": time_label,
        "era": era,
        "nation": "\n".join(buckets["nation"]),
        "person": "\n".join(buckets["person"]),
        "garden": "\n".join(buckets["garden"]),
        "cult": "\n".join(buckets["cult"]),
        "other": "\n".join(buckets["other"]),
    }


def split_cc15_before_sanctuary(row):
    """Keep sanctuary destruction and later garden events after 七影列传第五部."""
    garden_lines = [ln.strip() for ln in (row.get("garden") or "").split("\n") if ln.strip()]
    before, after = [], []
    hit = False
    for line in garden_lines:
        if SANCTUARY_MARK in line:
            hit = True
        (after if hit else before).append(line)
    head = dict(row)
    head["garden"] = "\n".join(before)
    tail = {
        "time": "CC 15 · 圣域",
        "era": row.get("era") or "学园前期",
        "nation": "",
        "person": "",
        "garden": "\n".join(after),
        "cult": "",
        "other": "",
    }
    return head, tail


def insert_qiyin_rows(rows):
    """Place 七影列传 arcs at the agreed anchors."""
    out = []
    for row in rows:
        time_label = row.get("time")
        if time_label == "CC 14":
            out.append(load_qiyin_row("3", "CC 13–CC 14 · 七影列传", "七影列传"))
        if time_label == "CC 15":
            out.append(load_qiyin_row("4", "CC 15 · 七影列传第四部", "学园前期"))
            head, tail = split_cc15_before_sanctuary(row)
            out.append(head)
            out.append(load_qiyin_row("5", "CC 15 · 七影列传第五部", "学园前期"))
            out.append(tail)
            continue
        out.append(row)
    return out


ROWS = insert_qiyin_rows(ROWS)

COLS = [
    ("nation", "国家/社会事件", "surface"),
    ("person", "人物事件", "surface"),
    ("garden", "暗影庭院", "garden"),
    ("cult", "迪亚波罗斯教团", "cult"),
    ("other", "其他", "other"),
]


def annotate_rows(birthdays):
    """Return row copies with birthday dates appended to matching lines."""
    out = []
    for row in ROWS:
        nr = dict(row)
        for key, _label, _cat in COLS:
            text = (nr.get(key) or "").strip()
            if not text:
                continue
            lines = []
            for line in text.split("\n"):
                line = line.strip()
                if not line:
                    continue
                annotated, _b = annotate_line(line, birthdays)
                lines.append(annotated)
            nr[key] = "\n".join(lines)
        out.append(nr)
    return out


def expand_events(birthdays):
    events = []
    for row in ROWS:
        for key, label, cat in COLS:
            text = (row.get(key) or "").strip()
            if not text:
                continue
            for line in text.split("\n"):
                line = line.strip()
                if not line:
                    continue
                annotated, bday = annotate_line(line, birthdays)
                ev = {
                    "time": row["time"],
                    "era": row["era"],
                    "category": cat,
                    "column": label,
                    "text": annotated,
                    "text_raw": line,
                }
                if bday:
                    ev["date"] = bday["md"]
                    ev["month"] = bday["month"]
                    ev["day"] = bday["day"]
                    ev["birthday_name"] = bday["name"]
                if line in EVENT_QUESTIONS:
                    ev["question"] = EVENT_QUESTIONS[line]
                events.append(ev)
    return events


def build_xlsx(annotated_rows, birthdays, events):
    wb = Workbook()
    ws = wb.active
    ws.title = "影实时间线"

    thin = Side(style="thin", color="B0B0B0")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    header_fill = PatternFill("solid", fgColor="1F2937")
    surface_fill = PatternFill("solid", fgColor="1E3A5F")
    under_fill = PatternFill("solid", fgColor="3B1F3B")
    time_fill = PatternFill("solid", fgColor="111827")
    alt_fill = PatternFill("solid", fgColor="F8FAFC")
    white = Font(color="FFFFFF", bold=True, name="Microsoft YaHei", size=11)
    body = Font(name="Microsoft YaHei", size=10)
    title_font = Font(name="Microsoft YaHei", size=14, bold=True, color="111827")

    # Title row
    ws.merge_cells("A1:F1")
    ws["A1"] = (
        "《想要成为影之实力者》时间线（专栏至2023.06.24；文库第6–7卷已续）"
        " · 还原自 DrZhou1996 / cv24554479"
    )
    ws["A1"].font = title_font
    ws["A1"].alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[1].height = 28

    # Header row 2-3 matching original
    ws.merge_cells("A2:A3")
    ws["A2"] = "时间 \\ 事件"
    ws.merge_cells("B2:C2")
    ws["B2"] = "表世界"
    ws.merge_cells("D2:F2")
    ws["D2"] = "里世界"
    ws["B3"] = "国家/社会事件"
    ws["C3"] = "人物事件"
    ws["D3"] = "暗影庭院"
    ws["E3"] = "迪亚波罗斯教团"
    ws["F3"] = "其他"

    for col in range(1, 7):
        for row in (2, 3):
            cell = ws.cell(row=row, column=col)
            cell.font = white
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            cell.border = border
            if col == 1:
                cell.fill = time_fill
            elif col in (2, 3):
                cell.fill = surface_fill
            else:
                cell.fill = under_fill

    ws.row_dimensions[2].height = 22
    ws.row_dimensions[3].height = 22

    for i, row in enumerate(annotated_rows):
        r = 4 + i
        values = [
            row["time"],
            row["nation"],
            row["person"],
            row["garden"],
            row["cult"],
            row["other"],
        ]
        for c, val in enumerate(values, 1):
            cell = ws.cell(row=r, column=c, value=val)
            cell.font = body
            cell.border = border
            cell.alignment = Alignment(
                horizontal="center" if c == 1 else "left",
                vertical="top",
                wrap_text=True,
            )
            if c == 1:
                cell.fill = PatternFill("solid", fgColor="E5E7EB")
                cell.font = Font(name="Microsoft YaHei", size=10, bold=True)
            elif i % 2 == 1:
                cell.fill = alt_fill

        # rough row height by max lines
        ws.row_dimensions[r].height = min(409, 18 + 16 * max(sum(1 + (len(line)-1)//16 for line in v.splitlines()) for v in values))

    widths = [14, 36, 36, 40, 40, 32]
    for i, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(i)].width = w

    # Birthday sheet
    bws = wb.create_sheet("生日表")
    bws["A1"] = "影实角色生日（来自 影实时间整理.json）"
    bws["A1"].font = title_font
    for col, h in enumerate(["月", "日", "角色", "已挂到时间线事件"], 1):
        cell = bws.cell(row=3, column=col, value=h)
        cell.font = white
        cell.fill = header_fill
        cell.border = border
    linked_names = {
        e.get("birthday_name") for e in events if e.get("birthday_name")
    }
    sorted_b = sorted(birthdays.values(), key=lambda x: (x["month"], x["day"], x["name"]))
    for i, b in enumerate(sorted_b):
        r = 4 + i
        vals = [b["month"], b["day"], b["name"], "是" if b["name"] in linked_names else ""]
        for c, v in enumerate(vals, 1):
            cell = bws.cell(row=r, column=c, value=v)
            cell.font = body
            cell.border = border
            if b["name"] in linked_names and c == 4:
                cell.fill = PatternFill("solid", fgColor="DCFCE7")
    for i, w in enumerate([8, 8, 28, 18], 1):
        bws.column_dimensions[get_column_letter(i)].width = w

    # Notes sheet
    note = wb.create_sheet("说明")
    note["A1"] = "来源与说明"
    note["A1"].font = title_font
    notes = [
        "来源动态：https://www.bilibili.com/opus/810726736990830658",
        "来源专栏：https://www.bilibili.com/read/cv24554479（作者 DrZhou1996）",
        "生日来源：影实时间整理.json（由近期时间整理.xlsx 导入）",
        "整理范围：文库版、动画版、手游剧情（专栏至 2023.06.24）；文库第 6–7 卷按章节续补；手游七影列传按部续补",
        "第 6–7 卷来源：天禅子图文汉化；事件摘要 sources/event_extracts/（195 Qwen3.8-27B）",
        "七影列传：第三部在维多利亚加入前，第四部在阿蕾克西娅绑架案前，第五部在炸毁圣域、击杀尼尔森前",
        "《七影列传》与正篇时间线主要通过大事件来大概对齐，粒度很粗。来到 CC 14、15 之后，具体事件的先后顺序难以细粒度把握，排列带有推测成分。",
        "纪年：BC = Before Cid；CC = Cid Century",
        "本表按原专栏长图表头结构还原；单元格内多事件以换行分隔。",
        "已将能对应上的出生/转生事件标注「生日 M/D」；具体年份仍用原表 BC/CC。",
        "同一年份内的出生条目按生日月日排序（非原专栏书写顺序）。",
        "OCR/校对后个别用字已修正（如蔷薇、娼妓、都艾姆等），仍可能有推断误差，请以作品本身为准。",
        "远古魔力来源、龙族衰亡、教团早期、紫罗兰往事等原文亦注明尚不明朗。",
    ]
    for i, t in enumerate(notes, 3):
        note.cell(row=i, column=1, value=t).font = body
    note.column_dimensions["A"].width = 100

    out = ROOT / "影实时间线_还原.xlsx"
    wb.save(out)
    return out


def build_web_data(annotated_rows, events):
    data = {"rows": annotated_rows, "events": events}
    out = ROOT / "影实时间线数据.js"
    out.write_text(
        "// Generated by _build_xlsx_html.py.\nwindow.shadowTimelineData = "
        + json.dumps(data, ensure_ascii=False, separators=(",", ":"))
        + ";\n",
        encoding="utf-8",
    )
    return out

def main():
    birthdays = load_birthdays()
    annotated_rows = annotate_rows(birthdays)
    events = expand_events(birthdays)
    dated = [e for e in events if e.get("date")]
    payload = {
        "rows": annotated_rows,
        "events": events,
        "birthdays": sorted(birthdays.values(), key=lambda x: (x["month"], x["day"], x["name"])),
    }
    (ROOT / "timeline_data.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    xlsx = build_xlsx(annotated_rows, birthdays, events)
    web_data = build_web_data(annotated_rows, events)
    print("birthdays", len(birthdays))
    print("events", len(events), "dated", len(dated))
    for e in dated:
        print(" ", e["time"], e.get("date"), e["text_raw"])
    print("xlsx", xlsx)
    print("web data", web_data)


if __name__ == "__main__":
    main()
