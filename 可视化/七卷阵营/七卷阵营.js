const $ = id => document.getElementById(id);
const graph = $("graph");
const factions = window.vol7Factions;
const portraits = {暗影:"shadow", "阿尔法／桔梗":"alpha", 贝塔:"beta", 伊普西龙:"epsilon", 贝阿朵莉丝:"beatrix"};
function make(tag, text) {
  const el = document.createElement(tag);
  el.textContent = text;
  return el;
}

function render() {
  const f = factions.find(item => "#" + item.id === location.hash) || factions[0];
  for (const b of $("faction-tabs").children) b.setAttribute("aria-pressed", b.dataset.id === f.id);
  graph.style.setProperty("--tint", f.accent);
  $("title").textContent = f.name;
  $("crest").textContent = f.crestNote;
  $("summary").textContent = f.summary;
  const note = $("note");
  note.hidden = !f.note;
  note.textContent = f.note || "";
  const cols = Math.max(...f.nodes.map(n => n.pos[0])) + 1;
  const rows = Math.max(...f.nodes.map(n => n.pos[1])) + 1;
  const svg = graph.querySelector("svg");
  graph.replaceChildren(svg);
  svg.replaceChildren();
  svg.setAttribute("viewBox","0 0 " + cols + " " + rows);
  svg.setAttribute("preserveAspectRatio","none");
  graph.style.height = rows * 122 + "px";
  const cards = f.nodes.map(({name,role,pos:[x,y]},i) => {
    const card = make("button","");
    card.className = "network-card";
    const node = make("div","");
    node.className = "person";
    node.style.left = x/cols*100 + "%";
    node.style.top = (y+.5)/rows*100 + "%";
    node.style.width = "min(164px, calc(" + 200/cols + "% - 6px))";
    if (portraits[name]) {
      const img = new Image();
      img.src = "../../角色设定卡/assets/mog/" + portraits[name] + "-icon.webp";
      img.alt = "";
      img.className = "avatar";
      card.append(img);
    }
    const caption = make("span",name);
    caption.className = "card-name";
    const note = make("small",role);
    note.className = "card-note";
    caption.append(note);
    card.append(caption);
    card.onclick = () => select(selected === i ? -1 : i);
    node.append(card);
    const identity = f.edges.find(([a,,type]) => a === i && type === "真身");
    const id = portraits[identity ? f.nodes[identity[1]].name : name];
    if (id) {
      const link = make("a","档案 ↗");
      link.href = "../../角色设定卡/影实角色档案.html#" + new URLSearchParams({角色:id});
      link.setAttribute("aria-label","查看" + name + "的角色档案");
      link.target = "_blank";
      link.rel = "noopener";
      node.append(link);
    }
    graph.append(node);
    return card;
  });
  const lines = f.edges.map(([a,b,type]) => {
    const line = document.createElementNS(svg.namespaceURI,"polyline");
    const points = [];
    [a,b].forEach((id,i) => {
      const [x,y] = f.nodes[id].pos;
      points.push([x, y+.5]);
    });
    // 同父同母的兄弟共用分支，避免交叉连线。
    if (f.id === "ototo" && a < 2 && (b === 3 || b === 4)) {
      points.splice(1,0,[2,.5],[2,1],[points[1][0],1]);
    }
    line.setAttribute("points",points.map(p => p.join(",")).join(" "));
    line.setAttribute("class",type || "亲子");
    svg.append(line);
    return line;
  });
  let selected;
  function select(index) {
    selected = index;
    const all = index < 0;
    const active = new Set([index]);
    $("focus-title").textContent = all ? "人物关系" : f.nodes[index].name;
    $("reset").hidden = all;
    $("relations").replaceChildren();
    const label = i => f.nodes[i].name === "未知" ? f.nodes[i].role : f.nodes[i].name;
    f.edges.forEach(([a,b,type="亲子"],i) => {
      const show = all || a === index || b === index;
      lines[i].classList.toggle("dim", !show);
      if (!show) return;
      active.add(a);
      active.add(b);
      const item = make("li",label(a));
      const tag = make("small",type);
      tag.className = type;
      item.append(tag,label(b));
      $("relations").append(item);
    });
    if (!$("relations").childElementCount) $("relations").append(make("li","原图未标明直接关系。"));
    cards.forEach((card,i) => {
      card.setAttribute("aria-pressed",i === index);
      card.classList.toggle("dim",!all && !active.has(i));
    });
  }
  $("reset").onclick = () => select(-1);
  select(-1);
}

for (const f of factions) {
  const button = make("button",f.name);
  button.className = "control";
  button.dataset.id = f.id;
  const crest = new Image();
  crest.src = "assets/" + f.id + ".png";
  crest.alt = "";
  button.prepend(crest);
  button.onclick = () => {
    history.replaceState(null,"","#"+f.id);
    render();
  };
  $("faction-tabs").append(button);
}
window.addEventListener("hashchange",render);
render();
