const split = document.querySelector('.split');
if (split) {
  const mobile = matchMedia('(max-width:900px)');
  const review = split.classList.contains('review');
  const paneNames = document.documentElement.lang === 'en' ? ['Answer sheet', document.querySelector('.editing') ? 'Review' : 'Overview'] : review ? ['Antwortblatt',document.querySelector('.editing')?'Prüfen':'Übersicht'] : ['Lektion','Abgabe'];
  const panes = document.createElement('div');
  panes.className = 'panes';
  let selected = review || split.dataset.active || location.hash === '#submit' || split.querySelector('.errorlist') ? 1 : 0;
  function refresh() {
    [...split.children].forEach((panel,i) => {
      panel.hidden = mobile.matches && i !== selected;
      panes.children[i].setAttribute('aria-pressed', i === selected);
    });
  }
  paneNames.forEach((name,i) => {
    const tab = document.createElement('button');
    tab.textContent = name;
    tab.onclick = () => {
      selected = i;
      refresh();
      if (panes.getBoundingClientRect().top <= 1) panes.scrollIntoView();
    };
    panes.append(tab);
  });
  split.before(panes);
  mobile.addEventListener('change',refresh);
  refresh();
}
if (split && location.hash === '#submit') {
  document.querySelector('#submit')?.scrollIntoView({block:'nearest'});
}
