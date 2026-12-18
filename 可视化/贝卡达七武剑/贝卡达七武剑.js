(() => {
  const { people, successions } = window.begartaSevenSwords;
  function add(parent, tag, text) {
    const el = document.createElement(tag);
    if (text) el.textContent = text;
    parent.append(el);
    return el;
  }

  const members = document.getElementById('members');
  for (const p of Object.values(people)) {
    const card = add(members, 'article');
    card.className = 'panel ' + p.status_key;
    const link = add(card, 'a');
    link.href = '../../角色设定卡/影实角色档案.html#' + new URLSearchParams({角色: p.profile_id || p.id});
    add(link, 'h3', p.name + ' ↗');
    add(card, 'small', p.name_jp).lang = 'ja';
    add(card, 'strong', p.status);
    add(card, 'p', p.summary);
    if (p.true_name) add(card, 'small', '本名　' + p.true_name);
  }

  const chain = document.getElementById('chain');
  for (const step of successions[0].steps) {
    const row = add(chain, 'li');
    add(row, 'b', people[step.person].name);
    add(row, 'p', step.note);
  }
})();
