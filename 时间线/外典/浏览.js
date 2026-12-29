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
const mentions = e => Object.keys(people).filter(name => (e.title+e.text+e.note).replaceAll('暗影庭院','').includes(name));
function render() {
  const q = query.value.trim().toLowerCase();
  const only = demon.getAttribute('aria-pressed')==='true';
  $('events').replaceChildren();
  $('toc').replaceChildren();
  let section, last, total=0;
  const clips = new Set();
  for (const e of events) {
    if (part.value && e.part != part.value || stage.value && stage.value!==e.group) continue;
    if (only && !e.note && !/魔人化|解除失控/.test(e.title+e.text)) continue;
    const cast = mentions(e);
    const aliases = cast.map(n => people[n].alias).join(' ');
    if (![e.stage,e.clip,e.title,e.text,e.note,aliases].join(' ').toLowerCase().includes(q)) continue;
    if (last !== e.group) {
      section = add($('events'),'section','');
      section.id = last = e.group;
      add(section,'div',partLabel(e.part),'chapter');
      add(section,'h2',e.stage);
      add($('toc'),'a',e.part+' · '+e.stage).href='#'+last;
    }
    total++;
    clips.add(e.clip);
    const article = add(section,'article','');
    const label = e.clip.startsWith('1-') ? e.clip.slice(2).replace('支放-',' · 放').replaceAll('-',' · ') : '第'+e.clip.split('.')[1].replace('-', '–')+'章';
    add(article,'small',label+'　/　'+e.start+(e.end===e.start?'':' – '+e.end));
    add(article,'h3',e.title);
    add(article,'p',e.text);
    if (e.note) {
      const note = add(article,'p','','extra');
      add(note,'b','魔人化');
      note.append(e.note);
    }
    const links = add(article,'div','','people');
    const ids = new Set();
    for (const name of cast) {
      const {id,icon} = people[name];
      if (ids.has(id)) continue;
      ids.add(id);
      const link = add(links,'a','');
      link.href='../角色设定卡/影实角色档案.html#角色='+id;
      const img=add(link,'img','');
      img.alt='';
      img.loading='lazy';
      img.src='../角色设定卡/'+icon;
      link.append(name);
    }
  }
  $('count').textContent=total ? total+' 条事件　·　'+clips.size+' 段录像' : '没有匹配的事件，请更换关键词或重置筛选。';
  highlight();
}
function highlight() {
  const links = [...$('toc').children];
  let current=links[0];
  for (const a of links) {
    if ($(a.hash.slice(1)).getBoundingClientRect().top<=100) current=a;
    else break;
  }
  for (const a of links) a.classList.toggle('current',a===current);
  if (current && $('toc').offsetWidth) {
    const box=current.closest('aside');
    if (current.offsetTop<box.scrollTop || current.offsetTop+current.offsetHeight>box.scrollTop+box.clientHeight)
      box.scrollTop=current.offsetTop-40;
  }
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
window.addEventListener('scroll',highlight,{passive:true});
document.getElementById(location.hash.slice(1))?.scrollIntoView();
