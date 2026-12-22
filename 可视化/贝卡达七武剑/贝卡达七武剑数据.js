/**
 * 贝卡达七武剑（ベガルタ七武剣）成员整理。
 * 译名：时间线多用「贝卡达」，档案／官网转述多见「贝加尔塔」；日文均为 ベガルタ。
 * 席次编号尚未判明；本页按人物介绍。
 * 希卡埃 → 谢尔盖：二人出身七武剑，其「第10席」继任指教团圆桌席次，不是七武剑内部席次。
 */
window.begartaSevenSwords = {
  meta: {
    title: "贝卡达七武剑",
    subtitle: "ベガルタ七武剣 · 已知成员",
    name_jp: "ベガルタ七武剣",
    name_alt: ["贝加尔塔七武剑", "ベガルタ七武剣"],
    empire: "贝卡达／贝加尔塔帝国（ベガルタ）",
    seat_count: 7
  },

  people: {
    kai: {
      id: "kai",
      name: "凯",
      name_jp: "カイ",
      true_name: "卡伦·冯·赫尔佐克（カレン・フォン・ヘルツォーク）",
      tags: ["前成员"],
      status_key: "exited",
      status: "已退出 · 加入暗影花园",
      profile_id: "kai",
      icon: "../../角色设定卡/assets/mog/kai-icon.webp",
      summary:
        "在暗影花园中隶属伊普西龙，常与欧米伽搭档。"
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
        "放弃原有地位后四处修行，曾赴米德加尔王都参加武心祭。"
    },
    hikaye: {
      id: "hikaye",
      name: "希卡埃·奥罗",
      name_jp: "ヒカエ・オロー",
      tags: ["七武剑出身", "教团圆桌 · 前前第10席"],
      status_key: "dead",
      status: "已故 · 曾任圆桌第十席",
      summary:
        "曾在正式比武中与同为剑士的谢尔盖交手。"
    },
    sergei: {
      id: "sergei",
      name: "谢尔盖·戈曼",
      name_jp: "セルゲイ・ゴーマン",
      tags: ["七武剑出身", "教团圆桌 · 前第10席", "希卡埃之继任"],
      status_key: "dead",
      status: "已故 · 曾任圆桌第十席",
      summary:
        "主要登场于《七影列传》。拒绝服用精华，也没有加入教团内的任何派系。"
    }
  },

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
          note: "担任第十席期间，被谢尔盖击杀。"
        },
        {
          person: "sergei",
          role: "其后 · 教团圆桌前第10席（继任）",
          kind: "replace",
          when: "其后",
          note: "继任第十席，直至被暗影击杀。"
        }
      ]
    }
  ]
};
