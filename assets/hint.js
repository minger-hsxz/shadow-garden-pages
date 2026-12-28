(() => {
  let tip, active, timer;
  function hide() {
    clearTimeout(timer);
    active?.removeAttribute("aria-describedby");
    active = null;
    tip?.remove();
  }
  function leave() {
    clearTimeout(timer);
    timer = setTimeout(hide, 140);
  }
  function show(button, text) {
    hide();
    if (!tip) {
      tip = document.createElement("div");
      tip.id = "sg-tooltip";
      tip.setAttribute("role", "tooltip");
      tip.onpointerenter = () => clearTimeout(timer);
      tip.onpointerleave = leave;
    }
    active = button;
    tip.textContent = text;
    document.body.append(tip);
    button.setAttribute("aria-describedby", tip.id);
    const r = button.getBoundingClientRect();
    const x = r.left + (r.width - tip.offsetWidth) / 2;
    const y = r.bottom + 7 + tip.offsetHeight <= innerHeight - 10
      ? r.bottom + 7 : r.top - 7 - tip.offsetHeight;
    tip.style.left = Math.max(10, Math.min(x, innerWidth - tip.offsetWidth - 10)) + "px";
    tip.style.top = Math.max(10, y) + "px";
  }
  window.makeHint = (label, text) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "sg-hint";
    button.setAttribute("aria-label", label);
    button.innerHTML = '<svg aria-hidden="true" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><circle cx="10" cy="10" r="8.4" fill="currentColor" fill-opacity=".11" stroke-opacity=".55"/><path d="M7.55 7.6a2.48 2.35 0 1 1 3.85 1.95Q10 10.4 10 11.35"/><circle cx="10" cy="14" r="1" fill="currentColor" stroke="none"/></svg>';
    button.onpointerenter = e => { if (e.pointerType !== "touch") show(button, text); };
    button.onpointerleave = e => { if (e.pointerType !== "touch" && active === button) leave(); };
    button.onfocus = () => show(button, text);
    button.onclick = () => show(button, text);
    button.onblur = () => { if (active === button) leave(); };
    return button;
  };
  document.addEventListener("pointerdown", e => {
    if (active && !active.contains(e.target) && !tip.contains(e.target)) hide();
  });
  document.addEventListener("keydown", e => { if (e.key === "Escape") hide(); });
  window.addEventListener("resize", hide);
  window.addEventListener("scroll", e => { if (active && e.target !== tip) hide(); }, true);
})();
