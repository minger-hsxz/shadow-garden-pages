(function () {
  const data = window.shadowEarthTimeline;
  const $ = id => document.getElementById(id);
  const normalize = s => String(s || "").toLowerCase().replace(/\s+/g, "");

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

  const groups = data.groups;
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
        const events = g.events.filter(e =>
          !query || normalize([e.time, e.text, e.source, g.sub, g.era].join(" ")).includes(query));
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
