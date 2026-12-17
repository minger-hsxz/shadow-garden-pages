const {head, departments, charts, edges} = data.network;
const people = [head, ...departments.flatMap(d => [d.head, ...d.members, ...(d.squad || [])])];
const name = id => data.characters[id].name_zh;
const selector = $("network-person");
const graph = $("network-graph");
const canvas = $("network-lines");
const dialog = $("edge-dialog");
const color = {organization: "#e5cb96", healing: "#a6d7c1", interaction: "#bda7f7"};
const categories = {organization: "隶属", healing: "治疗", interaction: "互动"};
let selected = people.includes(linkedCharacter()) ? linkedCharacter() : null;
let category = "all";
let visibleEdges = [];
let strokes = [];
let hoveredStroke = "";

function personButton(id, role = "") {
  const button = element("button", "", "network-card");
  button.type = "button";
  button.dataset.person = id;
  const caption = element("span", name(id), "card-name");
  if (role) caption.append(element("small", role, "card-note"));
  button.append(avatar(id), caption);
  button.addEventListener("click", () => showPerson(id, true));
  return button;
}

function buildOrganization() {
  const leader = element("div", "", "org-root");
  leader.append(element("h2", "总指挥"), personButton(head));
  const grid = element("div", "", "org-grid card-grid");
  for (const dept of departments) {
    const card = element("section", "", "panel org-group");
    card.append(element("h3", dept.name), personButton(dept.head));
    if (dept.members.length) {
      const members = element("div", "", "org-members");
      members.append(...dept.members.map(id => personButton(id)));
      card.append(members);
    }
    if (dept.squad) {
      const squad = element("div", "", "squad");
      squad.append(element("p", dept.squad_name));
      const members = element("div", "", "org-members");
      members.append(...dept.squad.map((id, index) => personButton(id, index === 0 ? "队长" : "")));
      squad.append(members);
      card.append(squad);
    }
    grid.append(card);
  }
  $("network-org").append(leader, grid);
}

function other(edge) {
  return edge.from === selected ? edge.to : edge.from;
}

function personEdges() {
  return edges.filter(edge => edge.from === selected || edge.to === selected);
}

function renderFilters(all) {
  const filter = $("network-filters");
  filter.replaceChildren();
  for (const [id, label] of [["all", "全部"], ...Object.entries(categories)]) {
    const amount = id === "all" ? all.length : all.filter(edge => edge.category === id).length;
    const button = element("button", label + " " + amount, "control");
    button.type = "button";
    button.dataset.category = id;
    button.setAttribute("aria-pressed", String(category === id));
    if (id !== "all") button.style.color = color[id];
    button.addEventListener("click", () => {
      category = id;
      renderNetwork();
      filter.querySelector('[data-category="' + id + '"]').focus();
    });
    filter.append(button);
  }
}

function detailRow(edge) {
  const item = element("li");
  const prefix = element("b", categories[edge.category] + " · ");
  prefix.style.color = color[edge.category];
  item.append(prefix, name(edge.from), edge.mutual ? " ↔ " : " → ",
    name(edge.to), "　", edge.label);
  const original = element("button", "看原文", "edge-text-button");
  original.type = "button";
  original.setAttribute("aria-label", "查看" + name(edge.from) + "与" + name(edge.to) + "的官网原文");
  original.addEventListener("click", () => showWords([edge]));
  item.append(original);
  return item;
}

function showWords(rows) {
  const first = rows[0];
  $("edge-title").textContent = name(first.from) + (first.mutual ? " ↔ " : " → ") + name(first.to);
  const quotes = $("edge-quotes");
  quotes.replaceChildren();
  for (const edge of rows) {
    const entry = element("li");
    entry.append(element("p", edge.original_kind || "手游官网关系图原文", "muted small"));
    if (edge.original) {
      const japanese = element("p", edge.original, "japanese");
      japanese.lang = "ja";
      entry.append(japanese);
    } else {
      entry.append(element("p", "可在图上查看该箭头。", "muted"));
    }
    const link = element("a", "打开日文原图 ↗");
    link.href = "../手游官网关系图/" + (edge.chart || "组内关系图") + ".jpg";
    link.target = "_blank";
    link.rel = "noopener";
    entry.append(element("p", "中文释义 · " + edge.label), link);
    quotes.append(entry);
  }
  if (!dialog.open) dialog.showModal();
}

function renderNetwork() {
  const all = personEdges();
  renderFilters(all);
  visibleEdges = all.filter(edge => category === "all" || edge.category === category);
  hoveredStroke = "";
  const neighbors = Array.from(new Set(visibleEdges.map(other))).sort((a, b) => people.indexOf(a) - people.indexOf(b));
  const midpoint = Math.ceil(neighbors.length / 2);
  $("network-left").replaceChildren(...neighbors.slice(0, midpoint).map(id => personButton(id)));
  $("network-right").replaceChildren(...neighbors.slice(midpoint).map(id => personButton(id)));
  const center = element("div", "", "hub-person");
  center.append(avatar(selected), element("b", name(selected)));
  $("network-center").replaceChildren(center);
  $("network-empty").hidden = neighbors.length > 0;
  const details = $("network-details");
  details.replaceChildren();
  for (const id of neighbors) {
    const rows = visibleEdges.filter(edge => other(edge) === id);
    const item = element("details", "", "well");
    item.open = neighbors.length <= 5;
    const summary = element("summary", name(id));
    summary.append(element("span", rows.length + " 条关系"));
    const list = element("ul");
    list.append(...rows.map(detailRow));
    item.append(summary, list);
    details.append(item);
  }
  requestAnimationFrame(draw);
}

