/**
 * 圆桌骑士团（Knights of Rounds）席次整理。
 * 底本：https://shadowgardenews.com/knights-of-rounds/（非官方情报站，2026-12-04 更新）
 * 译名暂与仓库时间线习惯对齐；后续将依据《七影列传》补全／校正。
 */
window.knightsOfRounds = {
  meta: {
    title: "圆桌骑士团席次",
    subtitle: "迪亚波罗斯教团最高干部 · 第 1～12 席",
    source_label: "阴の実力者ニュース｜ナイツ・オブ・ラウンズ一覧",
    source_url: "https://shadowgardenews.com/knights-of-rounds/",
    source_updated: "2026-12-04",
    pending_note:
      "本稿先据非官方情报站已公开内容制作，并补入卢斯兰（前第 6 席／瘦骑士）与第 12 席候补等。席位会有替换新人、位次升降等变动；后续将依据《七影列传》补全与校正，不以本页为最终定稿。",
    spoiler_note: "含原作小说／漫画／动画／《七影列传》相关剧透。",
    scope_note:
      "情报站在 2024 年 10 月起稿时，判明席次者主要为第 5／9／10／11 席；第 12 席为空席。本页另记卢斯兰·巴奈特为前第 6 席，杰诺／多艾姆／月丹为第 12 席候补。芬里尔、莫德雷德、尼尔森、卢斯兰在本篇中已死亡——表中「判明就任者」指故事里曾确认就座该席之人，不表示仍在任。",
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
      tags: ["第5席判明就任者", "前第6席"],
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
        "曾就任第 5 席。统一吉祥族兽人社会，影响力极大。本应由当时第 6 席芬里尔顺位继承空出的第 5 席，却临时改授希瓦。女儿罹患恶魔凭依后由其亲手「处理」，旋即返上第 5 席、拒饮精华并自杀。情报站注明：小说侧「芬里尔久任第5席」与《七影列传》希瓦就任说并存，是否笔误／设定差尚待更多原作对照。"
    },
    mordred: {
      id: "mordred",
      name: "莫德雷德",
      name_jp: "モードレッド",
      tags: ["第9席判明就任者"],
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
      tags: ["第10席判明就任者", "新参"],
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
      tags: ["第11席判明就任者"],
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

  /** 圆桌上「本篇已判明」一览（对应情报站汇总表） */
  known_seats: [
    { seat: 1, state: "unknown" },
    { seat: 2, state: "unknown" },
    { seat: 3, state: "unknown" },
    { seat: 4, state: "unknown" },
    {
      seat: 5,
      state: "known",
      holder: "fenrir",
      former: ["shiva"],
      change_hint: "位次：芬里尔自第6席升任"
    },
    {
      seat: 6,
      state: "vacated_by_known",
      holder: null,
      former: ["fenrir", "ruslan"],
      change_hint: "原主芬里尔 → 卢斯兰（因病退席）；现任不明"
    },
    { seat: 7, state: "unknown" },
    { seat: 8, state: "unknown" },
    { seat: 9, state: "known", holder: "mordred" },
    {
      seat: 10,
      state: "known",
      holder: "petos",
      former: ["sergei", "hikaye"],
      change_hint: "替换：希卡埃 → 谢尔盖 → 佩托斯"
    },
    {
      seat: 11,
      state: "known",
      holder: "nelson",
      former: ["rawagas"],
      change_hint: "替换：拉瓦加斯失踪后尼尔森继任"
    },
    { seat: 12, state: "vacant" }
  ],

  /** 可切换的「阶段快照」——突出席位变动（替换／升席），非完整编年史 */
  eras: [
    {
      id: "known",
      name: "判明一览",
      blurb: "情报站汇总表：本篇已确认就座／空席／不明的席次。",
      seats: {
        5: "fenrir",
        6: null,
        9: "mordred",
        10: "petos",
        11: "nelson",
        12: "__vacant__"
      },
      seat_notes: {
        6: "原主芬里尔 → 卢斯兰；现任不明",
        12: "空席（有候补：杰诺／多艾姆／月丹）"
      }
    },
    {
      id: "shiva5",
      name: "希瓦任第5席时",
      blurb: "第5席一度授给希瓦；芬里尔当时仍为第6席（本应由其顺位继承空出的第5席）。",
      seats: {
        5: "shiva",
        6: "fenrir"
      },
      seat_notes: {
        5: "临时改授希瓦",
        6: "芬里尔（尚未升席）"
      },
      highlight: [5, 6]
    },
    {
      id: "after-shiva",
      name: "希瓦退席后",
      blurb: "希瓦返上第5席后，芬里尔自第6席升任第5席；第6席此后现任不明。",
      seats: {
        5: "fenrir",
        6: null
      },
      seat_notes: {
        5: "芬里尔升任",
        6: "空出后现任不明"
      },
      highlight: [5, 6]
    },
    {
      id: "seat10-chain",
      name: "第10席三代",
      blurb: "希卡埃被谢尔盖击杀、谢尔盖继任 → 约本篇两年前谢尔盖被暗影击杀 → 佩托斯继任。",
      seats: {
        10: "petos"
      },
      chain_focus: 10,
      highlight: [10]
    },
    {
      id: "seat11-chain",
      name: "第11席更替",
      blurb: "拉瓦加斯失踪 → 尼尔森继任第11席。",
      seats: {
        11: "nelson"
      },
      chain_focus: 11,
      highlight: [11]
    }
  ],

  successions: [
    {
      seat: 5,
      title: "第5席 · 位次变动与替换",
      steps: [
        {
          person: "fenrir",
          role: "当时第6席",
          kind: "from",
          note: "空出的第5席本应由其顺位继承。"
        },
        {
          person: "shiva",
          role: "前第5席",
          kind: "holder",
          note: "席位临时改授希瓦；后退席自杀。"
        },
        {
          person: "fenrir",
          role: "第5席判明就任者",
          kind: "promotion",
          note: "自第6席升任。小说侧亦有「久任第5席」表述，与列传希瓦说并存，待《七影列传》等再核。"
        }
      ]
    },
    {
      seat: 6,
      title: "第6席 · 原主已知",
      steps: [
        {
          person: "fenrir",
          role: "原第6席",
          kind: "holder",
          note: "希瓦任第5席期间为第6席；其后升任第5席。"
        },
        {
          person: "ruslan",
          role: "前第6席 · 瘦骑士",
          kind: "replace",
          note: "前第6席；因病退出圆桌。以瘦骑士身份行动后被暗影击杀。"
        },
        {
          person: null,
          role: "现任不明",
          kind: "unknown",
          note: "卢斯兰退席后现任未公开。"
        }
      ]
    },
    {
      seat: 12,
      title: "第12席 · 空席与候补",
      steps: [
        {
          person: null,
          role: "空席",
          kind: "vacant",
          note: "第12席本身为空席。"
        },
        {
          name: "杰诺·古利菲",
          role: "第12席候补",
          kind: "candidate",
          profile_id: "zenon",
          note: "魔剑士学园剑术教师；非正式就座。"
        },
        {
          name: "多艾姆·凯兹哈特",
          role: "第12席候补",
          kind: "candidate",
          profile_id: "doem",
          note: "莫德雷德手下；非正式就座。"
        },
        {
          name: "月丹",
          role: "第12席候补",
          kind: "candidate",
          profile_id: "gettan",
          note: "大狼族「剑鬼」；非正式就座。"
        }
      ]
    },
    {
      seat: 10,
      title: "第10席 · 连续替换",
      steps: [
        {
          person: "hikaye",
          role: "前前第10席",
          kind: "holder",
          note: "ベガルタ七武剣；被谢尔盖击杀。"
        },
        {
          person: "sergei",
          role: "前第10席 · 继任",
          kind: "replace",
          note: "击杀希卡埃后继任；约本篇两年前被暗影击杀。"
        },
        {
          person: "petos",
          role: "第10席判明就任者",
          kind: "replace",
          note: "新参约两年；金豹族事件后升格。"
        }
      ]
    },
    {
      seat: 11,
      title: "第11席 · 替换",
      steps: [
        {
          person: "rawagas",
          role: "前第11席",
          kind: "holder",
          note: "精华开发者；对教团归属淡薄，失踪。"
        },
        {
          person: "nelson",
          role: "第11席判明就任者",
          kind: "replace",
          note: "继任后无力进一步改良精华；本篇中死亡。"
        }
      ]
    },
    {
      seat: 9,
      title: "第9席",
      steps: [
        {
          person: "mordred",
          role: "第9席判明就任者",
          kind: "holder",
          note: "情报站未记前任；本篇中死亡。"
        }
      ]
    },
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
      note: "席次不明。取自北欧神话 Loki。部下有表职骑士团搜查课课长格雷。暗影评价「看起来相当强」；情报站推测或为上位圆桌。芬里尔失势后，时间线侧有洛基派牵头「狩影」等动向（待与《七影列传》对照补全）。"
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
