/* Romanized Ringa -> Shibo (Unicode Private Use Area U+EE00–U+EEFF).
   Same rules as tools/shibo.py and ringa/font/specimen.html:
   code point = U+EE00 + 8*row + column; column 5 = bare consonant; row 23 = -n hook + punctuation. */
(function (root) {
  const V = 'aeiou';
  const C = ['', 'p', 'b', 't', 'd', 'k', 'g', 'f', 'v', 's', 'z', 'sh', 'j', 'h', 'm', 'n', 'ny', 'w', 'r', 'y', 'ts', 'dz', 'ch'];
  const BASE = 0xEE00;
  const SIGN = { n: 0xEEB8, '.': 0xEEB9, ',': 0xEEBA, '?': 0xEEBB, '!': 0xEEBC };
  const GEMI = { kk: 'k', gg: 'g', ss: 's', zz: 'z', tt: 't', dd: 'd', pp: 'p', bb: 'b', mm: 'm', ff: 'f', vv: 'v', hh: 'h', ww: 'w', rr: 'r', yy: 'y', tts: 'ts', ddz: 'dz', ssh: 'sh', tch: 'ch', nny: 'ny' };
  const GK = Object.keys(GEMI).sort((a, b) => b.length - a.length);
  const CL = C.filter(Boolean).sort((a, b) => b.length - a.length);
  const PLACE = { '': 'none', p: 'lips', b: 'lips', f: 'lips', v: 'lips', m: 'lips', w: 'lips', t: 'tip', d: 'tip', s: 'tip', z: 'tip', n: 'tip', r: 'tip', ts: 'tip', dz: 'tip', sh: 'palate', j: 'palate', ny: 'palate', y: 'palate', ch: 'palate', k: 'back', g: 'back', h: 'back' };
  const cp = (c, v) => BASE + 8 * C.indexOf(c) + (v == null ? 5 : V.indexOf(v));
  const ch = n => String.fromCodePoint(n);

  function syllabify(word) {
    const w = word.toLowerCase();
    if (!/^[a-z']+$/.test(w)) throw `“${word}”: only Ringa letters are allowed`;
    const out = []; let i = 0;
    while (i < w.length) {
      const hit = GK.find(g => w.startsWith(g, i) && i + g.length < w.length && V.includes(w[i + g.length]));
      if (hit) { const b = GEMI[hit]; out.push([b, null, '']); i += hit.length - b.length; continue; }
      const c = CL.find(c => w.startsWith(c, i)) || '';
      if (!c && !V.includes(w[i])) throw `“${word}”: “${w[i]}” is not a Ringa letter`;
      const j = i + c.length;
      if (j === w.length && c) { out.push([c, null, '']); break; }
      if (j >= w.length || !V.includes(w[j])) throw `“${word}”: “${c}” needs a vowel after it (no clusters in Ringa)`;
      const v = w[j]; i = j + 1; let n = '';
      if (w[i] === 'n') {
        const nx = w[i + 1] || '';
        if (nx === "'") { n = 'n'; i += 2; }
        else if (nx === '' || (!V.includes(nx) && nx !== 'y' && nx !== 'n')) { n = 'n'; i += 1; }
        else if (nx === 'n') { if (!(V + 'y').includes(w[i + 2] || '#')) throw `“${word}”: “nn” must be followed by a vowel`; n = 'n'; i += 1; }
      }
      out.push([c, v, n]);
    }
    return out;
  }

  /* -> [{s: sign, l: label}] ; spaces kept as {s:' ', l:null} */
  function units(text) {
    const out = [];
    const toks = text.match(/[A-Za-z']+|[.,?!]|[\s\-–—]+|./g) || [];
    for (const t of toks) {
      if (/^[A-Za-z']/.test(t)) {
        for (const [c, v, n] of syllabify(t)) {
          out.push({ s: ch(cp(c, v)), l: v == null ? c + ' (bare)' : c + v, c, v });
          if (n) out.push({ s: ch(SIGN.n), l: '-n' });
        }
      } else if (SIGN[t] && t !== 'n') out.push({ s: ch(SIGN[t]), l: t });
      else if (/^[\s\-–—]+$/.test(t)) out.push({ s: t.includes(' ') ? ' ' : '', l: null });
      else throw `“${t}” is not part of Ringa writing`;
    }
    return out;
  }

  /* Forgiving version for display: unknown bits are dropped, never throws. */
  function convert(text, { spaces = true } = {}) {
    let s = '';
    for (const tok of text.split(/(\s+)/)) {
      if (/^\s+$/.test(tok)) { if (spaces) s += ' '; continue; }
      try { s += units(tok).map(u => u.s).join(''); } catch (e) { /* skip */ }
    }
    return s;
  }

  /* Romanized Ringa -> Shibo LETTERS (U+EEC0 + position in a-z, U+EEDA = apostrophe).
     The spelling is kept letter for letter; the Shibo font's ligatures draw it as syllables.
     Unknown bits are dropped, like convert(). */
  const LETTERS = 0xEEC0, SEP = 0xEEDA;
  function toLetters(text) {
    let s = '';
    for (const t of text.match(/[A-Za-z']+|[.,?!]|\s+|./g) || []) {
      if (/^[A-Za-z']/.test(t)) {
        try { syllabify(t); } catch (e) { continue; }
        for (const c of t.toLowerCase()) s += ch(c === "'" ? SEP : LETTERS + c.charCodeAt(0) - 97);
      } else if (SIGN[t] && t !== 'n') s += ch(SIGN[t]);
      else if (/^\s+$/.test(t)) s += t;
    }
    return s;
  }

  /* Shibo (Private Use Area) -> romanized Ringa, the reverse of convert().
     Lets search boxes accept Shibo text (issues 16 and 20). Non-Shibo characters pass through. */
  const SIGN_R = Object.fromEntries(Object.entries(SIGN).map(([k, v]) => [v, k]));
  const GEM_LEAD = { sh: 's', ch: 't', ts: 't', dz: 'd', ny: 'n' };
  const hasShibo = t => /[\uEE00-\uEEFF]/.test(t);
  function toLatin(text) {
    const cps = Array.from(text);
    const at = i => (cps[i] ? cps[i].codePointAt(0) : 0);
    let out = '';
    for (let i = 0; i < cps.length; i++) {
      const n = at(i);
      if (n < BASE || n > BASE + 0xFF) { out += cps[i]; continue; }
      if (n >= LETTERS && n < SEP) { out += String.fromCharCode(97 + n - LETTERS); continue; }   // Shibo letters
      if (n === SEP) { out += "'"; continue; }
      if (SIGN_R[n] === 'n') {                 // -n hook; before a vowel or y-syllable write n' so it is not read as na/ya...
        const nx = at(i + 1), row = (nx - BASE) >> 3, col = (nx - BASE) & 7;
        out += (nx >= BASE && nx < SIGN.n && (row === 0 || C[row] === 'y') && col < 5) ? "n'" : 'n';
        continue;
      }
      if (SIGN_R[n]) { out += SIGN_R[n]; continue; }
      const row = (n - BASE) >> 3, col = (n - BASE) & 7, c = C[row];
      if (c === undefined || col > 5) continue;
      if (col === 5) {                         // bare consonant: geminate before the same consonant, else word-final
        const nx = at(i + 1);
        const same = nx >= BASE && nx < SIGN.n && C[(nx - BASE) >> 3] === c && ((nx - BASE) & 7) < 5;
        out += same ? (GEM_LEAD[c] || c) : c;
        continue;
      }
      out += c + V[col];
    }
    return out;
  }

  root.Shibo = { V, C, BASE, SIGN, PLACE, LETTERS, SEP, cp, ch, syllabify, units, convert, toLetters, toLatin, hasShibo };
})(window);
