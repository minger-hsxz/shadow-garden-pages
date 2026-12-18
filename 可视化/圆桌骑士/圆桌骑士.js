(function () {
  "use strict";

  var data = window.knightsOfRounds;
  if (!data) return;

  var $ = function (id) { return document.getElementById(id); };
  var state = {
    view: "round",
    eraId: data.eras[0].id,
    selectedSeat: 5,
    selectedPerson: null
  };

  var KIND_LABEL = {
    from: "原位",
    holder: "就任",
    promotion: "升席",
    replace: "替换",
    unknown: "不明",
    vacant: "空席",
    candidate: "候补"
  };

  function person(id) {
    return id ? data.people[id] || null : null;
  }

  function era() {
    return data.eras.find(function (e) { return e.id === state.eraId; }) || data.eras[0];
  }

  function knownSeat(n) {
    return data.known_seats.find(function (s) { return s.seat === n; });
  }

  function succession(n) {
    return data.successions.find(function (s) { return s.seat === n; }) || null;
  }

  function seatLabel(n, eraObj) {
    var note = (eraObj.seat_notes && eraObj.seat_notes[n]) || "";
    var inSnapshot = Object.prototype.hasOwnProperty.call(eraObj.seats, n);

    if (eraObj.id !== "known" && !inSnapshot) {
      return { name: "—", sub: "未纳入本快照", state: "unknown", personId: null };
    }

    if (inSnapshot) {
      var v = eraObj.seats[n];
      if (v === "__vacant__") return { name: "空席", sub: note || "空席", state: "vacant", personId: null };
      if (v === null) return { name: "不明", sub: note || "现任不明", state: "unknown", personId: null };
      var p = person(v);
      return {
        name: p ? p.name : v,
        sub: note || (p && p.tags[0]) || "",
        state: "known",
        personId: v
      };
    }

    var ks = knownSeat(n);
    if (!ks) return { name: "—", sub: "", state: "unknown", personId: null };
    if (ks.state === "vacant") return { name: "空席", sub: "空席", state: "vacant", personId: null };
    if (ks.state === "unknown") return { name: "不明", sub: "未公开", state: "unknown", personId: null };
    if (ks.state === "vacated_by_known") {
      return {
        name: "不明",
        sub: ks.change_hint || "原主已知",
        state: "unknown",
        personId: null
      };
    }
    var holder = person(ks.holder);
    return {
      name: holder ? holder.name : "—",
      sub: ks.change_hint || (holder && holder.tags[0]) || "",
      state: "known",
      personId: ks.holder
    };
  }

  function polar(i, total, cx, cy, r) {
    var angle = (-Math.PI / 2) + (i / total) * Math.PI * 2;
    return {
      x: cx + Math.cos(angle) * r,
      y: cy + Math.sin(angle) * r
    };
  }

  function renderEraTabs() {
    var tabs = $("era-tabs");
    tabs.replaceChildren();
    data.eras.forEach(function (e) {
      var btn = document.createElement("button");
      btn.type = "button";
      btn.className = "control";
      btn.textContent = e.name;
      btn.dataset.id = e.id;
      btn.setAttribute("aria-pressed", String(e.id === state.eraId));
      btn.addEventListener("click", function () {
        state.eraId = e.id;
        if (e.highlight && e.highlight.length) state.selectedSeat = e.highlight[0];
        render();
      });
      tabs.appendChild(btn);
    });
  }

  function renderViewTabs() {
    document.querySelectorAll("[data-view]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.dataset.view === state.view));
    });
  }

  function renderRound() {
    var stage = $("round-stage");
    var eraObj = era();
    $("era-title").textContent = eraObj.name;
    $("era-blurb").textContent = eraObj.blurb;

    var svg = stage.querySelector("svg");
    var nodesHost = $("seat-nodes");
    nodesHost.replaceChildren();
    svg.replaceChildren();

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

    var highlight = eraObj.highlight || [];

    for (var i = 0; i < 12; i++) {
      var n = i + 1;
      var pos = polar(i, 12, cx, cy, seatR);
      var info = seatLabel(n, eraObj);
      var isHl = highlight.indexOf(n) !== -1;
      var isSel = state.selectedSeat === n;

      var tick = document.createElementNS(svg.namespaceURI, "line");
      var inner = polar(i, 12, cx, cy, tableR + 1.5);
      tick.setAttribute("x1", String(inner.x));
      tick.setAttribute("y1", String(inner.y));
      tick.setAttribute("x2", String(pos.x));
      tick.setAttribute("y2", String(pos.y));
      tick.setAttribute("stroke", isHl || isSel ? "#e5cb96" : "#363143");
      tick.setAttribute("stroke-width", isHl || isSel ? "0.55" : "0.3");
      svg.appendChild(tick);

      var node = document.createElement("div");
      node.className = "seat-node " + info.state + (isHl ? " hl" : "");
      node.style.left = pos.x + "%";
      node.style.top = pos.y + "%";

      var btn = document.createElement("button");
      btn.type = "button";
      btn.setAttribute("aria-pressed", String(isSel));
      btn.setAttribute("aria-label", "第" + n + "席 " + info.name);

      var no = document.createElement("span");
      no.className = "seat-no";
      no.textContent = "第" + n + "席";
      btn.appendChild(no);

      if (info.personId && person(info.personId) && person(info.personId).icon) {
        var img = document.createElement("img");
        img.src = person(info.personId).icon;
        img.alt = "";
        btn.appendChild(img);
      }

      var name = document.createElement("span");
      name.className = "seat-name";
      name.textContent = info.name;
      btn.appendChild(name);

      if (info.sub) {
        var sub = document.createElement("span");
        sub.className = "seat-sub";
        sub.textContent = info.sub;
        btn.appendChild(sub);
      }

      btn.addEventListener("click", (function (seat, pid) {
        return function () {
          state.selectedSeat = seat;
          state.selectedPerson = pid;
          renderAside();
          renderRound();
        };
      })(n, info.personId));

      node.appendChild(btn);
      nodesHost.appendChild(node);
    }
  }

  function renderSuccessionGrid() {
    var grid = $("succession-grid");
    grid.replaceChildren();
    data.successions.forEach(function (succ) {
      var card = document.createElement("article");
      card.className = "panel succ-card";
      var h = document.createElement("h3");
      h.textContent = succ.title;
      card.appendChild(h);
      card.appendChild(buildChain(succ));
      card.addEventListener("click", function () {
        state.selectedSeat = succ.seat;
        var last = succ.steps[succ.steps.length - 1];
        state.selectedPerson = last && last.person ? last.person : null;
        state.view = "round";
        var focusEra = data.eras.find(function (e) {
          return e.chain_focus === succ.seat || (e.highlight && e.highlight.indexOf(succ.seat) !== -1);
        });
        if (focusEra) state.eraId = focusEra.id;
        render();
      });
      grid.appendChild(card);
    });
  }

  function profileHref(profileId) {
    return "../../角色设定卡/影实角色档案.html#" + new URLSearchParams({ 角色: profileId });
  }

  function buildChain(succ) {
    var ul = document.createElement("ul");
    ul.className = "chain";
    succ.steps.forEach(function (step) {
      var li = document.createElement("li");
      var kind = document.createElement("span");
      kind.className = "kind";
      kind.textContent = KIND_LABEL[step.kind] || step.kind;
      li.appendChild(kind);

      var role = document.createElement("span");
      role.className = "role";
      var p = step.person ? person(step.person) : null;
      var displayName = (p && p.name) || step.name || step.person || null;
      var profileId = (p && p.profile_id) || step.profile_id || null;

      if (displayName) {
        if (profileId) {
          var a = document.createElement("a");
          a.className = "linkish";
          a.href = profileHref(profileId);
          a.textContent = displayName;
          a.addEventListener("click", function (ev) {
            ev.stopPropagation();
          });
          role.appendChild(a);
        } else if (step.person) {
          var btn = document.createElement("button");
          btn.type = "button";
          btn.className = "linkish";
          btn.textContent = displayName;
          btn.addEventListener("click", function (ev) {
            ev.stopPropagation();
            state.selectedPerson = step.person;
            state.selectedSeat = succ.seat;
            if (state.view === "succession") {
              state.view = "round";
              render();
            } else {
              renderAside();
            }
          });
          role.appendChild(btn);
        } else {
          role.appendChild(document.createTextNode(displayName));
        }
        if (step.role) {
          role.appendChild(document.createTextNode(" · " + step.role));
        }
      } else {
        role.textContent = step.role;
      }
      li.appendChild(role);

      if (step.note) {
        var note = document.createElement("span");
        note.className = "note";
        note.textContent = step.note;
        li.appendChild(note);
      }
      ul.appendChild(li);
    });
    return ul;
  }

  function renderAside() {
    var box = $("aside-body");
    box.replaceChildren();

    var n = state.selectedSeat;
    var title = document.createElement("h2");
    title.textContent = "第" + n + "席";
    box.appendChild(title);

    var ks = knownSeat(n);
    if (ks && ks.change_hint) {
      var hint = document.createElement("p");
      hint.className = "status";
      hint.textContent = ks.change_hint;
      box.appendChild(hint);
    }

    var pid = state.selectedPerson;
    if (!pid && ks && ks.holder) pid = ks.holder;
    var p = person(pid);

    if (p) {
      var name = document.createElement("h3");
      name.textContent = p.name;
      box.appendChild(name);
      var jp = document.createElement("p");
      jp.className = "person-jp";
      jp.textContent = p.name_jp;
      box.appendChild(jp);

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
        st.className = "status";
        st.textContent = p.status;
        box.appendChild(st);
      }

      var sum = document.createElement("p");
      sum.className = "summary";
      sum.textContent = p.summary;
      box.appendChild(sum);

      if (p.profile_id) {
        var link = document.createElement("a");
        link.href = profileHref(p.profile_id);
        link.textContent = "角色档案 ↗";
        link.style.display = "inline-block";
        link.style.marginTop = "10px";
        link.style.fontSize = "13px";
        box.appendChild(link);
      }
    } else {
      var empty = document.createElement("p");
      empty.className = "empty-hint";
      if (ks && ks.state === "vacant") {
        empty.textContent = "空席；另有第 12 席候补（杰诺／多艾姆／月丹）。";
      } else if (ks && ks.state === "vacated_by_known") {
        empty.textContent = "原主已知（芬里尔 → 卢斯兰），现任未公开。";
      } else {
        empty.textContent = "该席就任者尚未在情报站汇总中公开。后续将依据《七影列传》等补全。";
      }
      box.appendChild(empty);
    }

    var succ = succession(n);
    if (succ) {
      var h = document.createElement("h3");
      h.textContent = "历代／变动";
      box.appendChild(h);
      box.appendChild(buildChain(succ));
    }
  }

  function renderNameOnly() {
    var host = $("name-only");
    host.replaceChildren();
    data.name_only.forEach(function (item) {
      var art = document.createElement("article");
      art.className = "panel";
      var h = document.createElement("h3");
      h.textContent = item.name;
      art.appendChild(h);
      var jp = document.createElement("div");
      jp.className = "jp";
      var jpBits = [item.name_jp];
      if (item.alias && item.alias.length) jpBits.push("又称 " + item.alias.join("／"));
      if (item.myth) jpBits.push(item.myth);
      jp.textContent = jpBits.join(" · ");
      art.appendChild(jp);
      var p = document.createElement("p");
      p.textContent = item.note;
      art.appendChild(p);
      if (item.profile_id) {
        var nameLink = document.createElement("a");
        nameLink.href = profileHref(item.profile_id);
        nameLink.textContent = "角色档案 ↗";
        nameLink.style.display = "inline-block";
        nameLink.style.marginTop = "8px";
        nameLink.style.fontSize = "13px";
        art.appendChild(nameLink);
      }
      host.appendChild(art);
    });
  }

  function renderCandidates() {
    var host = $("candidates");
    if (!host || !data.candidates) return;
    host.replaceChildren();
    data.candidates.forEach(function (item) {
      var art = document.createElement("article");
      art.className = "panel";
      var h = document.createElement("h3");
      h.textContent = item.name;
      art.appendChild(h);
      var jp = document.createElement("div");
      jp.className = "jp";
      jp.textContent = item.name_jp + (item.seat_hint ? " · " + item.seat_hint : "");
      art.appendChild(jp);
      var p = document.createElement("p");
      p.textContent = item.note;
      art.appendChild(p);
      if (item.profile_id) {
        var link = document.createElement("a");
        link.href = profileHref(item.profile_id);
        link.textContent = "角色档案 ↗";
        link.style.display = "inline-block";
        link.style.marginTop = "8px";
        link.style.fontSize = "13px";
        art.appendChild(link);
      }
      host.appendChild(art);
    });
  }

  function renderMeta() {
    var sources =
      '来源：<a href="' + data.meta.source_url + '" target="_blank" rel="noopener">' +
      data.meta.source_label + "</a>（站方更新 " + data.meta.source_updated + "）";
    if (data.meta.wiki_url) {
      sources +=
        ' · <a href="' + data.meta.wiki_url + '" target="_blank" rel="noopener">' +
        (data.meta.wiki_label || "中文维基") + "</a>";
    }
    $("pending-note").innerHTML =
      "<strong>待补全：</strong>" + data.meta.pending_note + " " + sources + "。";
    $("scope-note").textContent = data.meta.scope_note;
    $("spoiler-note").textContent = data.meta.spoiler_note;
    var naming = $("naming-note");
    if (naming && data.meta.naming_note) {
      naming.textContent = data.meta.naming_note;
    }
  }

  function render() {
    renderViewTabs();
    renderEraTabs();
    var roundWrap = $("round-wrap");
    var succGrid = $("succession-grid");
    if (state.view === "round") {
      roundWrap.classList.remove("round-hidden");
      succGrid.classList.remove("on");
      renderRound();
    } else {
      roundWrap.classList.add("round-hidden");
      succGrid.classList.add("on");
      renderSuccessionGrid();
    }
    renderAside();
  }

  document.querySelectorAll("[data-view]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      state.view = btn.dataset.view;
      render();
    });
  });

  renderMeta();
  renderNameOnly();
  renderCandidates();
  render();
})();
