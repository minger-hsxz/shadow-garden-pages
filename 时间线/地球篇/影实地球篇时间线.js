(function () {
  const dataEarth = window.shadowEarthTimeline;
  const $ = id => document.getElementById(id);
  const earthAliases = {
    shadow: ["希德", "漆黑之骑士"],
    minoru: ["影野实", "时髦暴汉杀手"],
    alpha: ["阿尔法"],
    beta: ["贝塔", "夏目"],
    zeta: ["泽塔"],
    akane: ["西野茜", "茜", "初始的骑士"],
    mordred: ["莫德雷德"],
    "nishino-akira": ["西野明", "明为研究", "明散布", "明提到", "明否决", "明在某事件", "射杀明", "垂死的明"],
    saejima: ["冴岛悠代", "冴岛"],
    yuuka: ["悠香"],
    haitani: ["灰谷"],
    brutor: ["布鲁托尔"],
    "john-dog": ["狗约翰"],
  };
  const people = Object.keys(earthAliases).filter(id => profileOf(id));

  function mentioned(id, text) {
    return earthAliases[id].some(alias => text.includes(alias));
  }

  function el(tag, text, cls) {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  }

  // 支持 md 里的 [文字](链接)、`代码` 与 **加粗**
  function richText(parent, text) {
    const pattern = /\[([^\]]+)\]\(([^)]+)\)|`([^`]+)`|\*\*([^*]+)\*\*/g;
    let last = 0;
    let match;
    while ((match = pattern.exec(text))) {
      if (match.index > last) parent.append(text.slice(last, match.index));
      if (match[1]) {
        const a = el("a", match[1]);
        a.href = match[2];
        parent.append(a);
      } else if (match[3]) {
        parent.append(el("code", match[3]));
      } else {
        parent.append(el("strong", match[4]));
      }
      last = pattern.lastIndex;
    }
    if (last < text.length) parent.append(text.slice(last));
  }

  const groups = dataEarth.groups;
  const eras = [];
  for (const g of groups) if (!eras.includes(g.era)) eras.push(g.era);

  const search = $("earth-search");
  const period = $("earth-period");
  const reset = $("earth-reset");
  const list = $("earth-events");
  const count = $("earth-count");
  for (const era of eras) period.add(new Option(era, era));

  function sourceClass(source) {
    return source.indexOf("外") >= 0 ? "other" : "garden";
  }

  function card(event) {
    const article = el("article", "", "event well");
    const tags = el("div", "", "event-tags");
    tags.append(el("span", event.time, "date tag"));
    if (event.source && event.source !== "—") {
      const tag = el("span", "", "tag " + sourceClass(event.source));
      richText(tag, "出处：" + event.source);
      tags.append(tag);
    }
    const p = el("p");
    richText(p, event.text);
    article.append(tags, p);
    const ids = people.filter(id => mentioned(id, event.text));
    if (ids.length) {
      const links = el("div", "", "event-links");
      links.append(...ids.map(id => archiveLink(id)));
      article.append(links);
    }
    return article;
  }

  function render() {
    const query = normalize(search.value);
    let shown = 0;
    let total = 0;
    list.replaceChildren();
    for (const era of eras) {
      const eraGroups = groups.filter(g => g.era === era);
      const region = el("section", "", "era");
      const entries = el("ol", "", "era-entries");
      for (const g of eraGroups) {
        total += g.events.length;
        if (period.value && period.value !== era) continue;
        const events = g.events.filter(e => {
          const ids = people.filter(id => mentioned(id, e.text));
          const names = ids.map(id => profileOf(id).name_zh).join(" ");
          return !query || normalize([e.time, e.text, e.source, g.sub, g.era, names].join(" ")).includes(query);
        });
        if (!events.length) continue;
        shown += events.length;
        const block = el("li", "", "time-block");
        const cards = el("div", "", "timeline-cards");
        cards.append(...events.map(card));
        block.append(el("h3", g.sub || era), cards);
        entries.append(block);
      }
      if (entries.children.length) {
        region.append(el("h2", era), entries);
        list.append(region);
      }
    }
    count.textContent = shown + " / " + total + " 条事件";
    reset.hidden = !(query || period.value);
    if (!shown) list.append(el("p", "没有符合筛选条件的事件。", "muted panel"));
  }

  search.addEventListener("input", render);
  period.addEventListener("change", render);
  reset.addEventListener("click", () => {
    search.value = period.value = "";
    render();
    search.focus();
  });
  render();
})();
