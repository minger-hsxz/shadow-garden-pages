const records = data.times.birthdays;
const birthdays = records.filter(birthday => birthday.month);
const calendar = $("birthday-calendar");
const search = $("birthday-search");
const month = $("birthday-month");
const work = $("birthday-work");
const uncertain = $("birthday-uncertain");
const reset = $("birthday-reset");
const dateParts = new Intl.DateTimeFormat("en-CA", {
  timeZone: "Asia/Shanghai", year: "numeric", month: "numeric", day: "numeric",
}).formatToParts();
const date = Object.fromEntries(dateParts.map(({type, value}) => [type, Number(value)]));
const today = Date.UTC(date.year, date.month - 1, date.day);
const roomIds = new Set(Object.values(data.roomIds));

function daysUntil(birthday) {
  for (let year = date.year; ; year++) {
    const time = Date.UTC(year, birthday.month - 1, birthday.day);
    if (new Date(time).getUTCDate() === birthday.day && time >= today) return (time - today) / 86400000;
  }
}

function birthdayRow(birthday, compact = false, details = "") {
  const row = element("li", "", "birthday-row");
  if (!birthday.isCommemoration && daysUntil(birthday) === 0) row.classList.add("now");
  const when = element("time", compact ? birthday.month + "/" + birthday.day : birthday.day + " 日");
  when.dateTime = String(birthday.month).padStart(2, "0") + "-" + String(birthday.day).padStart(2, "0");
  const who = element("span");
  birthday.names.forEach((name, index) => {
    if (index) who.append(" / ");
    const id = birthday.profiles[index];
    who.append(id ? archiveLink(id, name) : document.createTextNode(name));
  });
  const note = birthday.name.includes("（") ? birthday.name.slice(birthday.name.indexOf("（")) : "";
  if (note) who.append(element("span", note, "muted"));
  if (birthday.work || birthday.name_jp || details) {
    who.append(element("small", [birthday.name_jp, birthday.work, details].filter(Boolean).join(" · "), "detail"));
  }
  if (Number.isInteger(birthday.portrait)) {
    const portrait = element("span", "", "birthday-portrait");
    portrait.setAttribute("aria-hidden", "true");
    portrait.style.setProperty("--portrait-x", (birthday.portrait % 5) * 25 + "%");
    portrait.style.setProperty("--portrait-y", Math.floor(birthday.portrait / 5) * 50 + "%");
    row.classList.add("with-portrait");
    row.append(portrait);
  }
  row.append(when, who);
  return row;
}

function matchingText(birthday) {
  const fields = birthday.profiles.flatMap(id => {
    const p = data.characters[id];
    return [p.name_zh, p.true_name, p.public_name, ...(p.alias || [])];
  });
  return normalize([birthday.name, birthday.name_jp, birthday.work, birthday.sign, ...fields].filter(Boolean).join(" "));
}

let character = linkedCharacter();
function inMonth(birthday, number) {
  if (birthday.month) return birthday.month === number;
  if (birthday.commemoration?.month === number) return true;
  const range = birthday.range;
  if (!range) return false;
  const start = range.start.month;
  const end = range.end.month;
  return start <= end ? start <= number && number <= end : number >= start || number <= end;
}

function render() {
  const query = normalize(search.value);
  const filtered = records.filter(birthday =>
    (!character || birthday.profiles.includes(character)) &&
    (!month.value || inMonth(birthday, Number(month.value))) &&
    (!work?.value || work.value === birthday.work) &&
    matchingText(birthday).includes(query)
  );
  reset.hidden = !(character || query || month.value || work?.value);
  $("birthday-count").textContent = filtered.length + " / " + records.length + " 条生日";
  $("calendar-title").textContent = character ? data.characters[character].name_zh + " · 生日" :
    (month.value ? month.value + " 月日历" : "全年日历");
  calendar.replaceChildren();
  if (uncertain) {
    const undated = filtered.filter(birthday => !birthday.month);
    uncertain.hidden = !undated.length;
    const list = $("birthday-uncertain-list");
    list.replaceChildren();
    for (const birthday of undated) {
      const item = element("div");
      item.append(element("h3", birthday.name));
      const {start, end} = birthday.range;
      item.append(element("p", birthday.sign + "范围 · " + start.month + "/" + start.day + "–" + end.month + "/" + end.day));
      const {month: m, day: d, label} = birthday.commemoration;
      item.append(element("p", label + " · " + m + "/" + d));
      list.append(item);
    }
  }
  if (!filtered.length) {
    calendar.append(element("p", "没有匹配的生日记录。", "muted"));
    return;
  }
  const dated = filtered.flatMap(record => record.month ? [record] :
    record.commemoration ? [{...record, ...record.commemoration, isCommemoration: true}] : []);
  for (let number = 1; number <= 12; number++) {
    if (month.value && number !== Number(month.value)) continue;
    const list = dated.filter(birthday => birthday.month === number).sort((a, b) => a.day - b.day);
    if (!list.length) continue;
    const card = element("section", "", "panel month-card");
    const heading = element("h3", number + " 月");
    heading.append(element("span", list.length + " 条"));
    const entries = element("ul", "", "birthday-list");
    entries.append(...list.map(birthday => birthdayRow(birthday, false, birthday.isCommemoration ? birthday.label : "")));
    card.append(heading, entries);
    calendar.append(card);
  }
  if (!calendar.children.length) calendar.append(element("p", "符合条件的角色暂无已确定的生日日期。", "muted"));
}

for (let m = 1; m <= 12; m++) month.add(new Option(m + " 月", m));
if (work) for (const title of new Set(records.map(record => record.work))) work.add(new Option(title, title));
const upcoming = birthdays.map(birthday => ({birthday, days: daysUntil(birthday)}))
  .sort((a, b) => a.days - b.days).slice(0, 6);
$("birthday-next").append(...upcoming.map(({birthday, days}) =>
  birthdayRow(birthday, true, days === 0 ? "今天" : "还有 " + days + " 天")
));
$("birthday-today").textContent = "按北京时间 " + date.month + " 月 " + date.day + " 日计算";
$("birthday-seven")?.append(...birthdays.filter(b => b.profiles.some(id => roomIds.has(id)))
  .map(b => birthdayRow(b, true)));
search.addEventListener("input", () => {
  if (character) {
    character = null;
    history.replaceState(null, "", location.pathname);
  }
  render();
});
month.addEventListener("change", render);
work?.addEventListener("change", render);
reset.addEventListener("click", () => {
  search.value = month.value = "";
  if (work) work.value = "";
  character = null;
  history.replaceState(null, "", location.pathname);
  render();
  search.focus();
});
if (!data.characters[character]) character = null;
render();
