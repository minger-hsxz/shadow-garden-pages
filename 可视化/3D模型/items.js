const MODELS = [
  {id:"shadow_hem", exposure:0.95, name:"暗影的衣角", category:"服饰", keywords:"559 维多利亚 Victoria 生日 彩蛋 史莱姆长袍 袍角 Shadow",
   file:"assets/shadow_hem/web.glb", poster:"assets/shadow_hem/preview.webp",
   author:"影实资料整理组（AI 辅助建模）", license:"同人模型，原作设定版权归原权利方",
   source:"assets/shadow_hem/web.glb", label:"下载衣角模型（GLB）",
   intro:"559生日特别更新"},
  {id:"shadow_sword", exposure:0.95, name:"暗影之剑", category:"武器", background:"radial-gradient(ellipse, #aaa3ba, #565267 85%)", keywords:"史莱姆剑 暗影大人 Shadow Sword Slime Sword",
   file:"assets/shadow_sword/web.glb", poster:"assets/shadow_sword/preview.webp",
   author:"MasterKGH (MakerWorld)", license:"CC0",
   source:"https://makerworld.com/zh/models/794539-shadow-s-sword#profileId-733480", label:"Shadow's Sword ↗",
   intro:"暗影使用的史莱姆剑。剑身修长，护手两端各有一个向下的尖角。原模型由 MasterKGH 在 MakerWorld 发布（CC0）。我们保留了原剑形，将展示版改为黑紫色史莱姆材质，受光处呈柔和的灰紫色。"},
  {id:"crowbar_01", name:"撬棍", category:"工具", file:"assets/crowbar_01/web.glb", poster:"assets/crowbar_01/preview.webp",
   author:"Alexander Otterbeck (Poly Haven)", license:"CC0",
   source:"https://polyhaven.com/a/crowbar_01", label:"Crowbar 01 ↗",
   intro:"此撬棍模型仅用于展示 3D 浏览功能，与动画中的撬棍造型不同。"}
];
const get = id => document.getElementById(id);
const params = new URLSearchParams(location.search);