function drawArrow(context, x, y, angle) {
  context.beginPath();
  context.moveTo(x, y);
  context.lineTo(x - 7 * Math.cos(angle - .43), y - 7 * Math.sin(angle - .43));
  context.lineTo(x - 7 * Math.cos(angle + .43), y - 7 * Math.sin(angle + .43));
  context.closePath();
  context.fill();
}

function draw() {
  if (!selected || $("network-focus").hidden) return;
  const view = graph.getBoundingClientRect();
  const center = $("network-center").getBoundingClientRect();
  const scale = window.devicePixelRatio || 1;
  canvas.width = Math.round(view.width * scale);
  canvas.height = Math.round(view.height * scale);
  const context = canvas.getContext("2d");
  context.scale(scale, scale);
  strokes = [];
  for (const button of graph.querySelectorAll(".network-card")) {
    const id = button.dataset.person;
    const node = button.getBoundingClientRect();
    const left = node.right < center.left;
    const rows = visibleEdges.filter(edge => other(edge) === id);
    const grouped = new Map();
    for (const edge of rows) {
      const direction = edge.mutual ? "both" : edge.from === selected ? "out" : "in";
      const key = id + "-" + edge.category + "-" + direction;
      if (!grouped.has(key)) grouped.set(key, []);
      grouped.get(key).push(edge);
    }
    Array.from(grouped).forEach(([key, group], index) => {
      const type = group[0].category;
      const startX = (left ? center.left : center.right) - view.left;
      const endX = (left ? node.right : node.left) - view.left;
      const offset = (index - (grouped.size - 1) / 2) * 6;
      const startY = center.top + center.height / 2 - view.top + offset;
      const endY = node.top + node.height / 2 - view.top + offset;
      const midX = (startX + endX) / 2;
      const path = new Path2D();
      path.moveTo(startX, startY);
      path.bezierCurveTo(midX, startY, midX, endY, endX, endY);
      context.strokeStyle = context.fillStyle = color[type];
      context.lineWidth = key === hoveredStroke ? 2.5 : 1.2;
      context.globalAlpha = key === hoveredStroke ? 1 : .72;
      context.stroke(path);
      strokes.push({key, path, group});
      if (group.some(edge => edge.mutual || edge.from === selected)) drawArrow(context, endX, endY, left ? Math.PI : 0);
      if (group.some(edge => edge.mutual || edge.to === selected)) drawArrow(context, startX, startY, left ? 0 : Math.PI);
    });
  }
}

function strokeAt(event) {
  const box = canvas.getBoundingClientRect();
  const x = event.clientX - box.left;
  const y = event.clientY - box.top;
  const context = canvas.getContext("2d");
  context.save();
  context.setTransform(1, 0, 0, 1, 0, 0);
  let found;
  for (const width of [3, 6, 10, 14]) {
    context.lineWidth = width;
    found = strokes.find(stroke => context.isPointInStroke(stroke.path, x, y));
    if (found) break;
  }
  context.restore();
  return found;
}

canvas.addEventListener("pointermove", event => {
  const key = strokeAt(event)?.key || "";
  if (key === hoveredStroke) return;
  hoveredStroke = key;
  canvas.style.cursor = key ? "pointer" : "";
  draw();
});
canvas.addEventListener("pointerleave", () => {
  if (!hoveredStroke) return;
  hoveredStroke = "";
  canvas.style.cursor = "";
  draw();
});
canvas.addEventListener("click", event => {
  const stroke = strokeAt(event);
  if (stroke) showWords(stroke.group);
});

function showOrganization() {
  $("network-org").hidden = false;
  $("network-focus").hidden = true;
  $("network-org-button").setAttribute("aria-pressed", "true");
  $("network-person-button").setAttribute("aria-pressed", "false");
  $("network-original").hidden = true;
  selector.value = "";
  history.replaceState(null, "", location.pathname);
}

function showPerson(id, focus = false) {
  selected = id;
  selector.value = id;
  $("network-org").hidden = true;
  $("network-focus").hidden = false;
  $("network-org-button").setAttribute("aria-pressed", "false");
  $("network-person-button").setAttribute("aria-pressed", "true");
  const title = $("network-title");
  title.textContent = name(id) + " 的关系图";
  $("network-subtitle").textContent = data.characters[id].department || "";
  $("network-profile").href = archiveLink(id).href;
  const original = $("network-original");
  original.hidden = !charts[id];
  if (charts[id]) original.href = "../手游官网关系图/" + charts[id] + ".jpg";
  history.replaceState(null, "", characterHash(id));
  renderNetwork();
  if (focus) title.focus();
}

for (const id of people) selector.add(new Option(name(id), id));
selector.addEventListener("change", () => selector.value ? showPerson(selector.value) : showOrganization());
$("network-org-button").addEventListener("click", showOrganization);
$("network-person-button").addEventListener("click", () => showPerson(selected || "iota"));
new ResizeObserver(draw).observe(graph);
buildOrganization();
if (selected) showPerson(selected);
else showOrganization();
