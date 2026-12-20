(function () {
  const data = window.shadowEarthTimeline;
  const table = document.getElementById("earth-sheet");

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

  const columns = ["阶段", "日", "时间", "事件", "出处"];
  const head = table.createTHead().insertRow();
  for (const name of columns) {
    const cell = el("th", name);
    cell.scope = "col";
    head.append(cell);
  }

  const body = table.createTBody();
  const groups = data.groups;
  groups.forEach((g, gi) => {
    const prev = groups[gi - 1];
    const startsEra = !prev || prev.era !== g.era;
    let eraSpan = 0;
    if (startsEra) {
      for (let k = gi; k < groups.length && groups[k].era === g.era; k++) eraSpan += groups[k].events.length;
    }
    g.events.forEach((event, ei) => {
      const row = body.insertRow();
      if (startsEra && ei === 0) {
        const th = el("th", g.era);
        th.scope = "rowgroup";
        th.rowSpan = eraSpan;
        if (!g.sub) th.colSpan = 2; // 该阶段没有按日细分，阶段格直接占两列
        row.append(th);
      }
      if (ei === 0 && g.sub) {
        const td = el("td", g.sub);
        td.rowSpan = g.events.length;
        td.className = "earth-day";
        row.append(td);
      }
      row.append(el("td", event.time, "earth-time"));
      const text = el("td");
      richText(text, event.text);
      row.append(text);
      const source = el("td");
      richText(source, event.source);
      row.append(source);
    });
  });
})();
