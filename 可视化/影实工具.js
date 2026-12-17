const data = window.shadowGardenData;
const $ = (id) => document.getElementById(id);
function element(tag, text = "", className = "") {
  const node = document.createElement(tag);
  if (text) node.textContent = text;
  if (className) node.className = className;
  return node;
}
function characterHash(id) {
  return "#" + new URLSearchParams({角色: id});
}
function linkedCharacter() {
  return new URLSearchParams(location.hash.slice(1)).get("角色");
}
function archiveLink(id, text = data.characters[id].name_zh) {
  const link = element("a", text);
  link.href = "../角色设定卡/影实角色档案.html" + characterHash(id);
  return link;
}
function avatar(id, className = "avatar") {
  const image = element("img", "", className);
  image.src = "../角色设定卡/" + data.characters[id].icon;
  image.alt = "";
  return image;
}
function normalize(value) {
  return String(value ?? "").normalize("NFKC").trim().toLowerCase();
}
