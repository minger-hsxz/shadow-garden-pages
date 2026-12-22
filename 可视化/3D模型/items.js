const MODELS = [
  {id:"shadow_sword", name:"暗影之剑", category:"武器", background:"radial-gradient(ellipse, #aaa3ba, #565267 85%)", keywords:"史莱姆剑 暗影大人 Shadow Sword Slime Sword",
   file:"assets/shadow_sword/web.glb", poster:"assets/shadow_sword/preview.webp",
   author:"MasterKGH (MakerWorld)", license:"CC0",
   source:"https://makerworld.com/zh/models/794539-shadow-s-sword#profileId-733480", label:"Shadow's Sword ↗",
   intro:"暗影使用的史莱姆剑。剑身修长，护手两端各有一个向下的尖角。此处展示的是同人模型，深色金属材质为网页展示所加。"},
  {id:"crowbar_01", name:"撬棍", category:"工具", file:"assets/crowbar_01/web.glb", poster:"assets/crowbar_01/preview.webp",
   author:"Alexander Otterbeck (Poly Haven)", license:"CC0",
   source:"https://polyhaven.com/a/crowbar_01", label:"Crowbar 01 ↗",
   intro:"此撬棍模型仅用于展示 3D 浏览功能，与动画中的撬棍造型不同。"}
];
const get = id => document.getElementById(id);
const params = new URLSearchParams(location.search);
