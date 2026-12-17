(function () {
  "use strict";

  var data = window.begartaSevenSwords;
  if (!data) return;

  var $ = function (id) { return document.getElementById(id); };
  var state = {
    selectedSlot: 0,
    selectedPerson: data.slots[0] && data.slots[0].person ? data.slots[0].person : null,
    selectedSuccession: null
  };

  var KIND_LABEL = {
    holder: "就任",
    replace: "继任",
    from: "原位"
  };

  function person(id) {
    return id ? data.people[id] || null : null;
  }

  function findSuccession(id) {
    if (!id || !data.successions) return null;
    for (var i = 0; i < data.successions.length; i++) {
      if (data.successions[i].id === id) return data.successions[i];
    }
    return null;
  }

  function successionForPerson(personId) {
    if (!personId || !data.successions) return null;
    for (var i = 0; i < data.successions.length; i++) {
      var succ = data.successions[i];
      for (var j = 0; j < succ.steps.length; j++) {
        if (succ.steps[j].person === personId) return succ;
      }
    }
    return null;
  }

  function statusLabel(p) {
    if (!p) return "";
    if (p.status_key && data.status_labels[p.status_key]) {
      return data.status_labels[p.status_key];
    }
    return p.status || "";
  }

  function lastOf(succ) {
    if (!succ || !succ.steps.length) return null;
    return succ.steps[succ.steps.length - 1];
  }

  function polar(i, total, cx, cy, r) {
    var angle = (-Math.PI / 2) + (i / total) * Math.PI * 2;
    return {
      x: cx + Math.cos(angle) * r,
      y: cy + Math.sin(angle) * r
    };
  }

  function selectSlot(idx, personId, successionId) {
    state.selectedSlot = idx;
    state.selectedPerson = personId || null;
    state.selectedSuccession = successionId || null;
    if (personId && !successionId) {
      var s = successionForPerson(personId);
      if (s) state.selectedSuccession = s.id;
    }
    render();
  }

  function renderRound() {
    var stage = $("round-stage");
    var svg = stage.querySelector("svg");
    var nodesHost = $("seat-nodes");
    nodesHost.replaceChildren();
    svg.replaceChildren();

    var total = data.meta.seat_count || 7;
    var cx = 50;
    var cy = 50;
    var tableR = 28;
    var seatR = 38;

    var table = document.createElementNS(svg.namespaceURI, "circle");
    table.setAttribute("cx", String(cx));
    table.setAttribute("cy", String(cy));
    table.setAttribute("r", String(tableR));
    table.setAttribute("fill", "#15141e");
    table.setAttribute("stroke", "#8a7351");
    table.setAttribute("stroke-width", "0.6");
    svg.appendChild(table);

    var ring = document.createElementNS(svg.namespaceURI, "circle");
    ring.setAttribute("cx", String(cx));
    ring.setAttribute("cy", String(cy));
    ring.setAttribute("r", String(seatR));
    ring.setAttribute("fill", "none");
    ring.setAttribute("stroke", "#363143");
    ring.setAttribute("stroke-width", "0.35");
    ring.setAttribute("stroke-dasharray", "1.2 1.1");
    svg.appendChild(ring);

    for (var i = 0; i < total; i++) {
      var slot = data.slots[i] || { person: null };
      var succ = slot.succession ? findSuccession(slot.succession) : null;
      var p = succ ? person(lastOf(succ).person) : person(slot.person);
      var pos = polar(i, total, cx, cy, seatR);
      var isSel = state.selectedSlot === i;
      var stateClass = succ ? "succession" : (p ? (p.status_key || "known") : "unknown");

      var tick = document.createElementNS(svg.namespaceURI, "line");
      var inner = polar(i, total, cx, cy, tableR + 1.5);
      tick.setAttribute("x1", String(inner.x));
      tick.setAttribute("y1", String(inner.y));
      tick.setAttribute("x2", String(pos.x));
      tick.setAttribute("y2", String(pos.y));
      tick.setAttribute("stroke", isSel ? "#e5cb96" : "#363143");
      tick.setAttribute("stroke-width", isSel ? "0.55" : "0.3");
      svg.appendChild(tick);

      var node = document.createElement("div");
      node.className = "seat-node " + stateClass;
      node.style.left = pos.x + "%";
      node.style.top = pos.y + "%";

      var btn = document.createElement("button");
      btn.type = "button";
      btn.setAttribute("aria-pressed", String(isSel));

      var no = document.createElement("span");
      no.className = "seat-no";
      var name = document.createElement("span");
      name.className = "seat-name";
      var sub = document.createElement("span");
      sub.className = "seat-sub";

      if (succ) {
        var names = succ.steps.map(function (step) {
          var sp = person(step.person);
          return sp ? sp.name : step.person;
        });
        no.textContent = "教团圆桌";
        name.textContent = names.join(" → ");
        sub.textContent = "第10席先后 · 非七武剑席";
        btn.setAttribute("aria-label", "教团圆桌第10席时间线 " + names.join(" 到 "));
      } else if (p) {
        no.textContent = "判明";
        name.textContent = p.name;
        sub.textContent = statusLabel(p);
        btn.setAttribute("aria-label", p.name + " " + statusLabel(p));
      } else {
        no.textContent = "不明";
        name.textContent = "—";
        sub.textContent = "席次号未判明";
        btn.setAttribute("aria-label", "尚未判明的成员位");
      }

      btn.appendChild(no);
      if (!succ && p && p.icon) {
        var img = document.createElement("img");
        img.src = p.icon;
        img.alt = "";
        btn.appendChild(img);
      }
      btn.appendChild(name);
      btn.appendChild(sub);

      btn.addEventListener("click", (function (idx, pid, sid) {
        return function () {
          selectSlot(idx, pid, sid);
        };
      })(i, succ ? lastOf(succ).person : (slot.person || null), succ ? succ.id : null));

      node.appendChild(btn);
      nodesHost.appendChild(node);
    }
  }

  function renderPersonDetail(box, p) {
    var name = document.createElement("h3");
    name.textContent = p.name;
    box.appendChild(name);

    var jp = document.createElement("p");
    jp.className = "person-jp";
    jp.textContent = p.name_jp;
    box.appendChild(jp);

    if (p.true_name) {
      var tn = document.createElement("p");
      tn.className = "true-name";
      tn.textContent = p.true_name;
      box.appendChild(tn);
    }

    var tags = document.createElement("div");
    tags.className = "tags";
    (p.tags || []).forEach(function (t) {
      var tag = document.createElement("span");
      tag.className = "tag";
      tag.textContent = t;
      tags.appendChild(tag);
    });
    box.appendChild(tags);

    if (p.status) {
      var st = document.createElement("p");
      st.className = "status" + (p.status_key ? " " + p.status_key : "");
      st.textContent = p.status;
      box.appendChild(st);
    }

    var sum = document.createElement("p");
    sum.className = "summary";
    sum.textContent = p.summary;
    box.appendChild(sum);

    if (p.profile_id) {
      var link = document.createElement("a");
      link.href = "../../角色设定卡/影实角色档案.html#" + new URLSearchParams({ 角色: p.profile_id });
      link.textContent = "角色档案 ↗";
      link.style.display = "inline-block";
      link.style.marginTop = "10px";
      link.style.fontSize = "13px";
      box.appendChild(link);
    }

    if (p.id === "sergei" || p.id === "hikaye") {
      var round = document.createElement("a");
      round.href = "../圆桌骑士/影实圆桌骑士.html";
      round.textContent = "圆桌骑士席次 ↗";
      round.style.display = "inline-block";
      round.style.marginTop = "8px";
      round.style.marginLeft = p.profile_id ? "12px" : "0";
      round.style.fontSize = "13px";
      box.appendChild(round);
    }
  }

  function renderAside() {
    var box = $("aside-body");
    box.replaceChildren();

    var title = document.createElement("h2");
    title.textContent = "详情";
    box.appendChild(title);

    var succ = state.selectedSuccession ? findSuccession(state.selectedSuccession) : null;
    if (succ && (!state.selectedPerson || successionForPerson(state.selectedPerson))) {
      var blurb = document.createElement("p");
      blurb.className = "summary";
      blurb.textContent = succ.blurb || succ.title;
      box.appendChild(blurb);
      box.appendChild(buildTimeline(succ));

      var p = person(state.selectedPerson);
      if (p) {
        var h = document.createElement("h3");
        h.textContent = "当前选中";
        box.appendChild(h);
        renderPersonDetail(box, p);
      }
      return;
    }

    var alone = person(state.selectedPerson);
    if (!alone) {
      var empty = document.createElement("p");
      empty.className = "empty-hint";
      empty.textContent =
        "该位成员尚未判明。七武剑共七人，目前仅记下部分人物；与圆桌一样，名单本来也不齐。";
      box.appendChild(empty);
      return;
    }
    renderPersonDetail(box, alone);
  }

  function buildTimeline(succ) {
    var ol = document.createElement("ol");
    ol.className = "tl";
    succ.steps.forEach(function (step, index) {
      var li = document.createElement("li");
      if (state.selectedPerson === step.person) li.setAttribute("aria-current", "true");

      var when = document.createElement("span");
      when.className = "tl-when";
      when.textContent = step.when || ("第 " + (index + 1) + " 任");
      li.appendChild(when);

      var kind = document.createElement("span");
      kind.className = "kind";
      kind.textContent = KIND_LABEL[step.kind] || step.kind;
      li.appendChild(kind);

      var role = document.createElement("div");
      role.className = "tl-role";
      if (step.person) {
        var p = person(step.person);
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "linkish";
        btn.textContent = p ? p.name : step.person;
        btn.addEventListener("click", function () {
          state.selectedPerson = step.person;
          state.selectedSuccession = succ.id;
          var idx = data.slots.findIndex(function (s) { return s.succession === succ.id; });
          if (idx >= 0) state.selectedSlot = idx;
          render();
        });
        role.appendChild(btn);
        var roleText = document.createElement("span");
        roleText.textContent = " · " + step.role;
        role.appendChild(roleText);
        if (p) {
          var st = document.createElement("span");
          st.className = "tl-status " + (p.status_key || "");
          st.textContent = statusLabel(p);
          role.appendChild(st);
        }
      } else {
        role.textContent = step.role;
      }
      li.appendChild(role);

      if (step.note) {
        var note = document.createElement("p");
        note.className = "note";
        note.textContent = step.note;
        li.appendChild(note);
      }
      ol.appendChild(li);
    });
    return ol;
  }

  function renderSuccession() {
    var host = $("succession-timeline");
    if (!host) return;
    host.replaceChildren();
    (data.successions || []).forEach(function (succ) {
      var card = document.createElement("article");
      card.className = "panel tl-card";
      var h = document.createElement("h3");
      h.textContent = succ.title;
      card.appendChild(h);
      if (succ.blurb) {
        var b = document.createElement("p");
        b.className = "tl-blurb";
        b.textContent = succ.blurb;
        card.appendChild(b);
      }
      card.appendChild(buildTimeline(succ));
      host.appendChild(card);
    });
  }

  function renderRoster() {
    var host = $("roster");
    host.replaceChildren();
    var ids = data.roster_ids || Object.keys(data.people);
    ids.forEach(function (id) {
      var p = data.people[id];
      if (!p) return;
      var art = document.createElement("article");
      art.className = "panel";
      art.setAttribute("aria-current", String(state.selectedPerson === id));
      art.tabIndex = 0;
      art.addEventListener("click", function () {
        var idx = data.slots.findIndex(function (s) { return s.person === id; });
        selectSlot(idx >= 0 ? idx : state.selectedSlot, id, null);
      });

      var h = document.createElement("h3");
      h.textContent = p.name;
      art.appendChild(h);

      var jp = document.createElement("div");
      jp.className = "jp";
      jp.textContent = p.name_jp;
      art.appendChild(jp);

      var st = document.createElement("div");
      st.className = "st" + (p.status_key ? " " + p.status_key : "");
      st.textContent = statusLabel(p);
      art.appendChild(st);

      var sum = document.createElement("p");
      sum.textContent = p.summary;
      art.appendChild(sum);

      host.appendChild(art);
    });
  }

  function renderMeta() {
    $("pending-note").innerHTML =
      "<strong>未齐全：</strong>" + data.meta.pending_note;
    $("scope-note").textContent = data.meta.scope_note;
    $("spoiler-note").textContent = data.meta.spoiler_note;

    var gaps = $("gaps-list");
    gaps.replaceChildren();
    (data.gaps || []).forEach(function (g) {
      var li = document.createElement("li");
      li.textContent = g;
      gaps.appendChild(li);
    });
  }

  function render() {
    renderRound();
    renderAside();
    renderRoster();
    renderSuccession();
  }

  renderMeta();
  render();
})();
