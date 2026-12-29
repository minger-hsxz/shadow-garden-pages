const MODELS = [
  {id:"chess", name:"暗影国际象棋", category:"其他", keywords:"影庭 棋盘 棋子 阿尔法 德尔塔 黑兵 白兵 Shadow Garden chess",
   file:"assets/chess/set.glb", poster:"assets/chess/preview.webp", exposure:0.85,
   author:"影实资料整理组（AI 辅助建模）", license:"同人模型，原作设定版权归原权利方",
   source:"assets/chess/set.glb", label:"下载整套模型（GLB）",
   intro:"影庭主题棋具，点击棋子可单独查看正面和背面。黑兵穿史莱姆装，白兵的披肩以菱形宝石固定。黑棋中的阿尔法和德尔塔按参考图外形辨认，棋位参照标准开局。",
   tag_note:"持有者待核查",
   tags:[{label:"参考原型", id:"alpha", name:"阿尔法"},{label:"参考原型", id:"delta", name:"德尔塔"},{label:"参考原型", id:"shadow", name:"希德·卡盖诺"}]},
  {id:"shadow_hem", exposure:0.95, name:"暗影的衣角", category:"服装类", keywords:"559 维多利亚 Victoria 生日 彩蛋 史莱姆长袍 袍角 Shadow",
   file:"assets/shadow_hem/web.glb", poster:"assets/shadow_hem/preview.webp",
   author:"影实资料整理组（AI 辅助建模）", license:"同人模型，原作设定版权归原权利方",
   source:"assets/shadow_hem/web.glb", label:"下载衣角模型（GLB）",
   intro:"559 生日彩蛋 · 暗影史莱姆长袍的一角。",
   tags:[{label:"持有者", id:"shadow", name:"希德·卡盖诺"},{label:"喜欢", id:"victoria", name:"维多利亚"}]},
  {id:"shadow_sword", exposure:0.95, name:"暗影之剑", category:"武器类", background:"radial-gradient(ellipse, #aaa3ba, #565267 85%)", keywords:"史莱姆剑 暗影大人 Shadow Sword Slime Sword",
   file:"assets/shadow_sword/web.glb", poster:"assets/shadow_sword/preview.webp",
   author:"MasterKGH (MakerWorld)", license:"CC0",
   source:"https://makerworld.com/zh/models/794539-shadow-s-sword#profileId-733480", label:"Shadow's Sword ↗",
   intro:"暗影使用的史莱姆剑。剑身修长，护手两端各有一个向下的尖角。原模型由 MasterKGH 在 MakerWorld 发布（CC0）。我们保留了原剑形，将展示版改为黑紫色史莱姆材质，受光处呈柔和的灰紫色。",
   tags:[{label:"持有者", id:"shadow", name:"希德·卡盖诺"}]},
  {id:"crowbar_01", background:"radial-gradient(ellipse,#aaa3ba,#655e78)", name:"撬棍", category:"武器类", keywords:"钢铁 普通 史莱姆 crowbar 影野实", file:"assets/crowbar_01/steel.glb", poster:"assets/crowbar_01/steel.webp",
   author:"影实资料整理组（AI 辅助建模）", license:"同人模型，原作设定版权归原权利方",
   source:"assets/crowbar_01/steel.glb", label:"下载钢铁撬棍（GLB）",
   intro:"钢铁制成的普通撬棍。银灰色杆身一端压成扁刃，另一端弯成直角，分叉的双齿用来起钉。",
   tags:[{label:"持有者", id:"minoru", name:"影野实"}],
   alternate:{file:"assets/crowbar_01/web.glb", label:"下载史莱姆撬棍（GLB）",
     intro:"黑紫色史莱姆塑成的撬棍。一端压扁成薄刃，另一端直角弯折，末端分为双齿。",
     tags:[{label:"持有者", id:"shadow", name:"希德·卡盖诺"}]}},
  {id:"watch", name:"不可逆转之怀表", category:"古遗物/魔道具", keywords:"时间 激活 激发 古文字 pocket watch 不可逆转之怀表 不可逆の懐中時計", file:"assets/watch/web.glb", poster:"assets/watch/preview.webp",
   author:"影实资料整理组（AI 辅助建模）", license:"同人模型，原作设定版权归原权利方",
   source:"assets/watch/web.glb", label:"下载正常态（GLB）",
   intro:"外典《献给凋零之影的镇魂歌》中的关键古遗物，能让人穿越时空。关于它能否改变历史，读者仍有不同解读。模型演示：打开金色表盖，三根指针顺时针加速走动。激活后以四倍速度逆转，星形刻度和宝石亮起红光。",
   tags:[{label:"持有者", id:"alpha", name:"阿尔法"},{label:"持有者", id:"shadow", name:"希德·卡盖诺"},{label:"持有者", id:"freya", name:"芙蕾雅"}],
   references:[{"floor": 2, "url": "https://tieba.baidu.com/p/11212030953?pid=154160625677", "label": "参考 · 第 2 楼"}]}
];
const get = id => document.getElementById(id);
const params = new URLSearchParams(location.search);
const profileHref = id => "../../角色设定卡/影实角色档案.html#角色=" + encodeURIComponent(id);
const pieceTags = {
  dark1:[{label:"参考原型", id:"delta", name:"德尔塔"}],
  dark2:[{label:"参考原型", id:"alpha", name:"阿尔法"}],
  dark5:[{label:"参考原型", id:"shadow", name:"希德·卡盖诺"}],
  light5:[{label:"参考原型", id:"shadow", name:"希德·卡盖诺"}]
};
function modelTags(model) {
  return [...(model.tags || []), ...((model.alternate && model.alternate.tags) || [])];
}
function tagText(model) {
  return [modelTags(model).map(t => t.label + " " + t.name).join(" "), model.tag_note || ""].join(" ");
}
function fillTags(box, model) {
  box.replaceChildren();
  for (const tag of model.tags || []) {
    const link = document.createElement("a");
    link.className = "tag";
    link.href = profileHref(tag.id);
    link.textContent = tag.label + " · " + tag.name;
    box.append(link);
  }
  if (model.tag_note) {
    const note = document.createElement("span");
    note.className = "tag-note";
    note.textContent = model.tag_note;
    box.append(note);
  }
  box.hidden = !box.childNodes.length;
}

function fillReferences(box, model) {
  box.replaceChildren();
  for (const reference of model.references || []) {
    const link = document.createElement("a");
    link.href = reference.url;
    link.target = "_blank";
    link.rel = "noopener";
    link.textContent = reference.label;
    link.title = "米德加尔的恶鬼〈个人向影实古遗物收录大全〉";
    box.append(link);
  }
  box.hidden = !box.childNodes.length;
}

// Positions belong to the board. The catalogue uses one entry per mesh.
const chessModels = [...new Set(chessParts.map(p=>p.mesh))].sort().map(mesh=>{
  const names = {
    board:"棋盘", light0:"白小兵", dark0:"黑小兵",
    light1:"白棋 · 兽耳", light2:"白棋 · 长发", light3:"白棋 · 双发束",
    light4:"白棋 · 露面", light5:"白棋 · 暗影",
    dark1:"黑棋 · 德尔塔", dark2:"黑棋 · 阿尔法", dark3:"黑棋 · 双发束",
    dark4:"黑棋 · 卷发", dark5:"黑棋 · 暗影"
  };
  return {id:mesh,mesh,name:names[mesh] || mesh};
});
