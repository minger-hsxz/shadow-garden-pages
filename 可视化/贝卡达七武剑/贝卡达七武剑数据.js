/**
 * 贝卡达七武剑（ベガルタ七武剣）成员整理。
 * 译名：时间线多用「贝卡达」，档案／官网转述多见「贝加尔塔」；日文均为 ベガルタ。
 * 席次编号尚未判明；圆上排布仅为展示，不代表官方位次。
 * 希卡埃 → 谢尔盖：二人出身七武剑，其「第10席」继任指教团圆桌席次，不是七武剑内部席次。
 */
window.begartaSevenSwords = {
  meta: {
    title: "贝卡达七武剑",
    subtitle: "ベガルタ七武剣 · 判明成员（席次号未齐）",
    name_jp: "ベガルタ七武剣",
    name_alt: ["贝加尔塔七武剑", "ベガルタ七武剣"],
    empire: "贝卡达／贝加尔塔帝国（ベガルタ）",
    seat_count: 7,
    pending_note:
      "与圆桌骑士一样，七人名单与席次编号尚未齐全。圆上位置仅为展示排布，不代表官方席次号。后续将随原作／《七影列传》等补全。",
    spoiler_note: "含原作小说／动画／手游相关剧透。",
    naming_note:
      "仓库内「贝卡达」「贝加尔塔」混用；本页标题从时间线习惯取「贝卡达七武剑」。",
    scope_note:
      "凯、安妮罗洁为已退出。希卡埃、谢尔盖出身七武剑；其更替是教团圆桌第 10 席（不是七武剑席次）：先希卡埃，后谢尔盖击杀并继任，谢尔盖后亦被暗影击杀。"
  },

  status_labels: {
    exited: "已退出",
    dead: "已死亡"
  },

  people: {
    kai: {
      id: "kai",
      name: "凯",
      name_jp: "カイ",
      true_name: "卡伦·冯·赫尔佐克（カレン・フォン・ヘルツォーク）",
      tags: ["前成员"],
      status_key: "exited",
      status: "已退出 · 现暗影花园 Numbers",
      profile_id: "kai",
      icon: "../../角色设定卡/assets/mog/kai-icon.webp",
      summary:
        "前贝卡达七武剑成员，后退出。加入暗影花园后隶属伊普西龙，常与欧米伽搭档。"
    },
    annerose: {
      id: "annerose",
      name: "安妮罗洁·弗西亚奈斯",
      name_jp: "アンネローゼ・フシアナス",
      tags: ["前成员"],
      status_key: "exited",
      status: "已退出 · 流浪修行",
      profile_id: "annerose",
      icon: "../../角色设定卡/assets/mog/annerose-icon.webp",
      summary:
        "前贝卡达七武剑成员，后退出并放弃地位；旅行修行，曾赴米德加尔王都参加武神祭。"
    },
    hikaye: {
      id: "hikaye",
      name: "希卡埃·奥罗",
      name_jp: "ヒカエ・オロー",
      tags: ["七武剑出身", "教团圆桌 · 前前第10席"],
      status_key: "dead",
      status: "已死亡 · 被谢尔盖击杀",
      summary:
        "出身ベガルタ七武剣。教团圆桌第 10 席前任之一；被谢尔盖·戈曼击杀后，由谢尔盖继任该圆桌席位（非七武剑席次）。"
    },
    sergei: {
      id: "sergei",
      name: "谢尔盖·戈曼",
      name_jp: "セルゲイ・ゴーマン",
      tags: ["七武剑出身", "教团圆桌 · 前第10席", "希卡埃之继任"],
      status_key: "dead",
      status: "已死亡 · 被暗影击杀",
      summary:
        "出身ベガルタ七武剣。击杀希卡埃·奥罗后继任教团圆桌第 10 席（非七武剑席次），后被暗影击杀。"
    }
  },

  /**
   * 七席展示槽。希卡埃／谢尔盖合为一条「教团圆桌第10席」继任线，不占七武剑两席并排。
   * 顺序仅供排布，不是官方编号。
   */
  slots: [
    { person: "kai" },
    { person: "annerose" },
    { succession: "round-seat10" },
    { person: null },
    { person: null },
    { person: null },
    { person: null }
  ],

  /** 教团圆桌第10席时间先后：希卡埃 → 谢尔盖（均已死）。不在此页延伸佩托斯——其仅继任圆桌，与七武剑无证据关联。 */
  successions: [
    {
      id: "round-seat10",
      title: "教团圆桌第10席更替",
      blurb: "此处「第10席」指迪亚波罗斯教团圆桌骑士席次，不是贝卡达七武剑内部位次。二人皆出身七武剑。按时间先后：先希卡埃，后谢尔盖继任；两人均已死亡。",
      steps: [
        {
          person: "hikaye",
          role: "先前 · 教团圆桌前前第10席",
          kind: "holder",
          when: "先前",
          note: "七武剑出身；被谢尔盖击杀后，圆桌第10席易主。"
        },
        {
          person: "sergei",
          role: "其后 · 教团圆桌前第10席（继任）",
          kind: "replace",
          when: "其后",
          note: "击杀希卡埃后继任教团圆桌第10席；后被暗影击杀。"
        }
      ]
    }
  ],

  /** 名单卡片：仅独立成员；圆桌第10席时间线人物见下方 */
  roster_ids: ["kai", "annerose"],

  gaps: [
    "完整七人名单与官方席次编号尚未系统整理",
    "其余席位现任／历任成员待补"
  ]
};
