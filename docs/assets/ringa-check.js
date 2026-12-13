/* Checks a proposed Ringa word against the sound rules (data/phonology.json) and the
   dictionary. A JavaScript copy of tools/check_ringa.py's --candidate mode, used by
   suggest.html; tools/test_suggest.js keeps the two in step.

   RingaCheck(phonology, lexicon) -> { shape, morae, form, meaning }
     phonology: the object in data/phonology.json
     lexicon:   docs/data/lexicon.json entries ({word, meaning, pos, ...}) */
(function (root) {
  const PREFIXES = ['nyu', 'zo', 'zi', 'ju'];

  function RingaCheck(PHON, LEX) {
    const RULES = PHON.rules;
    const VOWELS = PHON.vowels.map(v => v.letter).join('');
    const CONS = PHON.consonants.map(c => c.letter).sort((a, b) => b.length - a.length);
    const isV = ch => ch !== undefined && VOWELS.includes(ch);

    /* A reason string if `word` breaks Ringa phonotactics, else null (check_ringa.shape_error). */
    function shapeError(word) {
      for (const bad of RULES.forbiddenLetters) if (word.includes(bad)) return `contains /${bad}/`;
      let i = 0;
      while (i < word.length) {
        if (isV(word[i])) i++;
        else {
          const c = CONS.find(c => word.startsWith(c, i));
          if (!c) return `letter '${word[i]}' is not in the alphabet`;
          const j = i + c.length;
          if (j < word.length && isV(word[j])) i = j + 1;
          else if (RULES.syllableFinal.includes(c) && i > 0) { i = j; continue; }
          else return `consonant '${c}' not followed by a vowel`;
        }
        if (i < word.length && word[i] === 'n' && (i + 1 === word.length || !(VOWELS + 'y').includes(word[i + 1]))) i++;
      }
      return null;
    }

    /* Each vowel is one mora; a syllable-final n is one more. */
    function morae(word) {
      const v = (word.match(new RegExp(`[${VOWELS}]`, 'g')) || []).length;
      const n = (word.match(new RegExp(`n(?![${VOWELS}y])`, 'g')) || []).length;
      return v + n;
    }

    /* Split into syllables for display: ["ka", "to"], ["rin", "pa"]. Only for words that pass shapeError. */
    function syllables(word) {
      const out = [];
      let i = 0;
      while (i < word.length) {
        let s = '';
        if (!isV(word[i])) { const c = CONS.find(c => word.startsWith(c, i)); s += c; i += c.length; }
        if (isV(word[i])) { s += word[i]; i++; }
        if (word[i] === 'n' && (i + 1 === word.length || !(VOWELS + 'y').includes(word[i + 1]))) { s += 'n'; i++; }
        out.push(s);
      }
      return out;
    }

    const strip = h => String(h).replace(/<[^>]+>/g, '');
    const ws = new Map();             // word without hyphens -> [entry, ...]
    for (const e of LEX) {
      const w = e.word.replace(/^-+|-+$/g, '');
      if (!ws.has(w)) ws.set(w, []);
      ws.get(w).push(e);
    }

    function known(tok) {
      if (ws.has(tok)) return true;
      if (tok.startsWith('in-') && known(tok.slice(3))) return true;
      if (tok.endsWith('esu') && ws.has(tok.slice(0, -3))) return true;
      return PREFIXES.some(p => tok.startsWith(p) && tok.length > p.length && known(tok.slice(p.length)));
    }

    function neighbours(a, b) {
      if (a === b || Math.abs(a.length - b.length) > 1) return false;
      if (a.length === b.length) { let d = 0; for (let i = 0; i < a.length; i++) d += a[i] !== b[i]; return d === 1; }
      if (a.length > b.length) [a, b] = [b, a];
      for (let i = 0; i < b.length; i++) if (b.slice(0, i) + b.slice(i + 1) === a) return true;
      return false;
    }

    /* Everything check_ringa.py --candidate says about a word, plus the entries involved.
       {status: 'OK'|'WARN'|'FAIL', fails:[{text, entries?}], warns:[{text, entries?}], morae, syllables} */
    function form(raw) {
      const w = raw.trim().toLowerCase();
      const fails = [], warns = [];
      const why = w ? shapeError(w) : 'empty';
      const m = why ? null : morae(w);
      if (why) fails.push({ kind: 'shape', text: `breaks the sound rules (${why})` });
      else if (m > RULES.maxMorae) fails.push({ kind: 'length', text: `${m} morae, the most is ${RULES.maxMorae}` });
      if (ws.has(w)) fails.push({ kind: 'clash', text: 'already in the dictionary', entries: ws.get(w) });
      for (const p of PREFIXES) {
        if (w.startsWith(p) && w.length > p.length && known(w.slice(p.length)))
          fails.push({ kind: 'prefix', text: `reads as ${p}- + ${w.slice(p.length)} (a grammar prefix on an existing word)`, entries: ws.get(w.slice(p.length)) });
      }
      if (w.endsWith('esu') && ws.has(w.slice(0, -3)))
        fails.push({ kind: 'prefix', text: `reads as ${w.slice(0, -3)} + the ordinal ending -esu`, entries: ws.get(w.slice(0, -3)) });
      for (const p of [...PREFIXES, 'in']) {
        if (w.startsWith(p) && !fails.some(f => f.kind === 'prefix'))
          warns.push({ kind: 'prefixlike', text: `starts with ${p}-, which learners may read as a prefix` });
      }
      if (!why && w && !(VOWELS + 'n').includes(w[w.length - 1]))
        warns.push({ kind: 'final', text: 'ends in a bare consonant: loans and interjections only, not core words' });
      const near = [...ws.keys()].filter(x => neighbours(w, x)).sort();
      if (near.length) warns.push({ kind: 'near', text: 'one letter away from', entries: near.flatMap(x => ws.get(x)) });
      return {
        word: w, status: fails.length ? 'FAIL' : warns.length ? 'WARN' : 'OK', fails, warns, morae: m,
        syllables: why ? [] : syllables(w),
      };
    }

    /* ----- meanings ----- */
    const STOP = new Set('a an the to of or and in on at for with by from as be is it its one any some no not very something someone thing things up out off do make get have kind sort way into over (neutral) informal casual'.split(' '));
    const senseKey = s => s.toLowerCase().replace(/\([^)]*\)/g, ' ').replace(/[^a-z' -]/g, ' ')
      .replace(/^\s*(to|a|an|the)\s+/, '').replace(/\s+/g, ' ').trim();
    const senses = m => strip(m).replace(/\([^)]*\)/g, ' ').split(/[,;/]/).map(senseKey).filter(Boolean);
    const content = s => senseKey(s).split(/[ -]/).filter(t => t.length > 2 && !STOP.has(t));
    const INDEX = LEX.map(e => ({ e, senses: senses(e.meaning), words: new Set(content(strip(e.meaning).replace(/\([^)]*\)/g, ' '))) }));

    /* Which dictionary words already cover an English meaning.
       same: an entry has exactly this sense; close: it shares a key word with it. */
    function meaning(text) {
      const asked = senses(text);
      const keys = new Set(asked.flatMap(content));
      const same = [], close = [];
      for (const it of INDEX) {
        const hit = asked.filter(s => it.senses.includes(s));
        if (hit.length) { same.push({ entry: it.e, sense: hit[0] }); continue; }
        const shared = [...keys].filter(k => it.words.has(k) || [...it.words].some(w => w === k + 's' || k === w + 's'));
        if (shared.length) close.push({ entry: it.e, shared });
      }
      close.sort((a, b) => b.shared.length - a.shared.length || a.entry.word.localeCompare(b.entry.word));
      return { senses: asked, same, close };
    }

    return { shapeError, morae, syllables, form, meaning, words: ws };
  }

  if (typeof module === 'object' && module.exports) module.exports = RingaCheck;
  else root.RingaCheck = RingaCheck;
})(typeof window !== 'undefined' ? window : globalThis);
