(() => {
  'use strict';
  const one = (selector, scope = document) => scope.querySelector(selector);
  const all = (selector, scope = document) => Array.from(scope.querySelectorAll(selector));
  const normalize = value => value.toLocaleLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g, '').replace(/\s+/g, ' ').trim();
  const match = (text, query) => query.split(' ').every(word => text.includes(word));
  const navigation = one('nav');
  const menu = one('.menu');
  function toggleMenu(open) {
    navigation.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', String(open));
    one('use', menu).setAttribute('href', open ? '#i-close' : '#i-menu');
  }
  menu.addEventListener('click', () => toggleMenu(!navigation.classList.contains('open')));
  document.addEventListener('click', event => {
    if (!menu.contains(event.target)) toggleMenu(false);
  });
  const navLinks = all('nav a');
  function currentSection() {
    const y = one('header').offsetHeight + 64;
    const current = navLinks.filter(link => one(link.hash).getBoundingClientRect().top <= y).pop() || navLinks[0];
    if (!current.hasAttribute('aria-current')) {
      navLinks.forEach(link => link.removeAttribute('aria-current'));
      current.setAttribute('aria-current', 'location');
    }
  }
  window.addEventListener('scroll', currentSection, {passive: true});

  const features = all('.feature');
  let first = 0;
  const featureCount = () => getComputedStyle(one('.features')).gridTemplateColumns.split(' ').length;
  function showFeatures(step = 0) {
    const count = featureCount();
    first = (first + step * count + features.length) % features.length;
    features.forEach((card, index) => {
      const order = (index - first + features.length) % features.length;
      card.hidden = order >= count;
      card.style.order = order;
    });
    if (step) one('#featured-status').textContent = features.filter(card => !card.hidden)
      .map(card => one('h3', card).textContent).join('. ');
  }
  one('#previous').onclick = () => showFeatures(-1);
  one('#next').onclick = () => showFeatures(1);
  window.addEventListener('resize', () => { showFeatures(); currentSection(); });

  // Filter the server-rendered lists in place. Without JS every record remains readable.
  const browsers = new Map();
  const searchable = node => normalize([node.dataset.type, node.dataset.title, node.textContent].join(' '));
  all('.browser').forEach(browser => {
    const input = one('input', browser);
    const select = one('select', browser);
    const rows = all('.record', browser);
    const data = rows.map(searchable);
    const button = one('.more', browser);
    const count = one('.count', browser);
    const size = Number(browser.dataset.size);
    let expanded = false;
    function render() {
      const term = normalize(input.value);
      const visible = rows.filter((row, i) =>
        (!select.value || select.value === row.dataset.filter) && match(data[i], term));
      rows.forEach(row => { row.hidden = true; });
      const shown = expanded ? visible : visible.slice(0, size);
      shown.forEach(row => { row.hidden = false; });
      count.textContent = visible.length ? 'Showing ' + shown.length + ' of ' + visible.length : 'No matches. Try another term or group.';
      button.hidden = visible.length <= size;
      button.textContent = expanded ? 'Show fewer' : 'Show all ' + visible.length;
      button.setAttribute('aria-expanded', String(expanded));
      const note = one('.note', browser);
      if (note) note.hidden = select.value !== 'tests';
    }
    function reset() { expanded = false; render(); }
    input.addEventListener('input', reset);
    select.addEventListener('change', reset);
    button.onclick = () => {
      expanded = !expanded;
      render();
      if (!expanded) browser.scrollIntoView();
    };
    browsers.set(browser, row => {
      input.value = '';
      select.value = row.id === 'course' ? 'course' : browser.closest('#ledger') ? row.dataset.filter : '';
      expanded = rows.filter(r => !select.value || r.dataset.filter === select.value).indexOf(row) >= size;
      render();
    });
    render();
  });

  function reveal() {
    const target = document.getElementById(location.hash.slice(1));
    if (!target) return;
    const browser = target.id === 'library' ? one('.browser', target) : target.closest('.browser');
    if (browser) browsers.get(browser)(target);
    for (let node = target; node; node = node.parentElement) {
      if (node.tagName === 'DETAILS') node.open = true;
    }
    if (target.id === 'overview') window.scrollTo(0, 0);
    else (target.id === 'course' ? target.closest('details') : target).scrollIntoView({block: 'start'});
    if (target.matches('details')) one('summary', target).focus({preventScroll:true});
    if (target.matches('.video')) target.focus({preventScroll:true});
    currentSection();
  }
  window.addEventListener('hashchange', reveal);
  document.addEventListener('click', event => {
    const link = event.target.closest('a[href^="#"]');
    if (link && location.hash === link.hash) requestAnimationFrame(reveal);
  });

  const dialog = one('dialog');
  const query = one('#query');
  const results = one('.results');
  const items = all('[data-title]').map(node => ({
    node, content: searchable(node), label: node.dataset.type, title: node.dataset.title
  }));
  function runSearch() {
    const term = normalize(query.value);
    const matches = items.filter(item => match(item.content, term));
    if (term) {
      const rank = item => {
        const type = normalize(item.label);
        return type === term ? 0 : normalize(item.title).includes(term) || type.includes(term) ? 1 : 2;
      };
      matches.sort((a,b) => rank(a) - rank(b));
    }
    one('.search-count').textContent = matches.length ? matches.length + (matches.length === 1 ? ' result' : ' results') : 'No matches. Try “gravity”, “light” or “C11”.';
    results.replaceChildren();
    results.scrollTop = 0;
    matches.forEach(({node, label, title}) => {
      const link = document.createElement('a');
      const tag = document.createElement('small');
      tag.textContent = label;
      link.append(tag, document.createTextNode(title));
      link.href = node.id ? '#' + node.id : node.getAttribute('href');
      if (!node.id) { link.target = '_blank'; link.rel = 'noopener'; }
      link.onclick = () => dialog.close();
      results.append(link);
    });
  }
  function search() {
    toggleMenu(false);
    dialog.showModal();
    query.value = '';
    runSearch();
    query.focus();
  }
  one('.search-trigger').onclick = search;
  one('#dismiss').onclick = () => dialog.close();
  query.addEventListener('input', runSearch);
  dialog.addEventListener('click', event => {
    if (event.target !== dialog) return;
    const box = dialog.getBoundingClientRect();
    if (event.clientX < box.left || event.clientX > box.right || event.clientY < box.top || event.clientY > box.bottom) dialog.close();
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && navigation.classList.contains('open')) { toggleMenu(false); menu.focus(); }
    if (event.key === '/' && !event.ctrlKey && !event.altKey && !event.metaKey && !dialog.open &&
        !event.target.closest('input,select,textarea')) { event.preventDefault(); search(); }
  });
  one('#copy')?.addEventListener('click', async () => {
    const citation = one('#cite');
    const status = one('#copy-status');
    try {
      await navigator.clipboard.writeText(citation.textContent);
      status.textContent = 'Copied';
    } catch {
      const range = document.createRange();
      range.selectNodeContents(citation);
      window.getSelection().removeAllRanges();
      window.getSelection().addRange(range);
      status.textContent = 'Text selected. Use your device’s Copy command.';
    }
  });
  document.body.classList.add('ready');
  showFeatures();
  currentSection();
  if (location.hash) requestAnimationFrame(reveal);
})();
