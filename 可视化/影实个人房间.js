const {timeline} = data.times;
const select = $("room-person");
const room = $("room-day");
const roomNames = timeline.characters;
const activityNames = {duty: "训练／任务", sleep: "睡眠／休息", life: "饮食／生活", free: "其他活动", empty: "暂无记录"};

const zone = $("room-zone");
const localZone = Intl.DateTimeFormat().resolvedOptions().timeZone;
const zones = Intl.supportedValuesOf?.("timeZone") || ["Asia/Tokyo", "Europe/London", "America/New_York"];
function zoneLabel(id, date) {
  const place = id === "Asia/Shanghai" ? "北京时间" : id === localZone ? "本地 · " + id : id;
  const offset = new Intl.DateTimeFormat("en", {timeZone:id, timeZoneName:"longOffset"})
    .formatToParts(date).find(part => part.type === "timeZoneName").value;
  return place + "（UTC" + (offset.slice(3) || "+00:00") + "）";
}
const initialTime = new Date();
for (const id of new Set(["Asia/Shanghai", localZone, "UTC", ...zones])) {
  zone.add(new Option(zoneLabel(id, initialTime), id));
}
let offsetPeriod = Math.floor(initialTime.getTime() / 900000);
try { zone.value = localStorage.getItem("room-zone") || "Asia/Shanghai"; } catch {}
if (!zone.value) zone.selectedIndex = 0;
function updateTime() {
  // 在每个整刻刷新时差，兼顾半小时和四十五分钟时区的夏令时切换。
  const now = new Date();
  const period = Math.floor(now.getTime() / 900000);
  if (period !== offsetPeriod) {
    offsetPeriod = period;
    for (const option of zone.options) option.text = zoneLabel(option.value, now);
  }
  const clock = new Intl.DateTimeFormat("en-GB", {timeZone:zone.value, hourCycle:"h23", hour:"2-digit", minute:"2-digit", second:"2-digit"}).format(now);
  $("room-clock").textContent = "当前时间 " + clock;
  const hour = Number(clock.slice(0,2));
  for (const row of room.querySelectorAll("li")) {
    row.classList.toggle("now", hour >= row.dataset.start && hour < row.dataset.end);
  }
  room.querySelectorAll(".day-strip span").forEach((cell,i) => cell.classList.toggle("now", i === hour));
  Array.from(body.rows).forEach((row,i) => row.classList.toggle("now", i === hour));
}
zone.onchange = () => {
  updateTime();
  try { localStorage.setItem("room-zone", zone.value); } catch {}
};
function addHint(target, name, label) {
  const detail = timeline.details[name]?.[label];
  if (!detail) return;
  target.append(makeHint(label + '详情', detail));
}

function kind(label) {
  if (!label) return "empty";
  if (/睡觉|睡眠|午睡|休息/.test(label)) return "sleep";
  if (/特训|训练|任务|ATOMIC|赶稿|实验|办公|减肥/.test(label)) return "duty";
  if (/吃|餐|宵夜|料理|点心|烹饪|刷毛/.test(label)) return "life";
  return "free";
}
function time(hour) {
  return String(hour).padStart(2, "0") + ":00";
}
function blocksOf(labels) {
  const blocks = [];
  labels.forEach((label, hour) => {
    const last = blocks[blocks.length - 1];
    if (last && last.label === label) last.end = hour + 1;
    else blocks.push({start: hour, end: hour + 1, label, kind: kind(label)});
  });
  return blocks;
}
function dailySchedule(labels) {
  const strip = element("div", "", "day-strip");
  strip.setAttribute("aria-hidden", "true");
  const marks = element("div", "", "hour-marks");
  marks.setAttribute("aria-hidden", "true");
  for (const hour of [0, 6, 12, 18, 24]) marks.append(element("span", time(hour)));
  const counts = {};
  labels.forEach((label, hour) => {
    const type = kind(label);
    counts[type] = (counts[type] || 0) + 1;
    const cell = element("span", "", "k-" + type);
    cell.title = time(hour) + " · " + (label || "暂无记录");
    strip.append(cell);
  });
  const legend = element("div", "", "legend");
  for (const [type, label] of Object.entries(activityNames)) {
    if (counts[type]) legend.append(element("span", label + " " + counts[type] + " 小时", "k-" + type));
  }
  const list = element("ol", "", "room-blocks");
  for (const block of blocksOf(labels)) {
    const row = element("li", "", "k-" + block.kind);
    row.append(element("time", time(block.start) + "–" + time(block.end)), element("b", block.label || "暂无记录"));
    row.dataset.start = block.start;
    row.dataset.end = block.end;
    addHint(row.lastElementChild, select.value, block.label);
    list.append(row);
  }
  room.append(strip, marks, legend, list);
}

for (const name of roomNames) select.add(new Option(name, name));
const overview = $("room-summary");
for (const name of roomNames) {
  const {sleep, train} = timeline.summary[name];
  const row = element("section", "", "well room-summary-row");
  row.dataset.person = name;
  const heading = element("h3");
  heading.append(archiveLink(data.roomIds[name], name));
  row.append(heading);
  if (sleep === null && train === null) {
    row.append(element("p", "原表暂无日程"));
  } else {
    const track = element("div", "", "room-track");
    track.setAttribute("aria-hidden", "true");
    for (const [type, value] of [["sleep", sleep], ["duty", train]]) {
      const segment = element("span", "", "k-" + type);
      segment.style.width = ((parseInt(value, 10) || 0) / 24 * 100) + "%";
      track.append(segment);
    }
    row.append(track, element("p", "睡眠 " + sleep + " 小时 · 训练／任务 " + train + " 小时"));
  }
  const jump = element("button", "", "schedule-jump");
  jump.setAttribute("aria-label", "查看" + name + "的作息");
  jump.onclick = () => {
    show(name);
    $("room-title").scrollIntoView({block:"nearest"});
  };
  row.append(jump);
  overview.append(row);
}
const table = $("room-compare");
const head = table.createTHead().insertRow();
for (const title of ["时段", ...roomNames]) {
  const label = element("th", title);
  label.scope = "col";
  head.append(label);
}
const body = table.createTBody();
timeline.hours.forEach((hour, index) => {
  const row = body.insertRow();
  const hourLabel = element("th", hour.replace("-", "–"));
  hourLabel.scope = "row";
  row.append(hourLabel);
  for (const name of roomNames) {
    const label = timeline.grid[name][index];
    const cell = row.insertCell();
    cell.textContent = label || "—";
    addHint(cell, name, label);
    if (!label) cell.className = "muted";
  }
});

function show(name) {
  const id = data.roomIds[name];
  const labels = timeline.grid[name];
  const hasSchedule = labels.some(Boolean);
  select.value = name;
  history.replaceState(null, "", characterHash(id));
  $("room-title").textContent = name + " · 一日安排";
  $("room-profile").href = archiveLink(id).href;
  $("room-empty").hidden = hasSchedule;
  room.replaceChildren();
  if (hasSchedule) dailySchedule(labels);
  updateTime();
  for (const row of overview.children) row.classList.toggle("is-current", row.dataset.person === name);
}
select.addEventListener("change", () => show(select.value));
const roomName = roomNames.find(name => data.roomIds[name] === linkedCharacter());
show(roomName || roomNames[0]);

setInterval(updateTime, 1000);
