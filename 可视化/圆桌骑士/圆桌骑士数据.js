/**
 * 圆桌骑士团（Knights of Rounds）席次整理。
 * 底本：https://shadowgardenews.com/knights-of-rounds/（非官方情报站，2026-12-04 更新）
 * 译名暂与仓库时间线习惯对齐；后续将依据《七影列传》补全／校正。
 */
window.knightsOfRounds = {
  meta: {
    title: "圆桌骑士团席次",
    subtitle: "迪亚波罗斯教团最高干部 · 第 1～13 席",
    source_label: "阴の実力者ニュース｜ナイツ・オブ・ラウンズ一覧",
    source_url: "https://shadowgardenews.com/knights-of-rounds/",
    source_updated: "2026-12-04",
    pending_note:
      "本稿先据非官方情报站已公开内容制作，并补入卢斯兰（前第 6 席／瘦骑士）与第 12 席候补等。席位会有替换新人、位次升降等变动；后续将依据《七影列传》补全与校正，不以本页为最终定稿。",
    spoiler_note: "含原作小说／漫画／动画／《七影列传》相关剧透。",
    scope_note:
      "情报站在 2024 年 10 月起稿时，判明席次者主要为第 5／9／10／11 席；第 12 席为空席。本页另记卢斯兰·巴奈特为前第 6 席，杰诺／多艾姆／月丹为第 12 席候补，辛莫拉可视作第 13 席。芬里尔、莫德雷德、尼尔森、卢斯兰在本篇中已死亡——表中「任职者」指故事里曾确认就座该席之人，不表示仍在任。",
    naming_note:
      "圆桌里取自北欧神话的名字，中文用：芬里尔（Fenrir）、洛基（Loki）、耶梦加得（Jörmungandr）、赫尔（Hel，又译海拉）。勿将 Hel 写成希腊神话的「赫拉」。其他神话／传说系名（如印度教希瓦、亚瑟王传说莫德雷德）各自按通行译名。",
    wiki_label: "中文维基",
    wiki_url:
      "https://zh.wikipedia.org/wiki/%E6%88%91%E6%83%B3%E6%88%90%E7%82%BA%E5%BD%B1%E4%B9%8B%E5%BC%B7%E8%80%85%EF%BC%81",
    norse_refs: [
      { name: "芬里尔", url: "https://zh.wikipedia.org/wiki/%E8%8A%AC%E9%87%8C%E5%B0%94" },
      { name: "洛基", url: "https://zh.wikipedia.org/wiki/%E6%B4%9B%E5%9F%BA" },
      { name: "耶梦加得", url: "https://zh.wikipedia.org/wiki/%E8%80%B6%E5%A4%A2%E5%8A%A0%E5%BE%97" },
      { name: "赫尔", url: "https://zh.wikipedia.org/wiki/%E8%B5%AB%E5%B0%94_(%E5%8C%97%E6%AC%A7%E7%A5%9E%E8%AF%9D)" }
    ]
  },

  people: {
    fenrir: {
      id: "fenrir",
      name: "芬里尔",
      name_jp: "フェンリル",
      tags: ["第5席任职者", "前第6席"],
      status: "本篇中死亡",
      myth: "北欧 · Fenrir",
      profile_id: "fenrir",
      summary:
        "教团最古参之一，传说剑士「米德加尔恶鬼」。长期掌管米德加尔王国暗面与学园地下「迪亚波罗斯右臂」封印。伪钞经济破坏失败后权势大跌。后发动项圈事件，败于暗影。"
    },
    shiva: {
      id: "shiva",
      name: "大英雄希瓦",
      name_jp: "大英雄シヴァ",
      tags: ["前第5席"],
      status: "已退席／自杀",
      profile_id: "shiva",
      summary:
        "曾就任第 5 席（此前由芬里尔担任）。统一吉祥族兽人社会，影响力极大。女儿罹患恶魔凭依后由其亲手「处理」，随后交还第 5 席、拒饮精华并自杀。"
    },
    sinmara: {
      id: "sinmara",
      name: "辛莫拉",
      name_jp: "シンマラ",
      tags: ["第13席"],
      profile_id: "sinmara",
      summary:
        "穆斯贝尔酋长国的精灵酋长，统治火山岛，出钱雇佣兵猎杀袭击岛屿的魔物（出自《七影列传》）。"
    },
    mordred: {
      id: "mordred",
      name: "莫德雷德",
      name_jp: "モードレッド",
      tags: ["第9席任职者"],
      status: "本篇中死亡",
      profile_id: "mordred",
      icon: "../../角色设定卡/assets/anime/mordred-icon.png",
      summary:
        "负责奥里亚那王国。驱使都艾姆夺国失败后现身，解放「黑蔷薇」召唤拉纳洛克，与贝塔／伊普西龙交战后与魔王融合，终被暗影击杀。CV（动画 S2）：子安武人。"
    },
    petos: {
      id: "petos",
      name: "佩托斯",
      name_jp: "ペトス",
      tags: ["第10席任职者", "新参"],
      status: "本篇时点在任约 2 年",
      profile_id: "petos",
      summary:
        "前任第 10 席被暗影击杀后继任，升格约两年，是已知最晚加入者之一。因屠杀金豹族并向教团提供样本而升席；杀害泽塔亲人，与泽塔线相关。教团内政治力强，精华供给优先级甚至高于芬里尔。"
    },
    sergei: {
      id: "sergei",
      name: "谢尔盖·戈曼",
      name_jp: "セルゲイ・ゴーマン",
      tags: ["前第10席", "ベガルタ七武剣"],
      status: "被暗影击杀",
      profile_id: "sergei",
      summary:
        "击杀前前第 10 席希卡埃·奥罗后继任并被教团招揽。主要活跃见于《七影列传》第 2 部；败于暗影「ライジング・アトミック」。其日记使暗影庭院得知「精华／雫」存在。"
    },
    hikaye: {
      id: "hikaye",
      name: "希卡埃·奥罗",
      name_jp: "ヒカエ・オロー",
      tags: ["前前第10席", "ベガルタ七武剣"],
      status: "被谢尔盖击杀",
      profile_id: "hikaye",
      summary: "曾任第 10 席；被谢尔盖·戈曼击杀后，席位由谢尔盖继任。"
    },
    nelson: {
      id: "nelson",
      name: "尼尔森",
      name_jp: "ネルソン",
      tags: ["第11席任职者"],
      status: "本篇中死亡",
      profile_id: "nelson",
      icon: "../../角色设定卡/assets/anime/nelson-icon.png",
      summary:
        "圣地林德布尔姆伪装神职，管理圣域与「迪亚波罗斯左臂」研究。在圣域内可魔力阻害、强化／复制手牌、召唤英雄奥利维亚；曾重伤暗影。终被「アイ・アム・オールレンジアトミック」与圣域一并蒸发。"
    },
    rawagas: {
      id: "rawagas",
      name: "洛德·拉瓦加斯",
      name_jp: "ロード・ラワガス",
      tags: ["前第11席", "精华开发者"],
      status: "失踪（生死不明）",
      profile_id: "rawagas",
      summary:
        "学术都市拉瓦加斯初代学园长，「迪亚波罗斯精华」开发者。对教团忠诚淡薄，兴趣只在研究；中途弃研失踪引发教团大乱。后捕获第十二魔界之主尼德霍格，尝试异次元转移后下落不明。"
    },
    ruslan: {
      id: "ruslan",
      name: "卢斯兰·巴奈特",
      name_jp: "ルスラン・バーネット",
      tags: ["前第6席", "瘦骑士"],
      status: "本篇中死亡",
      profile_id: "ruslan",
      icon: "../../角色设定卡/assets/anime/ruslan-icon.png",
      summary:
        "圆桌前第 6 席。学术学园副校长、雪莉养父；因病退出圆桌。以「瘦骑士」身份策动学园恐怖袭击并嫁祸暗影庭院，后被暗影所杀。CV：大冢芳忠（与瘦骑士同）。"
    }
  },

  // 只记录各席有依据的关系。数组按席号排列，不表示事件先后。
  seats: [
    {
      seat: 5, members: ["fenrir", "shiva", "fenrir"],
      transitions: ["希瓦就任", "希瓦退席"],
      note: "希瓦之前由芬里尔任第五席；希瓦退席后，芬里尔回任第五席。",
      detail: "小说提到芬里尔长期担任第五席。希瓦就任的具体时间，以及与《七影列传》的对应关系尚不明确。"
    },
    {
      seat: 6, members: ["fenrir", "ruslan"],
      note: "据《七影列传》，芬里尔曾任第六席，卢斯兰因病退席。两人是否直接交接，以及与芬里尔早先任第五席的先后关系，尚不明确。"
    },
    {
      seat: 9, members: ["mordred"],
      note: "莫德雷德负责奥里亚纳王国的事务，前后任尚不明确。"
    },
    {
      seat: 10, members: ["hikaye", "sergei", "petos"],
      transitions: ["谢尔盖夺席", "谢尔盖身亡"],
      note: "谢尔盖在比武中击杀希卡埃。约在本篇两年前，谢尔盖被暗影击杀。"
    },
    {
      seat: 11, members: ["rawagas", "nelson"],
      transitions: ["拉瓦加斯失踪"],
      note: "拉瓦加斯失踪后生死不明。"
    },
    {
      seat: 12, vacant: true,
      note: "杰诺、多艾姆和月丹都是候补，均未正式就任。"
    },
    {
      seat: 13, members: ["sinmara"],
      note: "辛莫拉很独特，可视作圆桌的第 13 席，类似编外人员。"
    }
  ],

  name_only: [
    {
      name: "赫尔",
      name_jp: "ヘル",
      alias: ["海拉"],
      myth: "北欧 · Hel",
      profile_id: "hel",
      note: "席次不明。取自北欧神话死亡女神 Hel；又译「海拉」。勿与希腊神话天后「赫拉」混淆（日文为 ヘル，非 ヘラ）。"
    },
    {
      name: "耶梦加得",
      name_jp: "ヨルムンガンド",
      myth: "北欧 · Jörmungandr",
      profile_id: "jormungandr",
      note: "席次不明。取自北欧神话巨蛇 Jörmungandr。"
    },
    {
      name: "洛基",
      name_jp: "ロキ",
      myth: "北欧 · Loki",
      profile_id: "loki",
      note: "席次不明。取自北欧神话 Loki。部下有表职骑士团搜查课课长格雷。暗影评价「看起来相当强」；情报站推测或为上位圆桌。芬里尔失势后，洛基派可能牵头『狩影之颚』等行动。"
    }
  ],

  /** 第 12 席次席候补（非正式就座） */
  candidates: [
    {
      name: "杰诺·古利菲",
      name_jp: "ゼノン・グリフィ",
      seat_hint: "第12席候补",
      profile_id: "zenon",
      note: "魔剑士学园剑术教师。策动阿蕾克西娅绑架案后被暗影所杀。CV：松风雅也。"
    },
    {
      name: "多艾姆·凯兹哈特",
      name_jp: "ドエム・ケツハット",
      seat_hint: "第12席候补",
      profile_id: "doem",
      note: "莫德雷德手下，奥里亚纳侧棋子。婚礼阴谋败露后被莫德雷德斩首（文库口径）。CV：速水 奖。"
    },
    {
      name: "月丹",
      name_jp: "月丹",
      seat_hint: "第12席候补",
      profile_id: "gettan",
      note: "大狼族「剑鬼」，大商会联盟侧。信用战争败于暗影后托付雪女而死。CV：浪川大辅。"
    }
  ]
};
