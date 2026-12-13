/* Shared header, footer, theme switch and Shibo rendering for every page. */
(function () {
  const PAGES = [
    ['index.html', 'Home'],
    ['dictionary.html', 'Dictionary'],
    ['learn.html', 'Learn'],
    ['script.html', 'Shibo script'],
    ['texts.html', 'Texts'],
    ['translator.html', 'Translator'],
    ['suggest.html', 'Suggest'],
    ['ringa/index.html', 'Reference'],
  ];
  // reference pages live in ringa/ (built by tools/build_docs.py, with <base href="../">)
  const here = /\/ringa\/[^/]*$/.test(location.pathname) ? 'ringa/index.html'
    : (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  const S = window.Shibo;

  const stamp = S.convert('ri');
  const header = document.createElement('header');
  header.className = 'top';
  header.innerHTML = `<div class="wrap">
    <a class="brand" href="index.html" aria-label="Ringa home"><span class="stamp sh" aria-hidden="true">${stamp}</span>Ringa</a>
    <nav class="nav" id="nav" aria-label="Main">${PAGES.map(([h, t]) =>
      `<a href="${h}"${h === here ? ' aria-current="page"' : ''}><span>${t}</span></a>`).join('')}</nav>
    <div class="tools">
    <button class="menu" id="menu" aria-expanded="false" aria-controls="nav" aria-label="Menu"><span class="bars" aria-hidden="true"></span></button>
    <button class="fontbtn" id="shibofont" aria-pressed="false" aria-label="Switch Shibo script between regular and sans">Shibo: Regular</button>
    <button class="iconbtn" id="theme" aria-label="Switch light or dark"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 0 0 18z" fill="currentColor"/></svg></button>
    </div>
  </div>`;
  document.body.prepend(header);

  /* Pick the header layout that fits: one row, nav on a second row (.stack),
     or nav behind a Menu button (.compact). Measured, so it holds at any zoom,
     font or window size, and when pages are added to the nav. */
  const nav = header.querySelector('.nav'), menuBtn = header.querySelector('#menu'), tools = header.querySelector('.tools');
  const navFits = () => nav.scrollWidth <= nav.clientWidth + 1;
  const fitHeader = () => {
    header.classList.remove('stack', 'compact', 'tight');
    if (navFits()) return;
    header.classList.add('stack');
    if (navFits()) return;
    header.classList.remove('stack');
    header.classList.add('compact');
    // very narrow phones: drop the "Shibo:" prefix so brand and buttons stay on one line
    const top = el => el.getBoundingClientRect().top;
    if (top(tools) > top(header.querySelector('.brand')) + 20) header.classList.add('tight');
  };
  const setMenu = open => {
    header.classList.toggle('open', open);
    menuBtn.setAttribute('aria-expanded', open);
  };
  menuBtn.onclick = () => setMenu(!header.classList.contains('open'));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && header.classList.contains('open')) { setMenu(false); menuBtn.focus(); }
  });
  fitHeader();
  let fitQueued = 0;
  addEventListener('resize', () => { cancelAnimationFrame(fitQueued); fitQueued = requestAnimationFrame(fitHeader); });
  if (document.fonts) document.fonts.ready.then(fitHeader);

  const foot = document.createElement('footer');
  foot.className = 'foot';
  foot.innerHTML = `<div class="wrap">
    <div><span class="sh" aria-hidden="true">${S.convert('ringa')}</span>Ringa, a constructed language, and Shibo, its script.</div>
    <nav>${PAGES.map(([h, t]) => `<a href="${h}">${t}</a>`).join('')}<a href="https://github.com/pastelrbx/tester/tree/main/data">Source on GitHub</a></nav>
  </div>`;
  document.body.append(foot);


  const root = document.documentElement;
  const saved = localStorage.getItem('ringa-theme');
  if (saved) root.dataset.theme = saved;
  document.getElementById('theme').onclick = () => {
    const dark = root.dataset.theme ? root.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    root.dataset.theme = dark ? 'light' : 'dark';
    localStorage.setItem('ringa-theme', root.dataset.theme);
  };

  const fontBtn = document.getElementById('shibofont');
  const savedFont = localStorage.getItem('ringa-shibo-font');
  if (savedFont === 'sans') root.dataset.shiboFont = 'sans';
  const syncFontBtn = () => {
    const sans = root.dataset.shiboFont === 'sans';
    fontBtn.setAttribute('aria-pressed', sans);
    fontBtn.innerHTML = '<span class="pre">Shibo: </span>' + (sans ? 'Sans' : 'Regular');
    fontBtn.title = 'Shibo script style';
  };
  syncFontBtn();
  fontBtn.onclick = () => {
    root.dataset.shiboFont = root.dataset.shiboFont === 'sans' ? 'regular' : 'sans';
    localStorage.setItem('ringa-shibo-font', root.dataset.shiboFont);
    syncFontBtn();
    fitHeader();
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

})();
