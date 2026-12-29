'use strict';
(() => {
  const {events,index,people}=window.waidian;
  const part=n=>'第'+'一二三四五六七八'[n-1]+'部';
  function chapter(id) {
    if(id.startsWith('1-')) return '第一部 '+(id.includes('路线2')?'路线二':'路线三');
    const [n,c]=id.split('.');
    return part(n)+' 第'+c.replace('-','至')+'章';
  }
  const sheets=[
    {id:'story',name:'外典时间线',widths:[9,17,12,39,23],
      rows:[['部次','事件阶段','路线或主题','主要事件','补充说明与推测'],
        ...events.map(e=>[part(e.part),e.stage,e.tag,e.text,e.question||''])]},
    {id:'forms',name:'魔人化一览',widths:[13,18,32,37],
      rows:[['角色','关键片段','魔人化时的变化','干预与结果'],
        ...index.map(([name,id,change,result])=>[name,chapter(id),change,result])]}
  ];
  window.waidian.sheets=sheets;
  if(typeof document==='undefined') return;
  for(const {id,rows,widths} of sheets){
    const table=document.getElementById(id);
    const cols=table.appendChild(document.createElement('colgroup'));
    widths.forEach(w=>cols.appendChild(document.createElement('col')).style.width=w+'%');
    const head=table.createTHead(),body=table.createTBody();
    rows.forEach((row,i)=>{
      const tr=(i?body:head).insertRow();
      if(id==='story' && i>1 && row[0]!==rows[i-1][0]) tr.className='break';
      row.forEach((value,j)=>{
        const cell=tr.appendChild(document.createElement(i && j?'td':'th'));
        if(!i || !j) cell.scope=i?'row':'col';
        if(id==='forms' && i && !j){
          const a=cell.appendChild(document.createElement('a'));
          a.href='../角色设定卡/影实角色档案.html#角色='+people[value].id;
          a.textContent=value;
        }else cell.textContent=value;
      });
    });
  }
})();
