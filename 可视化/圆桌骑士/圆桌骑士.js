(() => {
  const data = window.knightsOfRounds;
  const seats = document.getElementById('seats');

  function add(parent, tag, text, className) {
    const el = document.createElement(tag);
    if (text) el.textContent = text;
    if (className) el.className = className;
    parent.append(el);
    return el;
  }

  function personCard(parent, person) {
    const card = add(parent, 'article');
    const title = add(card, 'h3');
    const link = add(title, 'a', person.name + ' ↗');
    link.href = '../../角色设定卡/影实角色档案.html#' + new URLSearchParams({角色: person.profile_id});
    const alias = person.alias?.length ? '又称 ' + person.alias.join('／') : '';
    add(card, 'small', [person.name_jp, alias, person.myth, person.status].filter(Boolean).join(' · '));
    add(card, 'p', person.summary || person.note);
  }

  for (const entry of data.seats) {
    const people = entry.vacant ? data.candidates : entry.members.map(id => data.people[id]);
    const row = add(seats, 'details');
    row.id = 'seat-' + entry.seat;
    const summary = add(row, 'summary');
    add(summary, 'span', '第' + entry.seat + '席', 'number');
    const copy = add(summary, 'span');
    if (entry.transitions) {
      const chain = add(copy, 'span', null, 'chain');
      people.forEach((person, index) => {
        if (index) {
          const edge = add(chain, 'span', null, 'transition');
          add(edge, 'span', entry.transitions[index - 1]);
          add(edge, 'span', '继任者', 'sr-only');
        }
        add(chain, 'strong', person.name);
      });
    } else {
      add(copy, 'strong', entry.vacant ? '空席' : people.map(p => p.name).join('、'));
    }
    add(copy, 'span', entry.note, 'note');
    if (entry.detail) add(row, 'p', entry.detail, 'context');
    const cards = add(row, 'div', null, 'cards');
    new Set(people).forEach(p => personCard(cards, p));
  }

  const unknown = Array.from({length: 13}, (_, i) => i + 1)
    .filter(n => !data.seats.some(entry => entry.seat === n));
  document.getElementById('unknown').textContent = unknown.length
    ? '第' + unknown.join('、') + '席的任职者尚不明确。' : '';
  data.name_only.forEach(p => personCard(document.getElementById('name-only'), p));

  function revealSeat() {
    const target = document.getElementById(location.hash.slice(1));
    if (target?.parentElement !== seats) return;
    target.open = true;
    target.scrollIntoView({block: 'start'});
  }
  window.addEventListener('hashchange', revealSeat);
  revealSeat();
})();
