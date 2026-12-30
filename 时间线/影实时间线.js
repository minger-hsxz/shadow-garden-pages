const timeline = window.shadowTimelineData;
const labels = {all: "全部事件", surface: "表世界", garden: "暗影庭院", cult: "教团", other: "其他", dated: "有具体日期"};
const searchAliases = {
  shadow: ["希德", "暗影", "影野实", "约翰·史密斯"], beatrix: ["贝阿朵丽丝", "剑圣贝阿特丽克斯"],
  alpha: ["桔梗"], camma: ["露娜商会会长露娜"], delta: ["萨拉"],
  epsilon: ["伊普西隆"], zeta: ["莉莉姆"], alexiamid: ["阿蕾克西雅", "阿蕾克西亞"],
  clare: ["克莱尔", "克蕾娅"],
  irismid: ["爱丽丝"], shelly: ["雪莉"], rose: ["萝兹", "666"],
  victoria: ["559", "559号"], iota: ["诺维姆"], nu: ["妮可莱塔", "纽出生", "纽（", "妞", "93号"],
  lambda: ["吉奈伊达"], kai: ["111番", "111号"], omega: ["122番", "122号"],
  pai: ["派", "派伊", "81号", "帕伊", "编号派"],
  hyoro: ["尤洛"], jagga: ["贾卡"], eta: ["伊塔·诺伊德·莱特"],
  mary: ["梅莉", "梅尔丽", "玛丽（吸血鬼猎人）"],
  annerose: ["安妮罗洁", "安妮萝洁"],
  "664": ["娜美"], "665": ["玛奇", "Magi"],
  crimson: ["红之塔", "深红高塔", "红色高塔"],
  mu: ["多库托尔·梅迪", "多库托尔"],
  millia: ["米莉亚"], loki: ["洛基"],
  jormungandr: ["耶梦加得", "耶梦加德"], shiva: ["希瓦"], fenrir: ["芬里尔"],
  sergei: ["谢尔盖"],
  rawagas: ["洛德·拉瓦加斯", "拉瓦加斯"],
  ragitta: ["拉吉塔"], kouadoi: ["关德伊"],
  willow: ["细柳", "司书长"],
  klaus: ["克劳斯·米德加尔", "米德加尔国王", "米德嘉尔王"],
  brad: ["普拉德·达库艾肯", "达库艾肯侯爵", "达库艾肯"],
  eliza: ["伊莱莎"],
  gode: ["歌德·莫诺"],
  "oshoku-white": ["奥肖克·怀特", "怀特宅邸", "怀特伯爵"],
  anorion: ["安诺里昂", "精灵王"], ainoa: ["艾诺雅"],
  otoutrion: ["奥托特里昂", "王弟派"],
  sekandari: ["塞康达利"],
  "mist-dragon": ["雾龙", "雾之龙"],
  nidhogg: ["尼德霍格", "第十二魔界之主"],
  malak: ["马拉克"], ragnarok: ["拉纳洛克"], sinmara: ["辛莫拉"],
  "suzuki-hope": ["铃木·霍普", "霍普家"],
  luna: ["露娜商会会长", "真露娜"],
  elva: ["尔瓦", "兽神尔瓦"],
  "luna-fake": ["露娜女士（伪）", "假扮会长"],
};
function aliasMatches(text, alias) {
  const needle = normalize(alias);
  return /^\d+$/.test(alias) ?
    new RegExp("(^|[^\\d])" + alias + "(?!\\d)").test(text) : text.includes(needle);
}
function mentionAllowed(id, text) {
  if (id === "shadow") {
    const stripped = text.replace(/暗影庭院/g, "");
    return /希德|影野实|约翰·史密斯|暗影/.test(stripped);
  }
  if (id === "pai") {
    if (/派伊|帕伊|编号派|81号/.test(text)) return true;
    const stripped = text
      .replace(/芬里尔派|洛基派|耶梦加德派|耶梦加得派|改革派|保守派|王弟派/g, "")
      .replace(/一派|派系|派别/g, "")
      .replace(/(?:泽塔|阿尔法|贝塔|伽马|德尔塔|伊普西龙|伊塔|暗影|希德)派/g, "")
      .replace(/派(?=559|贝塔|莉莉|\d)/g, "");
    return /(?:^|[与和、，,])派(?:$|[在与和、，,])/.test(stripped);
  }
  if (id === "klaus") return /米德加尔国王|米德嘉尔王|克劳斯/.test(text);
  if (id === "rawagas") {
    const stripped = text.replace(/学术都市「拉瓦加斯」/g, "").replace(/拉瓦加斯留学/g, "").replace(/拉瓦加斯研究所/g, "");
    return /洛德·拉瓦加斯|拉瓦加斯/.test(stripped);
  }
  if (id === "luna") return /露娜商会会长|真露娜/.test(text) || (text.includes("露娜女士") && !text.includes("露娜女士（伪）"));
  if (id === "luna-fake") return /露娜女士（伪）|假扮会长/.test(text);
  if (id === "calamity") return text.includes("灾厄") && !text.includes("灾厄魔女");
  if (id === "suzuki-hope") return /铃木·霍普|霍普家/.test(text);
  if (id === "jimina-true") return /本尊/.test(text);
  if (id === "hikaye") return /希卡埃/.test(text);
  if (id === "elva") return /(?:^|[^西])尔瓦/.test(text);
  return true;
}
const profiles = [...Object.entries(data.characters), ...Object.entries(data.briefs || {})].filter(([id, person]) =>
  person.name_zh.length > 1 || (searchAliases[id] || []).length);
