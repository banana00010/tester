/* Shared header, footer, theme switch and Shibo rendering for every page. */
(function () {
  const PAGES = [
    ['index.html', 'Home'],
    ['dictionary.html', 'Dictionary'],
    ['learn.html', 'Learn'],
    ['script.html', 'Shibo script'],
    ['texts.html', 'Texts'],
    ['translator.html', 'Translator'],
  ];
  const here = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  const S = window.Shibo;

  const stamp = S.convert('ri');
  const header = document.createElement('header');
  header.className = 'top';
  header.innerHTML = `<div class="wrap">
    <a class="brand" href="index.html" aria-label="Ringa home"><span class="stamp sh" aria-hidden="true">${stamp}</span>Ringa</a>
    <nav class="nav" id="nav" aria-label="Main">${PAGES.map(([h, t]) =>
      `<a href="${h}"${h === here ? ' aria-current="page"' : ''}${h === 'translator.html' ? ' class="soon"' : ''}>${t}</a>`).join('')}</nav>
    <button class="iconbtn" id="theme" aria-label="Switch light or dark"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 0 0 18z" fill="currentColor"/></svg></button>
    <button class="iconbtn menu" id="menu" aria-label="Menu" aria-expanded="false">☰</button>
  </div>`;
  document.body.prepend(header);

  const foot = document.createElement('footer');
  foot.className = 'foot';
  foot.innerHTML = `<div class="wrap">
    <div><span class="sh" aria-hidden="true">${S.convert('ringa')}</span>Ringa, a constructed language, and Shibo, its script.</div>
    <nav>${PAGES.map(([h, t]) => `<a href="${h}">${t}</a>`).join('')}<a href="https://github.com/pastelrbx/tester/tree/main/ringa">Source on GitHub</a></nav>
  </div>`;
  document.body.append(foot);

  const nav = document.getElementById('nav'), menu = document.getElementById('menu');
  menu.onclick = () => { const o = nav.classList.toggle('open'); menu.setAttribute('aria-expanded', o); };

  const root = document.documentElement;
  const saved = localStorage.getItem('ringa-theme');
  if (saved) root.dataset.theme = saved;
  document.getElementById('theme').onclick = () => {
    const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    root.dataset.theme = dark ? 'light' : 'dark';
    localStorage.setItem('ringa-theme', root.dataset.theme);
  };

  /* <span data-shibo="Pan obu kindu su eda!"></span> -> Shibo text */
  window.renderShibo = function (scope = document) {
    scope.querySelectorAll('[data-shibo]').forEach(el => {
      const t = S.convert(el.dataset.shibo);
      if (el.classList.contains('pagehead')) el.setAttribute('data-shibo-glyphs', t), el.style.setProperty('--g', `"${t}"`);
      else { el.textContent = t; el.classList.add('sh'); el.setAttribute('aria-label', el.dataset.shibo); el.title = el.dataset.shibo; }
    });
  };
  renderShibo();

  /* <div class="ilg" data-g="Apo:apple|obu:OBJ|mi:I|su:SUBJ|eda:eat"> -> word-by-word gloss.
     All-caps glosses are grammar (particles red, prefixes blue when written PFX-word). */
  window.renderGloss = function (scope = document) {
    scope.querySelectorAll('.ilg[data-g]').forEach(el => {
      el.innerHTML = el.dataset.g.split('|').map(pair => {
        const k = pair.indexOf(':');
        const w = pair.slice(0, k), g = pair.slice(k + 1);
        const cls = /^[A-Z?.]+$/.test(g) ? 'p' : /^[A-Z]+-/.test(g) ? 'x' : '';
        return `<span class="${cls}"><b>${w}</b><small>${g}</small></span>`;
      }).join('');
    });
  };
  renderGloss();

  /* fade-in on scroll */
  const io = 'IntersectionObserver' in window && new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('in'));
})();
