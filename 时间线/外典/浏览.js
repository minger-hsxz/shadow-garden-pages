'use strict';
const {events, people} = window.waidian;
const $ = id => document.getElementById(id);
const [query, part, stage, demon] = ['query','part','stage','demon'].map($);
function add(parent, tag, text, cls) {
  const el = document.createElement(tag);
  el.textContent = text;
  if (cls) el.className = cls;
  parent.append(el);
  return el;
}
const partLabel = n => '第' + '一二三四五六七八'[n-1] + '部';
for (let i=1;i<=8;i++) part.add(new Option(partLabel(i), i));
function stages() {
  stage.length = 1;
  const seen = new Set();
  for (const e of events) {
    if ((part.value && e.part != part.value) || seen.has(e.group)) continue;
    seen.add(e.group);
    stage.add(new Option(partLabel(e.part)+' · '+e.stage,e.group));
  }
}
function render() {
  const q = query.value.trim().toLowerCase();
  const only = demon.getAttribute('aria-pressed')==='true';
  $('events').replaceChildren();
  let lastPart, lastGroup, entries, cards, total=0;
  for (const e of events) {
    if (part.value && e.part != part.value || stage.value && stage.value!==e.group) continue;
    if (only && !/魔人暗影|魔人化|解除失控|控制魔力|恢复自制|治好伊塔/.test(e.tag+e.text)) continue;
    const cast = Object.keys(people).filter(name => e.text.replaceAll('暗影庭院','').includes(name));
    const aliases = cast.map(n => people[n].alias).join(' ');
    if (![e.stage,e.tag,e.text,aliases,(e.stage+e.text).includes('帕基路娜') ? "帕基尔纳" : ""].join(' ').toLowerCase().includes(q)) continue;
    if (lastPart !== e.part) {
      const era = add($('events'),'section','','era');
      add(era,'h2',partLabel(e.part));
      entries = add(era,'ol','','era-entries');
      lastPart = e.part;
    }
    if (lastGroup !== e.group) {
      const block = add(entries,'li','','time-block');
      add(block,'h3',e.stage);
      cards = add(block,'div','','timeline-cards');
      lastGroup = e.group;
    }
    total++;
    const article = add(cards,'article','','event well');
    const tags = add(article,'div','','event-tags');
    const color = /回溯|重置|路线/.test(e.tag) ? 'other' : e.tag==='魔人化' ? 'cult' : 'surface';
    add(tags,'span',e.tag,'tag '+color);
    const line = add(article,'p',e.text);
    if (e.question) {
      const button=add(line,'button','?','hint-toggle');
      const note=add(article,'p',e.question,'hypothesis');
      note.id='note-'+total;
      note.hidden=true;
      button.type='button';
      button.setAttribute('aria-label','查看补充说明与推测');
      button.setAttribute('aria-expanded','false');
      button.setAttribute('aria-controls',note.id);
      button.onclick=()=>{
        note.hidden=!note.hidden;
        button.setAttribute('aria-expanded',String(!note.hidden));
      };
    }
    const links = add(article,'div','','event-links');
    if (e.text.includes('帕基路娜') || e.stage.includes('帕基路娜'))
      add(links,'a','帕基路娜地图').href='../可视化/世界地图/影实世界地图.html#国家=pakiruna';
    const ids = new Set();
    for (const name of cast) {
      const {id} = people[name];
      if (ids.has(id)) continue;
      ids.add(id);
      add(links,'a',name).href='../角色设定卡/影实角色档案.html#角色='+id;
    }
  }
  $('count').textContent=total ? total+' / '+events.length+' 条事件' : '没有匹配的事件，请更换关键词或重置筛选。';
}
part.onchange=()=>{stages();render()};
stage.onchange=query.oninput=render;
demon.onclick=()=>{
  demon.setAttribute('aria-pressed',demon.getAttribute('aria-pressed')!=='true');
  render();
};
$('reset').onclick=()=>{
  query.value=part.value='';
  demon.setAttribute('aria-pressed','false');
  stages();render();
};
for (const [name,clip,change,outcome] of window.waidian.index) {
  const tr=add($('guide-rows'),'tr','');
  const label=clip.startsWith('1-') ? '路线'+(clip.includes('路线2')?'二':'三') : clip;
  const a=add(add(tr,'td',''),'a',name);
  a.href='../角色设定卡/影实角色档案.html#角色='+people[name].id;
  const btn=add(add(tr,'td',''),'button',label,'control');
  btn.onclick=()=>{
    $('reset').click();
    part.value=clip[0];
    stages();
    query.value=name;
    render();
    $('filters').scrollIntoView();
  };
  add(tr,'td',change);
  add(tr,'td',outcome);
}
query.value=new URLSearchParams(location.search).get('q')||'';
stages();
render();