const namedReferences = timeline.events.map(event => {
  const text = normalize(event.text);
  const matches = profiles.filter(([id, person]) => {
    const names = person.name_zh.length > 1 ? [person.name_zh] : [];
    names.push(...(searchAliases[id] || []));
    return names.some(alias => aliasMatches(text, alias)) && mentionAllowed(id, event.text);
  });
  return {...event, people: matches.map(([id]) => id)};
});

function renderSheet() {
  const table = $("timeline-sheet");
  const columns = [
    ["time", "时间"], ["nation", "国家／社会事件"], ["person", "人物事件"],
    ["garden", "暗影庭院"], ["cult", "迪亚波罗斯教团"], ["other", "其他"],
  ];
  const head = table.createTHead().insertRow();
  for (const [, name] of columns) {
    const cell = element("th", name);
    cell.scope = "col";
    head.append(cell);
  }
  const body = table.createTBody();
  for (const record of timeline.rows) {
    const row = body.insertRow();
    for (const [field] of columns) {
      const cell = element(field === "time" ? "th" : "td", record[field] || "");
      if (field === "time") cell.scope = "row";
      row.append(cell);
    }
  }
}

function eventCard(event) {
  const card = element("article", "", "event well");
  const tags = element("div", "", "event-tags");
  tags.append(element("span", labels[event.category] || event.column, "tag " + event.category));
  if (event.date) tags.append(element("span", event.date, "date tag"));
  const line = element("p", event.text);
  if (event.question && typeof makeHint === "function") line.append(makeHint("查看补充说明", event.question));
  card.append(tags, line);
  if (event.people.length) {
    const links = element("div", "", "event-links");
    links.append(...event.people.map(id => archiveLink(id)));
    card.append(links);
  }
  return card;
}

function enableTimeline() {
  const list = $("timeline-events");
  const input = $("timeline-search");
  const periods = $("timeline-period");
  const categories = $("timeline-categories");
  const reset = $("timeline-reset");
  let category = "all";
  let linked = linkedCharacter();
  if (!profileOf(linked)) linked = null;
  for (const period of new Set(namedReferences.map(event => event.time))) periods.add(new Option(period, period));
  for (const [id, label] of Object.entries(labels)) {
    const button = element("button", label, "control");
    button.type = "button";
    button.dataset.category = id;
    button.addEventListener("click", () => {
      category = id;
      render();
    });
    categories.append(button);
  }

  function render() {
    const query = normalize(input.value);
    const results = namedReferences.filter(event => {
      const categoryMatch = category === "all" || (category === "dated" ? event.date : event.category === category);
      return categoryMatch && (!periods.value || event.time === periods.value) &&
        (!linked || event.people.includes(linked)) &&
        (!query || normalize([event.text, event.question, event.time, event.column, event.date,
          ...event.people.flatMap(id => {
            const person = profileOf(id) || {};
            return [person.name_zh, person.true_name, person.public_name];
          })].join(" ")).includes(query));
    });
    const eras = new Map();
    for (const event of results) {
      if (!eras.has(event.era)) eras.set(event.era, new Map());
      const times = eras.get(event.era);
      if (!times.has(event.time)) times.set(event.time, []);
      times.get(event.time).push(event);
    }
    for (const button of categories.children) button.setAttribute("aria-pressed", String(button.dataset.category === category));
    $("timeline-count").textContent = (linked ? profileOf(linked).name_zh + " · " : "") +
      results.length + " / " + namedReferences.length + " 条事件 · " + results.filter(event => event.date).length + " 条有具体日期";
    reset.hidden = !(query || periods.value || category !== "all" || linked);
    list.replaceChildren();
    if (!results.length) list.append(element("p", "没有符合筛选条件的事件。", "muted panel"));
    for (const [era, times] of eras) {
      const region = element("section", "", "era");
      const entries = element("ol", "", "era-entries");
      for (const [time, events] of times) {
        const block = element("li", "", "time-block");
        const cards = element("div", "", "timeline-cards");
        cards.append(...events.map(eventCard));
        block.append(element("h3", time), cards);
        entries.append(block);
      }
      region.append(element("h2", era), entries);
      list.append(region);
    }
  }

  input.addEventListener("input", render);
  periods.addEventListener("change", render);
  reset.addEventListener("click", () => {
    input.value = periods.value = "";
    category = "all";
    linked = null;
    history.replaceState(null, "", location.pathname);
    render();
    input.focus();
  });
  render();
}

if ($("timeline-sheet")) renderSheet();
else enableTimeline();
