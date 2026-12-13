// Ringa <-> English translation engine. Pure functions, no DOM.
// tools/build_translator.py inlines this file into docs/translator.html.
// Grammar source: ringa/02-grammar.md. Dictionary: data/lexicon/ (passed in as LEX by tools/build_translator.py).
// FUNC below gives the parser each grammar word's role; tools/test_translator.js checks that every one
// of them is a dictionary word, so the engine cannot invent grammar words the data does not have.
function makeRinga(LEX) {
'use strict';

// ------------------------------------------------------------------ grammar words
// Particles, prepositions and other closed-class words, with their English role.
const FUNC = {
  su: { p: 'part', g: 'SUBJ', m: 'subject marker' },
  obu: { p: 'part', g: 'OBJ', m: 'object marker' },
  tema: { p: 'part', g: 'TOPIC', m: 'topic marker' },
  de: { p: 'part', g: 'of', m: 'of (possessed de possessor)' },
  na: { p: 'part', g: 'to', m: 'to, toward' },
  bi: { p: 'part', g: 'with/at', m: 'at, by means of' },
  kue: { p: 'part', g: '?', m: 'question marker' },
  anka: { p: 'part', g: 'also', m: 'also, too' },
  e: { p: 'conj', g: 'and', m: 'and' },
  ya: { p: 'part', g: 'yes/right?', m: 'yes; at the end: right?' },
  nei: { p: 'interj', g: 'no', m: 'no' },
  po: { p: 'part', g: 'please', m: 'please (politeness)' },
  o: { p: 'conj', g: 'or', m: 'or' },
  aba: { p: 'conj', g: 'but', m: 'but' },
  kauza: { p: 'conj', g: 'because', m: 'because (ends its clause)' },
  aga: { p: 'conj', g: 'if', m: 'if (ends its clause)' },
  dan: { p: 'conj', g: 'than', m: 'than' },
  mera: { p: 'adv', g: 'more', m: 'more' },
  masima: { p: 'adv', g: 'most', m: 'most' },
  poru: { p: 'prep', g: 'for', m: 'for' },
  kontora: { p: 'prep', g: 'against', m: 'against' },
  minu: { p: 'prep', g: 'without', m: 'without' },
  bifo: { p: 'prep', g: 'before', m: 'before' },
  posu: { p: 'prep', g: 'after', m: 'after' },
  supura: { p: 'prep', g: 'above', m: 'above, on' },
  subu: { p: 'prep', g: 'under', m: 'under' },
  toran: { p: 'prep', g: 'through', m: 'through' },
  intera: { p: 'prep', g: 'between', m: 'between' },
  fon: { p: 'prep', g: 'from', m: 'from' },
  dito: { p: 'dem', g: 'this', m: 'this' },
  dato: { p: 'dem', g: 'that', m: 'that' },
};
const PREP_R = Object.keys(FUNC).filter(k => FUNC[k].p === 'prep');
const NUM_EN = ['zero', 'one', 'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten'];
const NUM_R = ['', 'un', 'du', 'tiri', 'fia', 'fifu', 'se', 'sete', 'oto', 'nove', 'deka'];

// ------------------------------------------------------------------ dictionary indexes
const byRinga = {};          // ringa word -> [entry]
const byEnglish = {};        // english sense -> [{r, p, rank}]
function senses(m) {
  return m.replace(/\([^)]*\)/g, '').split(/[,;\/]| or /).map(s => s.trim().toLowerCase().replace(/^(to|be) /, ''))
    .filter(Boolean);
}
for (const e of LEX) {
  (byRinga[e.r] = byRinga[e.r] || []).push(e);
  if (e.p === 'num') continue;
  senses(e.m).forEach((s, k) => {
    (byEnglish[s] = byEnglish[s] || []).push({ r: e.r, p: e.p === 'adj/v' ? 'adj' : e.p, rank: k });
  });
}
for (const [r, f] of Object.entries(FUNC)) if (!byRinga[r]) byRinga[r] = [{ r, p: f.p, m: f.m, e: '', s: 'Grammar words' }];
// quantifiers (aro all, manige many ...): English word -> Ringa, placed before the noun like a number
const DET_R = {};
for (const e of LEX) if (e.p === 'det') senses(e.m).forEach(s => { s = s.replace(/^an? /, ''); if (!DET_R[s]) DET_R[s] = e.r; });
// English words the dictionary spells differently, or that have one clear Ringa choice
const EN_EXTRA = {
  mom: 'mama', mum: 'mama', dad: 'papa', kid: 'kindu', boyfriend: 'patonu', girlfriend: 'patonu',
  husband: 'patonu', wife: 'patonu', people: 'peso', grandma: 'oma', grandpa: 'opa', home: 'hausu',
  love: 'ribu', hello: 'hayo', hi: 'hayo', hey: 'hayo', goodbye: 'chao', bye: 'chao', thanks: 'gurashi',
  sorry: 'padon', pardon: 'padon', welcome: 'verukon', wow: 'vau', ah: 'aa', phone: 'terefon', tv: 'tivi', plane: 'avion',
  ship: 'boto', street: 'ruta', town: 'dorupu', village: 'dorupu', listen: 'hore', talk: 'tara',
  shut: 'shuda', close: 'shuda', look: 'veda', watch: 'veda', fix: 'repara', ask: 'furaga', best: 'purima',
  first: 'purima', ill: 'siku', hurt: 'siku', nice: 'gudo', great: 'subera', big: 'guroto', large: 'guroto',
  little: 'piti', tiny: 'piti', hard: 'difi', beast: 'besuta',
  liquor: 'arukoru', drive: 'rija', learn: 'apuna', study: 'apuna', glad: 'gurado', afraid: 'tima', mad: 'ira',
  loud: 'rauto', pretty: 'bera', lovely: 'bera', silent: 'sira', light: null,
};
function enLookup(w) {
  const list = (byEnglish[w] || []).slice();
  if (EN_EXTRA[w] && !list.some(x => x.r === EN_EXTRA[w])) {
    const e = byRinga[EN_EXTRA[w]];
    if (e) list.unshift({ r: EN_EXTRA[w], p: e[0].p, rank: -1 });
  }
  return list.sort((a, b) => a.rank - b.rank);
}
function gloss1(r) {             // the first English sense of a Ringa word
  if (FUNC[r]) return FUNC[r].g;
  const e = byRinga[r];
  if (!e) return null;
  if (e[0].p === 'num') return NUM_WORD(+e[0].m);
  return senses(e[0].m)[0] || e[0].m;
}
function NUM_WORD(n) { return n <= 10 ? NUM_EN[n] : n === 100 ? 'hundred' : n === 1000 ? 'thousand' : String(n); }

// ------------------------------------------------------------------ English morphology
const IRR = {   // base: [past, participle]
  be: ['was', 'been'], eat: ['ate', 'eaten'], see: ['saw', 'seen'], go: ['went', 'gone'], come: ['came', 'come'],
  drink: ['drank', 'drunk'], give: ['gave', 'given'], take: ['took', 'taken'], have: ['had', 'had'],
  make: ['made', 'made'], do: ['did', 'done'], say: ['said', 'said'], speak: ['spoke', 'spoken'],
  sit: ['sat', 'sat'], stand: ['stood', 'stood'], ride: ['rode', 'ridden'], run: ['ran', 'run'],
  fly: ['flew', 'flown'], swim: ['swam', 'swum'], buy: ['bought', 'bought'], sell: ['sold', 'sold'],
  break: ['broke', 'broken'], read: ['read', 'read'], write: ['wrote', 'written'], teach: ['taught', 'taught'],
  sleep: ['slept', 'slept'], think: ['thought', 'thought'], know: ['knew', 'known'],
  understand: ['understood', 'understood'], forget: ['forgot', 'forgotten'], lose: ['lost', 'lost'],
  win: ['won', 'won'], fall: ['fell', 'fallen'], shine: ['shone', 'shone'], sing: ['sang', 'sung'],
  become: ['became', 'become'], hear: ['heard', 'heard'], wake: ['woke', 'woken'], shut: ['shut', 'shut'],
  rise: ['rose', 'risen'], drive: ['drove', 'driven'], feel: ['felt', 'felt'], find: ['found', 'found'],
  get: ['got', 'gotten'], tell: ['told', 'told'], bring: ['brought', 'brought'], meet: ['met', 'met'],
  leave: ['left', 'left'], put: ['put', 'put'], seek: ['sought', 'sought'], seize: ['seized', 'seized'],
  can: ['could', 'could'], hurt: ['hurt', 'hurt'], let: ['let', 'let'],
};
const PAST2BASE = {}, PART2BASE = {};
for (const [b, [p, pp]] of Object.entries(IRR)) { PAST2BASE[p] = b; PART2BASE[pp] = b; }
const IRR_PL = { children: 'child', people: 'person', men: 'man', women: 'woman', mice: 'mouse', feet: 'foot',
  teeth: 'tooth', kids: 'kid', fish: 'fish', sheep: 'sheep' };
const PL_IRR = { child: 'children', person: 'people', man: 'men', woman: 'women', mouse: 'mice', foot: 'feet',
  tooth: 'teeth', fish: 'fish', sheep: 'sheep', shoes: 'shoes', glasses: 'glasses', clothes: 'clothes',
  money: 'money', wifi: 'wifi' };
const COMP = { better: ['good', 'comp'], best: ['good', 'sup'], worse: ['bad', 'comp'], worst: ['bad', 'sup'],
  more: ['more', ''], most: ['most', ''] };
const MASS = new Set('water coffee tea milk juice bread rice meat fruit sugar salt wine alcohol chocolate salad music money paper electricity fire rain snow wind time medicine pizza clothes wifi internet light love sky world family'.split(' '));
const VOWEL_START = /^[aeiou]/;

// Candidate (base, inflection) pairs for an English word form.
function lemmas(w) {
  const out = [[w, '']];
  const add = (b, i) => { if (b && b.length > 1) out.push([b, i]); };
  if (PAST2BASE[w]) add(PAST2BASE[w], 'past');
  if (PART2BASE[w]) add(PART2BASE[w], 'part');
  if (IRR_PL[w]) add(IRR_PL[w], 'pl');
  if (COMP[w]) add(COMP[w][0], COMP[w][1]);
  if (w === 'has') add('have', '3s');
  if (w === 'does') add('do', '3s');
  const dbl = s => (s.length > 2 && s[s.length - 1] === s[s.length - 2]) ? s.slice(0, -1) : null;
  if (/ies$/.test(w)) { add(w.slice(0, -3) + 'y', 'pl'); add(w.slice(0, -3) + 'y', '3s'); }
  if (/(s|sh|ch|x|o)es$/.test(w)) { add(w.slice(0, -2), 'pl'); add(w.slice(0, -2), '3s'); }
  if (/[^s]s$/.test(w)) { add(w.slice(0, -1), 'pl'); add(w.slice(0, -1), '3s'); }
  if (/ied$/.test(w)) add(w.slice(0, -3) + 'y', 'past');
  if (/ed$/.test(w)) { add(w.slice(0, -2), 'past'); add(w.slice(0, -1), 'past'); add(dbl(w.slice(0, -2)), 'past'); }
  if (/ing$/.test(w)) { add(w.slice(0, -3), 'ing'); add(w.slice(0, -3) + 'e', 'ing'); add(dbl(w.slice(0, -3)), 'ing'); }
  if (/ier$/.test(w)) add(w.slice(0, -3) + 'y', 'comp');
  if (/iest$/.test(w)) add(w.slice(0, -4) + 'y', 'sup');
  if (/er$/.test(w)) { add(w.slice(0, -2), 'comp'); add(w.slice(0, -1), 'comp'); add(dbl(w.slice(0, -2)), 'comp'); }
  if (/est$/.test(w)) { add(w.slice(0, -3), 'sup'); add(w.slice(0, -2), 'sup'); add(dbl(w.slice(0, -3)), 'sup'); }
  return out;
}
function enPlural(n) {
  if (PL_IRR[n]) return PL_IRR[n];
  if (/[^aeiou]y$/.test(n)) return n.slice(0, -1) + 'ies';
  if (/(s|sh|ch|x)$/.test(n)) return n + 'es';
  return n + 's';
}
function en3s(v) {
  if (v === 'have') return 'has'; if (v === 'be') return 'is'; if (v === 'do') return 'does'; if (v === 'go') return 'goes';
  if (/[^aeiou]y$/.test(v)) return v.slice(0, -1) + 'ies';
  if (/(s|sh|ch|x|o)$/.test(v)) return v + 'es';
  return v + 's';
}
const DOUBLE = new Set(['grab', 'stop', 'plan', 'drop', 'shop']);
function enPast(v) {
  if (IRR[v]) return IRR[v][0];
  if (/e$/.test(v)) return v + 'd';
  if (/[^aeiou]y$/.test(v)) return v.slice(0, -1) + 'ied';
  if (DOUBLE.has(v)) return v + v[v.length - 1] + 'ed';
  return v + 'ed';
}
function enIng(v) {
  if (v === 'be') return 'being';
  if (/ie$/.test(v)) return v.slice(0, -2) + 'ying';
  if (/[^e]e$/.test(v)) return v.slice(0, -1) + 'ing';
  if (DOUBLE.has(v) || ['run', 'swim', 'sit', 'win', 'shut', 'put', 'get'].includes(v)) return v + v[v.length - 1] + 'ing';
  return v + 'ing';
}

// ------------------------------------------------------------------ English word classes
const EN = {
  det: new Set(['a', 'an', 'the', 'some', 'any']),
  poss: { my: 'mi', your: 'tu', his: 'ono', her: 'ona', its: 'eto', our: 'jumi', their: 'juonu' },
  pron: { i: 'mi', me: 'mi', myself: 'mi', you: 'tu', he: 'ono', him: 'ono', she: 'ona', it: 'eto', we: 'jumi', us: 'jumi',
    they: 'juonu', them: 'juonu', mine: 'mi', yours: 'tu', 'y\'all': 'jutu' },
  dem: { this: 'dito', that: 'dato', these: 'dito', those: 'dato' },
  be: new Set(['am', 'is', 'are', 'was', 'were', 'be', 'been', 'being']),
  pastAux: new Set(['did', 'was', 'were', 'had']),
  futAux: new Set(['will', 'shall', 'would']),
  doAux: new Set(['do', 'does', 'did']),
  helper: { can: 'kan', could: 'kan', must: 'muse', should: 'muse' },
  neg: new Set(['not', 'never']),
  prep: { in: 'in', at: 'in', inside: 'in', on: 'in', to: 'na', into: 'na', toward: 'na', towards: 'na', with: 'bi', by: 'bi',
    for: 'poru', against: 'kontora', without: 'minu', before: 'bifo', after: 'posu', above: 'supura', over: 'supura',
    under: 'subu', below: 'subu', through: 'toran', between: 'intera', of: 'de', from: 'fon' },
  wh: { what: 'wato', which: 'wato', who: 'wi', whom: 'wi', where: 'wara', when: 'wen', why: 'wa', how: 'hu' },
  time: { now: 'nun', today: 'hoite', yesterday: 'gesuta', tomorrow: 'imogen', tonight: 'nota' },
  interj: { hello: 'hayo', hi: 'hayo', hey: 'hayo', bye: 'chao', goodbye: 'chao', thanks: 'gurashi', sorry: 'padon', pardon: 'padon',
    welcome: 'verukon', wow: 'vau', ah: 'aa', yes: 'ya', yeah: 'ya', no: 'nei', ok: 'ya', okay: 'ya' },
  sub: { because: 'kauza', if: 'aga', when: 'wen' },
};
const MOTION = new Set(['va', 'komen', 'ran', 'wanda', 'furai', 'suimu', 'rija', 'intora', 'daun', 'kuraimu']);

// Turn English text into a list of tokens (contractions expanded).
function enTokens(s) {
  s = ' ' + s.toLowerCase().replace(/[’‘]/g, "'") + ' ';
  s = s.replace(/\bwon't\b/g, 'will not').replace(/\bcan't\b/g, 'can not').replace(/\bcannot\b/g, 'can not')
    .replace(/\bshan't\b/g, 'shall not').replace(/n't\b/g, ' not').replace(/'m\b/g, ' am').replace(/'re\b/g, ' are')
    .replace(/'ll\b/g, ' will').replace(/'ve\b/g, ' have').replace(/'d\b/g, ' would')
    .replace(/\b(it|he|she|that|this|what|where|who|there|here|how|when|why)'s\b/g, '$1 is')
    .replace(/s'(?=\s)/g, "s 's").replace(/'s\b/g, " 's").replace(/\bgonna\b/g, 'going to').replace(/\bwanna\b/g, 'want to');
  return (s.match(/'s|[a-z]+(?:-[a-z]+)*|\d+|[,;:]/g) || []);
}

// What can an English token be? Returns {kind, ...}
function classify(w) {
  const c = { w, kinds: new Set(), cands: [] };
  for (const [base, infl] of lemmas(w)) {
    for (const x of enLookup(base)) {
      if (x.p === 'gram' || x.p === 'int' || x.p === 'interj' || x.p === 'conj') continue;
      if (x.p === 'pron') continue;
      if ((infl === 'past' || infl === 'part' || infl === 'ing' || infl === '3s') && x.p !== 'v') continue;
      if (infl === 'pl' && x.p !== 'n') continue;
      if ((infl === 'comp' || infl === 'sup') && x.p !== 'adj') continue;
      c.cands.push({ r: x.r, p: x.p, base, infl, rank: x.rank + (infl ? 0.5 : 0) });
      c.kinds.add(x.p);
    }
  }
  c.cands.sort((a, b) => a.rank - b.rank);
  return c;
}
function pick(c, pos) {
  const hit = c.cands.find(x => x.p === pos);
  return hit || null;
}

// ------------------------------------------------------------------ English -> Ringa
let NAMES = new Set();
function enToRinga(text) {
  const notes = new Set(), unknown = new Set();
  // capitalized words inside a sentence are names: keep them as they are
  NAMES = new Set();
  for (const m of text.matchAll(/\b([A-Z][a-z]+)\b/g)) if (m[1] !== 'I' && !classify(m[1].toLowerCase()).cands.length) NAMES.add(m[1].toLowerCase());
  const sentences = (text.match(/[^.!?]+[.!?]*/g) || []).map(s => s.trim()).filter(Boolean);
  const out = sentences.map(s => {
    const end = (s.match(/[.!?]+$/) || ['.'])[0][0];
    const toks = enTokens(s.replace(/[.!?]+$/, ''));
    return translateSentence(toks, end, notes, unknown);
  }).filter(Boolean);
  return { ringa: out.join(' '), notes: [...notes], unknown: [...unknown] };
}

function translateSentence(toks, end, notes, unknown) {
  // interjections at the start stand alone: "Hello!", "Yes, ..."
  const pre = [];
  while (toks.length && (EN.interj[toks[0]] || (toks[0] === 'thank' && toks[1] === 'you') || toks[0] === ',')) {
    if (toks[0] === ',') { toks.shift(); continue; }
    if (toks[0] === 'thank') { pre.push('gurashi'); toks.splice(0, 2); continue; }
    if ((toks[0] === 'good') && false) break;
    pre.push(EN.interj[toks.shift()]);
  }
  // set phrases
  const joined = toks.join(' ');
  const SET = { 'good morning': 'mogen gudo', 'good night': 'nota gudo', 'good evening': 'aben gudo',
    'good day': 'dagu gudo', 'see you': 'chao', 'thank you': 'gurashi', 'you are welcome': 'verukon',
    'me too': 'mi anka', 'i do not know': 'mi su nyukena', 'excuse me': 'padon', 'how are you': 'tu su hu kue' };
  let body;
  if (SET[joined] !== undefined) body = SET[joined] + (SET[joined].endsWith('kue') ? '' : '');
  else if (toks.length) body = translateClauses(toks, end === '?', notes, unknown);
  const parts = [];
  if (pre.length) parts.push(cap(pre.join(', ')) + (body ? ',' : (end === '?' ? '?' : '!')));
  if (body) {
    const q = end === '?' && !/\bkue$/.test(body) ? ' kue' : '';
    parts.push((pre.length ? body : cap(body)) + q + (end === '?' ? '?' : end === '!' ? '!' : '.'));
  }
  return parts.join(' ');
}
const cap = s => s.replace(/^(«?)([a-z])/, (m, a, b) => a + b.toUpperCase());

// Split a sentence at clause links (but, because, if, when, and+new subject).
function translateClauses(toks, isQ, notes, unknown) {
  // leading subordinate: "if you come, I eat" / "because ..., ..."
  const first = toks[0];
  if (EN.sub[first] && !(first === 'when' && isQ)) {
    const comma = toks.indexOf(',');
    if (comma > 0) {
      const sub = clause(toks.slice(1, comma), false, notes, unknown);
      const main = translateClauses(toks.slice(comma + 1), isQ, notes, unknown);
      return `${sub} ${EN.sub[first]}, ${main}`;
    }
  }
  for (let i = 1; i < toks.length; i++) {
    const t = toks[i];
    if (t === 'but') {
      const a = translateClauses(trimComma(toks.slice(0, i)), false, notes, unknown);
      const b = translateClauses(toks.slice(i + 1), isQ, notes, unknown);
      return `${a}. Aba ${b}`;
    }
    if (t === 'because' || t === 'if' || (t === 'when' && !isQ)) {
      const main = translateClauses(trimComma(toks.slice(0, i)), isQ, notes, unknown);
      const sub = clause(toks.slice(i + 1), false, notes, unknown);
      return `${sub} ${EN.sub[t]}, ${uncap(main)}`;
    }
    if ((t === 'and' || t === 'so') && startsClause(toks.slice(i + 1))) {
      const a = translateClauses(trimComma(toks.slice(0, i)), false, notes, unknown);
      const b = translateClauses(toks.slice(i + 1), isQ, notes, unknown);
      return `${a}. ${cap(b)}`;
    }
  }
  return clause(trimComma(toks), isQ, notes, unknown);
}
const trimComma = t => { while (t.length && t[t.length - 1] === ',') t = t.slice(0, -1); return t; };
const uncap = s => s.replace(/^[A-Z](?=[a-z])/, m => m.toLowerCase());
function startsClause(t) {
  if (!t.length) return false;
  if (EN.pron[t[0]] && !['me', 'him', 'us', 'them'].includes(t[0])) return true;
  if (t[0] === 'there') return true;
  if (EN.det.has(t[0]) || EN.poss[t[0]]) return t.slice(1, 4).some(w => EN.be.has(w) || classify(w).kinds.has('v'));
  return false;
}

// Parse one English noun phrase starting at toks[i]. Returns [np, nextIndex] or null.
function parseNP(toks, i, notes, unknown, allowVerbHead) {
  const np = { dem: null, num: null, adjs: [], noun: null, plural: false, poss: null, of: null, pron: null, comp: null, and: null, unknown: false };
  let j = i, got = false;
  for (; j < toks.length; j++) {
    const w = toks[j];
    if (EN.det.has(w)) { if (w === 'a' || w === 'an') np.sing = true; continue; }
    if (EN.poss[w] && !(w === 'her' && !nounish(toks[j + 1]))) { np.poss = { pron: EN.poss[w] }; continue; }
    if (EN.dem[w] && !got) {
      if (nounish(toks[j + 1]) || (toks[j + 1] && /^\d+$/.test(toks[j + 1]))) { np.dem = EN.dem[w]; if (w === 'these' || w === 'those') np.plural = true; continue; }
      np.pron = EN.dem[w]; got = true; j++; break;
    }
    if (EN.pron[w] && !got) { np.pron = EN.pron[w]; got = true; j++; if (w === 'they' || w === 'them') notes.add('they → juonu (several people). For one person, use onu.'); break; }
    const n = numberOf(w);
    if (n && !got) { np.num = n; continue; }
    if (DET_R[w] && !got && nounish(toks[j + 1])) { np.num = DET_R[w]; np.qplural = w !== 'other' && w !== 'another'; continue; }
    if (w === 'more' || w === 'most') { np.comp = w === 'more' ? 'mera' : 'masima'; continue; }
    const c = classify(w);
    const nextNounish = nounish(toks[j + 1]);
    const adj = pick(c, 'adj');
    const noun = pick(c, 'n');
    if (adj && (!noun || nextNounish) && !(adj.r === 'reti' && !nextNounish && false)) {
      if (adj.infl === 'comp') np.comp = 'mera'; if (adj.infl === 'sup') np.comp = 'masima';
      np.adjs.push(adj.r); got = got || false;
      if (!nextNounish) { j++; np.adjOnly = !np.noun; break; }
      continue;
    }
    if (noun) {
      if (np.noun) np.adjs.unshift(np.noun);       // noun-noun: treat the first as a modifier
      np.noun = noun.r; got = true;
      if (noun.infl === 'pl' || /s$/.test(w) && PL_IRR[noun.base] === w) np.plural = true;
      if (toks[j + 1]) { const k = classify(toks[j + 1]).kinds; if (k.has('n') && !k.has('v') && !k.has('adj')) continue; }
      j++; break;
    }
    if (allowVerbHead && pick(c, 'v') && !got) break;
    if (NAMES.has(w) && !got) { np.noun = w[0].toUpperCase() + w.slice(1); np.unknown = true; np.name = true; got = true; j++; break; }
    if (!c.cands.length && /^[a-z]/.test(w) && !isFunction(w)) {
      unknown.add(w); np.noun = '«' + w + '»'; np.unknown = true; got = true; j++; break;
    }
    break;
  }
  if (!got && !np.adjs.length && !np.num && !np.dem) return null;
  if (!got && np.num && !np.noun) { np.pron = null; }
  if (!got && np.dem && !np.noun) { np.pron = np.dem; np.dem = null; }
  // possessive 's: "the cat 's name"
  if (toks[j] === "'s") {
    const r = parseNP(toks, j + 1, notes, unknown);
    if (r) { r[0].poss = { np }; return [r[0], r[1]]; }
  }
  if (toks[j] === 'of') {
    const r = parseNP(toks, j + 1, notes, unknown);
    if (r) { np.poss = { np: r[0] }; j = r[1]; }
  }
  if ((toks[j] === 'and' || toks[j] === 'or') && toks[j + 1] && !startsClause(toks.slice(j + 1))) {
    const r = parseNP(toks, j + 1, notes, unknown);
    if (r && (r[0].noun || r[0].pron)) { np.and = { op: toks[j] === 'and' ? 'e' : 'o', np: r[0] }; j = r[1]; }
  }
  return [np, j];
}
function isFunction(w) {
  return EN.det.has(w) || EN.be.has(w) || EN.doAux.has(w) || EN.futAux.has(w) || EN.neg.has(w) || EN.helper[w] ||
    EN.prep[w] || EN.wh[w] || EN.time[w] || ['and', 'or', 'but', 'than', 'there', 'please', 'also', 'too', 'very', 'really', 'so', 'just', 'going', 'want', 'have', 'has', 'had', 'to', "'s", 'here'].includes(w);
}
function nounish(w) {
  if (!w) return false;
  if (EN.det.has(w)) return false;
  if (numberOf(w)) return true;
  const c = classify(w);
  return c.kinds.has('n') || c.kinds.has('adj') || (!c.cands.length && !isFunction(w) && !EN.pron[w] && !EN.poss[w] && !EN.dem[w] && !EN.interj[w] && !EN.sub[w] && !numberOf(w) && /^[a-z]/.test(w));
}
function numberOf(w) {
  if (/^\d+$/.test(w)) return ringaNumber(+w);
  const k = NUM_EN.indexOf(w); if (k > 0) return NUM_R[k];
  if (w === 'hundred') return 'sento'; if (w === 'thousand') return 'kiro';
  return null;
}
function ringaNumber(n) {
  if (n <= 0 || n > 9999) return String(n);
  const parts = [];
  const th = Math.floor(n / 1000), h = Math.floor(n / 100) % 10, t = Math.floor(n / 10) % 10, u = n % 10;
  if (th) parts.push(th > 1 ? NUM_R[th] + '-kiro' : 'kiro');
  if (h) parts.push(h > 1 ? NUM_R[h] + '-sento' : 'sento');
  if (t) parts.push(t > 1 ? NUM_R[t] + '-deka' : 'deka');
  if (u) parts.push(NUM_R[u]);
  return parts.join('-');
}

// Render a parsed NP in Ringa (without its particle).
function npRinga(np, opts = {}) {
  if (!np) return '';
  let s;
  if (np.pron) s = (np.plural && !np.pron.startsWith('ju') && opts.plural ? 'ju' : '') + np.pron;
  else {
    const words = [];
    if (np.num) words.push(np.num);
    if (np.dem) words.push(np.dem);
    if (np.noun) words.push((np.plural && !np.num && !MASS_R.has(np.noun) && !np.unknown ? 'ju' : '') + np.noun);
    if (np.comp) words.push(np.comp);
    words.push(...np.adjs);
    s = words.join(' ');
  }
  if (np.poss) s += ' de ' + (np.poss.pron || npRinga(np.poss.np));
  if (np.and) s += ' ' + np.and.op + ' ' + npRinga(np.and.np);
  return s;
}
const MASS_R = new Set(['vata', 'kafe', 'cha', 'meruku', 'sapu', 'pan', 'rizu', 'meso', 'suka', 'sara', 'vina', 'arukoru', 'muzika', 'mone', 'eretiri', 'regen', 'sunegu', 'ribu']);

// One clause: English tokens -> Ringa words.
const WEATHER = { rain: ['regen', 'fall'], rains: ['regen', 'falls'], rained: ['regen', 'fell'], raining: ['regen', 'falling'],
  snow: ['sunegu', 'fall'], snows: ['sunegu', 'falls'], snowed: ['sunegu', 'fell'], snowing: ['sunegu', 'falling'] };
function clause(toks, isQ, notes, unknown) {
  // "it rains" -> "rain falls" (Regen su fare)
  const wi = toks.findIndex((w, k) => WEATHER[w] && toks.slice(0, k).includes('it'));
  if (wi > 0) {
    toks = toks.slice(); const [noun, verb] = WEATHER[toks[wi]];
    toks[wi] = verb; toks[toks.indexOf('it')] = noun === 'regen' ? 'rain' : 'snow';
  }
  const st = { tense: '', neg: false, helpers: [], verb: null, verbs: [], subj: null, objs: [], preps: [], loc: [], goal: [], instr: [],
    times: [], wh: null, whRole: null, be: false, please: false, also: false, there: false, pred: null, than: null, inverted: false };
  let i = 0, seenVerb = false, auxFirst = false;
  // leading wh-word
  if (EN.wh[toks[0]]) {
    st.wh = EN.wh[toks[0]]; i = 1;
    if (toks[0] === 'what' || toks[0] === 'which') {
      if (toks[1] && nounish(toks[1]) && !EN.be.has(toks[1]) && !EN.doAux.has(toks[1])) {   // "which cat ..."
        const r = parseNP(toks, 1, notes, unknown); if (r) { st.whNP = r[0]; i = r[1]; }
      }
    }
  }
  if (toks[i] && (EN.be.has(toks[i]) || EN.doAux.has(toks[i]) || EN.futAux.has(toks[i]) || EN.helper[toks[i]] || toks[i] === 'have' || toks[i] === 'has')) {
    auxFirst = st.wh !== null || i === 0;
  }
  const nps = [];        // {np, pos: 'pre'|'post'}
  for (; i < toks.length; i++) {
    const w = toks[i], nx = toks[i + 1];
    if (w === ',') continue;
    if (w === 'please') { st.please = true; continue; }
    if (w === 'also' || w === 'too') { st.also = true; continue; }
    if (['very', 'really', 'so', 'just', 'quite', 'here'].includes(w)) continue;
    if (w === 'there' && (EN.be.has(nx) || nx === 'will')) { st.there = true; continue; }
    if (EN.time[w]) { st.times.push(EN.time[w]); continue; }
    if (EN.neg.has(w)) { st.neg = true; continue; }
    if (w === 'going' && nx === 'to' && toks[i + 2] && classify(toks[i + 2]).kinds.has('v')) { st.tense = 'zi'; i++; continue; }
    if (EN.futAux.has(w)) { st.tense = 'zi'; continue; }
    if (EN.doAux.has(w)) { if (w === 'did') st.tense = 'zo'; if (nx === 'not' || seenVerb === false) continue; }
    if (EN.helper[w]) { st.helpers.push(EN.helper[w]); if (w === 'could') st.tense = st.tense || 'zo'; continue; }
    if ((w === 'have' || w === 'has' || w === 'had') && nx === 'to') { st.helpers.push('muse'); if (w === 'had') st.tense = 'zo'; i++; continue; }
    if ((w === 'want' || w === 'wants' || w === 'wanted') && nx === 'to') { st.helpers.push('vori'); if (w === 'wanted') st.tense = st.tense || 'zo'; i++; continue; }
    if ((w === 'have' || w === 'has' || w === 'had') && nx && lemmas(nx).some(([b, inf]) => inf === 'part' || inf === 'past')) {
      if (!seenVerb && classify(nx).kinds.has('v')) { st.tense = 'zo'; continue; }
    }
    if (EN.be.has(w)) {
      st.be = true; if (w === 'was' || w === 'were') st.tense = st.tense || 'zo';
      continue;
    }
    if (w === 'to' && nx && !seenVerb === false && classify(nx).kinds.has('v') && !nounish(nx)) {    // purpose / chained infinitive
      continue;
    }
    if (w === 'than') { const r = parseNP(toks, i + 1, notes, unknown); if (r) { st.than = r[0]; i = r[1] - 1; } continue; }
    if (EN.prep[w] && !(w === 'to' && nx && classify(nx).kinds.has('v') && !nounish(nx))) {
      const r = parseNP(toks, i + 1, notes, unknown);
      if (r) {
        const p = EN.prep[w];
        if (p === 'in') st.loc.push(r[0]);
        else if (p === 'na') st.goal.push(r[0]);
        else if (p === 'bi') st.instr.push(r[0]);
        else if (p === 'de') { const last = nps[nps.length - 1]; if (last) last.np.poss = { np: r[0] }; }
        else if (p === 'posu?') { notes.add('"from" has no Ringa word yet; used posu (after) for time, or left out.'); }
        else st.preps.push([p, r[0]]);
        i = r[1] - 1;
        if (w === 'with' && r[0].pron) notes.add(`"with" + person: Ringa uses bi; for "together with" you can also join nouns with e.`);
        continue;
      }
    }
    if ((w === 'and' || w === 'or') && seenVerb && nx && classify(nx).kinds.has('v') && !startsClause(toks.slice(i + 1))) {
      // serial verb: "drink coffee and go"
      const c = classify(nx); const v = pick(c, 'v'); if (v) { st.verbs.push(v.r); i++; continue; }
    }
    // the verb?
    const c = classify(w);
    const v = pick(c, 'v');
    const prev = toks[i - 1];
    const afterDet = prev && (EN.det.has(prev) || EN.poss[prev] || EN.dem[prev] && nounish(w) || numberOf(prev));
    const subjectSoFar = nps.some(x => x.pos === 'pre') || st.wh;
    if (v && !seenVerb && !afterDet && (subjectSoFar || st.helpers.length || st.neg || st.tense || i === 0 || st.please || (st.be && false))) {
      // "the drink" is a noun; "drink" after a subject or an auxiliary is the verb
      if (!(pick(c, 'n') && !subjectSoFar && !st.helpers.length && !st.neg && !st.tense && i > 0 && !st.please)) {
        st.verb = v.r; seenVerb = true;
        if (v.infl === 'past' || (v.infl === 'part' && !st.be)) st.tense = st.tense || 'zo';
        if (v.infl === 'ing' && st.tense === '' && toks[i - 1] !== 'going') { /* progressive = present */ }
        continue;
      }
    }
    if (w === 'to' && (seenVerb || st.helpers.length) && nx && classify(nx).kinds.has('v')) continue;
    const r = parseNP(toks, i, notes, unknown, !seenVerb && !nps.length);
    if (r && r[1] > i) { nps.push({ np: r[0], pos: seenVerb ? 'post' : 'pre' }); i = r[1] - 1; continue; }
    if (!c.cands.length && !isFunction(w) && /^[a-z]/.test(w) && !NAMES.has(w)) { unknown.add(w); nps.push({ np: { noun: '«' + w + '»', adjs: [], unknown: true }, pos: seenVerb ? 'post' : 'pre' }); continue; }
    if (v && seenVerb) { st.helpers.push(st.verb); st.verb = v.r; continue; }
  }
  // assign roles
  const pre = nps.filter(x => x.pos === 'pre').map(x => x.np), post = nps.filter(x => x.pos === 'post').map(x => x.np);
  if (st.verb) {
    if (pre.length) st.subj = pre[pre.length - 1];
    if (pre.length > 1) post.unshift(...pre.slice(0, -1));
    if (post.length >= 2 && ['gibu', 'dosa', 'seru', 'sage'].includes(st.verb)) { st.goal.push(post[0]); st.objs.push(post[1]); post.splice(0, 2); }
    st.objs.push(...post);
  } else if (st.be || st.there) {
    // copula: subject + predicate
    const all = pre.concat(post);
    if (st.there) { st.subj = all[0]; st.verb = 'esuta'; }
    else if (all.length >= 2) { st.subj = all[0]; st.pred = all[1]; }
    else if (all.length === 1) {
      if (st.wh && st.wh !== 'wara' && st.wh !== 'hu' && st.wh !== 'wen' && st.wh !== 'wa') { st.subj = all[0]; st.pred = { pron: st.wh }; st.wh = null; }
      else if (st.loc.length || st.wh === 'wara') { st.subj = all[0]; st.verb = 'esuta'; }
      else st.subj = all[0];
    }
    if (st.pred && st.pred.adjOnly && st.than) notes.add('Comparison: mera ADJ dan X = "more ADJ than X".');
  } else {
    const all = pre.concat(post);
    if (all.length === 1 && !st.helpers.length && !st.wh) return [...st.times, ...st.preps.map(([p, np]) => p + ' ' + npRinga(np)), ...st.loc.map(np => 'in-' + npRinga(np)), npRinga(all[0])].join(' ');
    if (all.length) st.subj = all[0];
    if (all.length > 1) st.objs.push(...all.slice(1));
  }
  // wh-word role
  if (st.wh === 'wato' || st.wh === 'wi') {
    const whWord = st.whNP ? npRinga({ ...st.whNP, dem: null, adjs: st.whNP.adjs }).replace(/^/, 'wato ') : st.wh;
    if (st.verb && st.subj && !auxFirst) { st.objs.unshift({ pron: st.subj === null ? null : null, raw: npRinga(st.subj) }); st.subj = { raw: whWord }; st.objs.shift(); st.objs = [st.objs.length ? st.objs[0] : null].filter(Boolean).concat(); st.subj = { raw: whWord }; st.whAsSubj = true; }
    else if (st.verb && !st.subj && !auxFirst) { st.subj = { raw: whWord }; }
    else if (st.verb) st.objs.unshift({ raw: whWord });
    st.wh = null;
  }
  if (st.whAsSubj) {
    // "who sees the cat": the NP we read as subject is really the object
    const realObj = nps.map(x => x.np)[0];
    st.objs = realObj ? [realObj] : [];
  }
  // build
  const out = [];
  for (const t of st.times) out.push(t);
  if (st.wh && st.wh !== 'wara') out.push(st.wh);
  for (const [p, np] of st.preps) out.push(p + ' ' + npRinga(np) + (st.subj || st.objs.length ? ',' : ''));
  for (const np of st.loc) out.push('in-' + npRinga(np) + (st.subj || st.objs.length ? ',' : ''));
  for (const o of st.objs) out.push((o.raw || npRinga(o)) + ' obu');
  if (st.subj) out.push((st.subj.raw || npRinga(st.subj)) + ' su');
  if (st.wh === 'wara') out.push(st.verb && MOTION.has(st.verb) ? 'wara na' : 'wara');
  for (const g of st.goal) out.push(npRinga(g) + ' na');
  for (const g of st.instr) out.push(npRinga(g) + ' bi');
  if (st.also) out.push('anka');
  const prefix = (st.neg ? 'nyu' : '') + st.tense;
  if (st.verb) {
    const chain = [...st.helpers, st.verb];
    chain[0] = prefix + chain[0];
    out.push(chain.join(' '));
    for (const v of st.verbs) out.push('e ' + v);
  } else if (st.pred) {
    let p = st.pred.raw || npRinga(st.pred);
    if (st.than) p += ' dan ' + npRinga(st.than);
    // grammar §5.1: a description takes NEG-TENSE on its first word (Kato su nyuguroto)
    if (prefix) { p = prefix + p; notes.add('A description takes the verb prefixes on its first word: nyu- not, zo- past, zi- future (Kato su nyuguroto = the cat is not big).'); }
    out.push(p);
  } else if (st.helpers.length) {
    st.helpers[0] = prefix + st.helpers[0]; out.push(st.helpers.join(' '));
  }
  if (st.please) out.push('po');
  return out.join(' ').replace(/\s+/g, ' ').replace(/,$/, '').trim();
}

// ------------------------------------------------------------------ Ringa analysis
// Split a Ringa word into prefixes, root and dictionary entries.
function analyze(word) {
  const w = word.toLowerCase().replace(/[^a-z'-]/g, '');
  const res = { w: word, root: w, pre: [], suf: '', entries: [], loc: false, func: null, num: null };
  if (!w) return res;
  if (FUNC[w]) { res.func = FUNC[w]; res.entries = byRinga[w] || []; return res; }
  const num = parseRingaNumber(w); if (num !== null && !byRinga[w]?.some(e => e.p !== 'num')) { res.num = num; res.entries = byRinga[w] || []; return res; }
  if (byRinga[w]) { res.entries = byRinga[w]; return res; }
  let rest = w;
  if (/^in-/.test(rest)) { res.loc = true; rest = rest.slice(3); }
  if (rest.endsWith('esu') && (parseRingaNumber(rest.slice(0, -3)) !== null)) { res.suf = 'esu'; res.num = parseRingaNumber(rest.slice(0, -3)); res.root = rest; return res; }
  const tryRoot = (r, pres) => {
    if (byRinga[r]) { res.root = r; res.pre = pres; res.entries = byRinga[r]; return true; }
    return false;
  };
  const steps = [];
  for (const a of ['', 'nyu']) for (const b of ['', 'zo', 'zi', 'ju']) {
    if ((a + b) && rest.startsWith(a + b)) steps.push([rest.slice((a + b).length), [a, b].filter(Boolean)]);
  }
  if (tryRoot(rest, [])) return res;
  steps.sort((x, y) => x[0].length - y[0].length);
  for (const [r, pres] of steps.reverse()) if (r && tryRoot(r, pres)) return res;
  res.root = rest;
  return res;
}
function isKnown(t) { const a = analyze(t); return !!(a.func || a.num !== null || a.entries.length); }
function parseRingaNumber(w) {
  const k = NUM_R.indexOf(w); if (k > 0) return k;
  if (w === 'sento') return 100; if (w === 'kiro') return 1000;
  if (!/-/.test(w)) return null;
  let total = 0, cur = 0;
  for (const p of w.split('-')) {
    const n = NUM_R.indexOf(p);
    if (n > 0) cur = cur ? cur * 10 + n : n;
    else if (p === 'deka') { total += (cur || 1) * 10; cur = 0; }
    else if (p === 'sento') { total += (cur || 1) * 100; cur = 0; }
    else if (p === 'kiro') { total += (cur || 1) * 1000; cur = 0; }
    else return null;
  }
  return total + cur;
}
function glossOf(a) {
  if (a.func) return a.func.g;
  if (a.num !== null) return (a.suf ? ordinal(a.num) : String(a.num));
  if (!a.entries.length) return '?';
  const e = a.entries.find(x => x.p !== 'gram') || a.entries[0];
  let g = senses(e.m)[0] || e.m;
  if (e.r === 'onu') g = 'they (one)';
  if (e.r === 'juonu') g = 'they';
  if (g === 'i') g = 'I';
  const tags = a.pre.map(p => ({ nyu: 'NOT', zo: 'PAST', zi: 'FUT', ju: 'PL' })[p]);
  if (a.loc) tags.unshift('in');
  return (tags.length ? tags.join('-') + '-' : '') + g;
}
function ordinal(n) { return n === 1 ? 'first' : n === 2 ? 'second' : n === 3 ? 'third' : NUM_WORD(n) + 'th'; }
function posOf(a) {
  if (a.func) return a.func.p;
  if (a.num !== null) return 'num';
  const e = a.entries.find(x => x.p !== 'gram') || a.entries[0];
  return e ? (e.p === 'adj/v' ? 'adj' : e.p) : '?';
}

// Ringa text -> tokens with roles, for the word-by-word gloss.
function ringaGloss(text) {
  const out = [];
  for (const sent of (text.match(/[^.!?]+[.!?]*/g) || [])) {
    const toks = sent.match(/«[^»]*»|[A-Za-z][A-Za-z'-]*|[,.!?]/g) || [];
    let chunk = [];
    const used = new Set();
    const flush = role => { for (const c of chunk) if (!c.role) c.role = role; chunk = []; if (role) used.add(role); };
    for (const t of toks) {
      if (/^[,.!?]$/.test(t)) { flush('other'); continue; }
      const isName = !t.startsWith('«') && /^[A-Z]/.test(t) && chunk.length + out.length > 0 && !isKnown(t);
      if (t.startsWith('«') || isName) { const o = { w: t, g: isName ? 'name' : '?', role: '', unknown: !isName, name: isName }; out.push(o); chunk.push(o); continue; }
      const a = analyze(t);
      const o = { w: t, g: glossOf(a), role: '', pos: posOf(a), a, unknown: !a.func && a.num === null && !a.entries.length };
      out.push(o);
      if (a.func && a.func.p === 'part') {
        const role = { su: 'subj', obu: 'obj', tema: 'topic', na: 'goal', bi: 'goal', de: '' }[t.toLowerCase()];
        o.role = 'part';
        if (role === '') continue;          // "de" keeps building the same phrase
        flush(role || 'other');
        continue;
      }
      if (a.loc) { o.role = 'goal'; continue; }
      if (posOf(a) === 'adv' && !['mera', 'masima'].includes(a.root) || posOf(a) === 'interj' || posOf(a) === 'int' && !chunk.length) { o.role = 'other'; continue; }
      if (posOf(a) === 'v') {
        o.role = 'verb';
        // casual speech: bare nouns before the verb get roles in OSV order (grammar §1.5)
        if (chunk.length && chunk.every(c => c.a)) {
          const groups = splitBare(chunk.map(c => c.a)).map(g => chunk.splice(0, g.length));
          const free = ['obj', 'subj'].filter(r => !used.has(r));
          const roles = used.has('topic') && groups.length === 1 ? [free.length === 2 && PRON_EN[groups[0][0].a.root] ? 'subj' : free[0] || 'other']
            : groups.length >= 2 ? groups.map((g, k) => k === groups.length - 1 ? (free[1] || free[0] || 'other') : (free.length === 2 ? free[0] : 'other'))
            : [free.includes('subj') ? 'subj' : free[0] || 'other'];
          groups.forEach((g, k) => { for (const c of g) if (!c.role) c.role = roles[k] || 'other'; });
        }
        flush('other'); continue;
      }
      chunk.push(o);
    }
    flush('other');
    out.push({ br: true });
  }
  out.pop();
  return out;
}

// ------------------------------------------------------------------ Ringa -> English
function ringaToEn(text) {
  const notes = new Set(), unknown = new Set();
  const sentences = (text.match(/[^.!?]+[.!?]*/g) || []).map(s => s.trim()).filter(Boolean);
  const out = sentences.map(s => rSentence(s, notes, unknown)).filter(Boolean);
  return { english: out.join(' '), notes: [...notes], unknown: [...unknown] };
}
function rSentence(s, notes, unknown) {
  const end = (s.match(/[.!?]+$/) || [''])[0][0] || '.';
  const toks = (s.replace(/[.!?]+$/, '').match(/«[^»]*»|[A-Za-z][A-Za-z'-]*|,/g) || []).map((t, k) =>
    k > 0 && /^[A-Z]/.test(t) && !isKnown(t) ? '«' + t + '»' : t.toLowerCase());
  // interjections up front
  const pre = [];
  const INTJ = { hayo: 'Hello', chao: 'Bye', gurashi: 'Thank you', padon: 'Sorry', verukon: 'Welcome', vau: 'Wow', aa: 'Ah', ya: 'Yes', nei: 'No' };
  while (toks.length && (INTJ[toks[0]] || toks[0] === ',') && !(toks[1] && ['su', 'obu', 'tema'].includes(toks[1]))) {
    const t = toks.shift(); if (t !== ',') pre.push(INTJ[t]);
  }
  const SETR = { 'mogen gudo': 'Good morning', 'nota gudo': 'Good night', 'aben gudo': 'Good evening', 'dagu gudo': 'Good day', 'mi anka': 'Me too' };
  let body = '';
  if (SETR[toks.join(' ')]) body = SETR[toks.join(' ')];
  else if (toks.length) body = rClauses(toks, end === '?' || toks[toks.length - 1] === 'kue', notes, unknown);
  const q = end === '?' || toks.includes('kue');
  const parts = [];
  if (pre.length) parts.push(pre.join(', ') + (body ? ',' : '!'));
  if (body) parts.push((pre.length ? body : cap(body)) + (q ? '?' : end === '!' ? '!' : '.'));
  return parts.join(' ');
}
function rClauses(toks, isQ, notes, unknown) {
  // "aba" at the start: but
  if (toks[0] === 'aba') return 'but ' + rClauses(toks.slice(1), isQ, notes, unknown);
  // subordinate clause ends with kauza / aga / wen (+ optional comma)
  for (let i = 1; i < toks.length - 1; i++) {
    const t = toks[i];
    if ((t === 'kauza' || t === 'aga' || (t === 'wen' && toks[i + 1] === ',')) && i < toks.length - 1) {
      const sub = rClause(toks.slice(0, i), false, notes, unknown);
      const rest = toks.slice(toks[i + 1] === ',' ? i + 2 : i + 1);
      const main = rClauses(rest, isQ, notes, unknown);
      const link = { kauza: 'because', aga: 'if', wen: 'when' }[t];
      return t === 'kauza' ? `${main}, because ${sub}` : `${link} ${sub}, ${main}`;
    }
  }
  if (toks[toks.length - 1] === 'kauza' || toks[toks.length - 1] === 'aga') {
    const link = toks[toks.length - 1] === 'kauza' ? 'because' : 'if';
    return link + ' ' + rClause(toks.slice(0, -1), false, notes, unknown);
  }
  return rClause(toks, isQ, notes, unknown);
}

const PRON_EN = { mi: ['I', 'me', 'my', '1s'], tu: ['you', 'you', 'your', '2'], onu: ['they', 'them', 'their', '3p'],
  ono: ['he', 'him', 'his', '3s'], ona: ['she', 'her', 'her', '3s'], eto: ['it', 'it', 'its', '3s'], jumi: ['we', 'us', 'our', '1p'],
  jutu: ['you', 'you', 'your', '2'], juonu: ['they', 'them', 'their', '3p'], juono: ['they', 'them', 'their', '3p'],
  juona: ['they', 'them', 'their', '3p'], dito: ['this', 'this', null, '3s'], dato: ['that', 'that', null, '3s'],
  wato: ['what', 'what', null, '3s'], wi: ['who', 'whom', 'whose', '3s'] };

// One Ringa clause -> English
function rClause(toks, isQ, notes, unknown) {
  const st = { subj: null, obj: null, topic: null, goals: [], instr: [], locs: [], preps: [], verbs: [], helpers: [],
    pre: [], pred: null, times: [], wh: [], also: false, please: false, tag: false, q: isQ };
  let chunk = [], pendingPrep = null;
  const words = toks.filter((t, k) => t !== ',' || (k > 0 && PREP_R.some(p => toks.slice(0, k).includes(p))));
  for (let i = 0; i < words.length; i++) {
    const t = words[i];
    if (t === ',') { if (pendingPrep && chunk.length) { st.preps.push([pendingPrep, chunk]); chunk = []; pendingPrep = null; } continue; }
    if (t === 'dato' && st.verbs.length) notes.add('Relative clauses ([clause] dato NOUN) are not translated yet; the result may be rough.');
    if (t === 'kue') { st.q = true; continue; }
    if (t === 'po') { st.please = true; continue; }
    if (t === 'ya' && i === words.length - 1) { st.tag = true; continue; }
    if (t === 'anka') { st.also = true; continue; }
    if (PREP_R.includes(t)) { pendingPrep = t; continue; }
    if (['nun', 'hoite', 'gesuta', 'imogen'].includes(t)) { st.times.push(gloss1(t)); continue; }
    if (['wen', 'wa', 'hu'].includes(t)) { st.wh.push(t); continue; }
    if (t === 'wara') { st.wh.push('wara'); if (words[i + 1] === 'na') i++; continue; }
    if (['su', 'obu', 'tema', 'na', 'bi'].includes(t)) {
      const np = chunk; chunk = [];
      if (!np.length) continue;
      const target = pendingPrep ? null : t;
      if (pendingPrep) { st.preps.push([pendingPrep, np]); pendingPrep = null; if (t === 'su') st.subj = np; else if (t === 'obu') st.obj = np; continue; }
      if (target === 'su') st.subj = np; else if (target === 'obu') st.obj = np; else if (target === 'tema') st.topic = np;
      else if (target === 'na') st.goals.push(np); else st.instr.push(np);
      continue;
    }
    const a = t.startsWith('«') ? { w: t, root: t, pre: [], entries: [], func: null, num: null } : analyze(t);
    if (a.loc) { st.locs.push([a]); continue; }
    if (pendingPrep && posOf(a) !== 'v') { chunk.push(a); continue; }
    if (posOf(a) === 'v' && !(chunk.length && chunk[chunk.length - 1].root === 'de') && !['su', 'obu', 'tema', 'na', 'bi', 'de'].includes(words[i + 1])) {
      if (pendingPrep && chunk.length) { st.preps.push([pendingPrep, chunk]); chunk = []; pendingPrep = null; }
      if (chunk.length) { st.pre.push(chunk); chunk = []; }
      if (['kan', 'muse', 'vori', 'nodi', 'mage', 'hasa', 'ribu'].includes(a.root) && words[i + 1] && posOf(analyze(words[i + 1])) === 'v') st.helpers.push(a);
      else st.verbs.push(a);
      continue;
    }
    if (t === 'e' && st.verbs.length) continue;
    if (!a.func && a.num === null && !a.entries.length) unknown.add(a.w);
    chunk.push(a);
  }
  if (pendingPrep && chunk.length) { st.preps.push([pendingPrep, chunk]); chunk = []; }
  if (chunk.length) st.pred = chunk;
  if (st.tag) st.q = false;
  // casual speech (grammar §1.5): su/obu dropped. Bare noun phrases before the
  // verb take the missing roles in OSV order: object first, then subject.
  if (st.verbs.length || st.helpers.length) {
    const bare = st.pre.flatMap(splitBare);
    st.pre = [];
    if (!st.subj && !st.obj && !st.topic && bare.length >= 2) {
      st.obj = bare.length === 2 ? bare[0] : bare.slice(0, -1).flat(); st.subj = bare[bare.length - 1];
      notes.add('Casual Ringa without su/obu: read in OSV order, so the first noun is the object and the second is the subject.');
    } else if (bare.length) {
      const np = bare.length === 1 ? bare[0] : bare.flat();
      const isPron = np.length === 1 && !!PRON_EN[np[0].root];
      // with a topic, a lone bare noun is the object unless it is a pronoun (Mi tema, kafe dirinka)
      if (st.topic && !st.subj && !st.obj) { if (isPron) st.subj = np; else st.obj = np; }
      else if (!st.subj) st.subj = np; else if (!st.obj && !st.topic) st.obj = np; else st.pre.push(np);
    }
  }
  // topic: fills the empty role
  if (st.topic) {
    if (!st.subj) st.subj = st.topic;
    else if (!st.obj) st.obj = st.topic;
    else st.topicLead = st.topic;
  }
  // verb / tense
  const first = st.helpers[0] || st.verbs[0];
  const pres = first ? first.pre : [];
  const tense = pres.includes('zo') ? 'past' : pres.includes('zi') ? 'fut' : 'pres';
  const neg = pres.includes('nyu');
  const subjInfo = npEn(st.subj, 'subj');
  const person = subjInfo ? subjInfo.person : (st.verbs.length || st.helpers.length ? (st.q ? '2' : 'imp') : '3s');
  let subjText = subjInfo ? subjInfo.text : (person === '2' ? 'you' : '');
  const objText = st.obj ? npEn(st.obj, 'obj').text : '';
  const whWord = st.wh.length ? { wen: 'when', wa: 'why', hu: 'how', wara: 'where' }[st.wh[0]] : '';
  const subjIsWh = subjInfo && /^(who|what)\b/.test(subjText);
  const objIsWh = objText && /^(what|whom|who)\b/.test(objText);
  const parts = [];
  const tail = [];
  for (const [p, np] of st.preps) tail.push(FUNC[p].g + ' ' + npEn(np, 'obj').text);
  for (const g of st.goals) tail.push('to ' + npEn(g, 'obj').text);
  for (const g of st.instr) tail.push('with ' + npEn(g, 'obj').text);
  for (const l of st.locs) tail.push(l[0].root === 'hausu' ? 'at home' : 'in ' + npEn(l, 'obj').text);
  if (st.also) tail.push('too');
  tail.push(...st.times);
  let clause;
  if (first) {
    const vp = verbPhrase(st, tense, neg, person, (st.q && !subjIsWh) || neg);
    // esuta with no object: "there is"
    if (!st.helpers.length && st.verbs.length === 1 && st.verbs[0].root === 'esuta' && !objText) {
      const be = tense === 'past' ? (person === '3s' ? 'was' : 'were') : tense === 'fut' ? 'will be' : (subjInfo && subjInfo.person === '3p' ? 'are' : person === '1s' ? 'am' : person === '3s' ? 'is' : 'are');
      const definite = subjInfo && (subjInfo.pron || subjInfo.text.startsWith('the '));
      if (whWord === 'where') clause = `where ${be} ${subjText}`;
      else if (st.q) clause = `${be} there ${subjText.replace(/^the /, subjInfo && subjInfo.plural ? 'some ' : 'a ')}`;
      else if (definite && !st.locs.length) clause = `${subjText} ${neg ? be + ' not' : be}`.trim();
      else clause = `there ${be}${neg ? ' no' : ''} ${subjText.replace(/^the /, subjInfo && subjInfo.plural ? '' : 'a ').replace(/^a ([aeiou])/, 'an $1')}`;
      if (whWord === 'where') return [clause, ...tail].join(' ').trim();
      return [clause, ...tail].join(' ').trim();
    }
    const [aux, rest, extra] = vp;
    const ob = objText && !objIsWh ? ' ' + objText : '';
    const ex = extra ? ' ' + extra : '';
    if (st.q && !subjIsWh) {
      // do-support / inversion
      const lead = objIsWh ? objText + ' ' : whWord ? whWord + ' ' : '';
      clause = `${lead}${CONTRACT[aux] || aux} ${subjText} ${rest}${ob}${ex}`;
    } else {
      const lead = whWord ? whWord + ' ' : '';
      const v = (aux ? aux + ' ' : '') + rest;
      if (person === 'imp') clause = `${st.please ? 'please ' : ''}${neg ? "don't " + rest : v}${ob}${ex}`;
      else clause = `${lead}${subjText} ${v}${ob}${ex}`;
    }
  } else {
    // no verb: identity or quality ("X su Y")
    const predInfo = npEn(st.pred, 'pred');
    const predText = predInfo ? predInfo.text : '';
    if (!subjInfo && st.pred) { subjText = 'it'; }
    // grammar §5.1: NEG-TENSE prefixes on the first word of the description
    const pp = (st.pred && st.pred[0] && st.pred[0].pre) || [];
    let be = !subjInfo ? 'is' : person === '1s' ? 'am' : (person === '3s' ? 'is' : 'are');
    if (pp.includes('zo')) be = be === 'are' ? 'were' : 'was';
    else if (pp.includes('zi')) be = 'will be';
    if (pp.includes('nyu')) be = be === 'will be' ? 'will not be' : be + ' not';
    if (st.q && st.pred) clause = predInfo && /^(what|who|how)/.test(predText) ? `${predText} ${be} ${subjText}` : `${be} ${subjText} ${predText}`;
    else if (whWord && !st.pred) clause = `${whWord} ${be} ${subjText}`;
    else if (st.pred && !subjInfo && !st.q && !predInfo.adj) clause = predText.replace(/^an? /, '');
    else if (st.pred) clause = `${subjText} ${be} ${predText}`;
    else if (st.subj && st.obj) clause = `${subjText}, ${objText}`;
    else clause = [subjText, objText, predText].filter(Boolean).join(' ');
    if (whWord && st.q && st.pred) clause = `${whWord} ${clause}`;
  }
  if (st.topicLead) clause = `as for ${npEn(st.topicLead, 'obj').text}, ${clause}`;
  let s = [clause, ...tail].join(' ').replace(/\s+/g, ' ').trim();
  if (st.tag) s += ', right';
  return s;
}
// Split a run of words with no particle into noun phrases: a new phrase starts at a
// pronoun, or at a noun / number / quantifier that follows a finished phrase (a noun,
// pronoun or adjective), unless "de" or "e" joins them.
function splitBare(words) {
  const out = [];
  let cur = [], done = false;
  for (const a of words) {
    const p = posOf(a);
    const isPron = !!PRON_EN[a.root] && a.root !== 'dato' && a.root !== 'dito' || p === 'pron';
    const starts = isPron || p === 'n' || p === 'num' || p === 'det' || a.root === 'dito' || a.root === 'dato';
    if (cur.length && done && starts) { out.push(cur); cur = []; done = false; }
    cur.push(a);
    if (a.root === 'de' || a.root === 'e' || a.root === 'o') done = false;
    else if (isPron || p === 'n' || p === 'adj' || p === '?') done = true;
  }
  if (cur.length) out.push(cur);
  return out;
}
function verbPhrase(st, tense, neg, person, needAux) {
  // returns [aux, main verb words, words after the object]
  const helpers = st.helpers.map(vbase);
  const main = vbase(st.verbs[0] || st.helpers[st.helpers.length - 1]);
  const extra = st.verbs.slice(1).map(a => 'and ' + vbase(a)).join(' ');
  const s3 = person === '3s';
  if (helpers.length && st.verbs.length) {
    const h = helpers[0];
    const rest = helpers.slice(1).map(x => x === 'want' ? 'want to' : x).concat(main).join(' ');
    if (h === 'can') {
      if (tense === 'past') return neg ? ['could not', rest, extra] : (needAux ? ['could', rest, extra] : ['', 'could ' + rest, extra]);
      if (tense === 'fut') return [neg ? 'will not be able to' : 'will be able to', rest, extra];
      return neg ? ['cannot', rest, extra] : (needAux ? ['can', rest, extra] : ['', 'can ' + rest, extra]);
    }
    if (h === 'must') {
      if (tense === 'past') return neg ? ['did not have to', rest, extra] : (needAux ? ['did', 'have to ' + rest, extra] : ['', 'had to ' + rest, extra]);
      if (tense === 'fut') return [neg ? 'will not have to' : 'will have to', rest, extra];
      return neg ? ['must not', rest, extra] : (needAux ? ['must', rest, extra] : ['', 'must ' + rest, extra]);
    }
    const [aux, v] = finite(h, tense, neg, s3, needAux);
    return [aux, v + ' to ' + rest, extra];
  }
  const [aux, v] = finite(main, tense, neg, s3, needAux);
  return [aux, v, extra];
}
function finite(v, tense, neg, s3, needAux) {
  if (tense === 'fut') return [neg ? 'will not' : 'will', v];
  if (needAux || neg) {
    const aux = tense === 'past' ? 'did' : s3 ? 'does' : 'do';
    return [aux + (neg ? ' not' : ''), v];
  }
  return ['', tense === 'past' ? enPast(v) : s3 ? en3s(v) : v];
}
const CONTRACT = { 'will not': "won't", 'do not': "don't", 'does not': "doesn't", 'did not': "didn't", 'cannot': "can't", 'could not': "couldn't", 'must not': "mustn't" };
function vbase(a) {
  const e = a.entries.find(x => x.p === 'v') || a.entries[0];
  if (!e) return a.w;
  const s = senses(e.m)[0];
  return { 'be able': 'can' }[s] || s;
}

// Ringa NP (list of analyzed words) -> English phrase
function npEn(words, role) {
  if (!words || !words.length) return null;
  // split at "de": possessed de possessor
  const di = words.findIndex(a => a.root === 'de');
  if (di > 0) {
    const head = npEn(words.slice(0, di), role), owner = npEn(words.slice(di + 1), 'poss');
    if (head && owner) {
      const bare = head.text.replace(/^(the|a|an) /, '');
      const text = owner.pron ? `${owner.poss} ${bare}` : `${owner.text.replace(/^(a|an) /, 'the ')}'s ${bare}`;
      return { ...head, text };
    }
  }
  const ei = words.findIndex(a => a.root === 'e' || a.root === 'o');
  if (ei > 0) {
    const a = npEn(words.slice(0, ei), role), b = npEn(words.slice(ei + 1), role);
    if (a && b) return { text: `${a.text} ${words[ei].root === 'e' ? 'and' : 'or'} ${b.text}`, person: '3p', plural: true };
  }
  const nums = [], adjs = [], nouns = [], other = [], qdet = [];
  let plural = false, dem = null, comp = '', pron = null;
  for (const a of words) {
    if (a.w && a.w.startsWith('«')) { (other.length ? other : nouns).push(a.w.replace(/[«»]/g, '')); continue; }
    if (other.length) { const g0 = a.entries.length ? senses((a.entries.find(x => x.p !== 'gram') || a.entries[0]).m)[0] : a.w;
      other.push(PRON_EN[a.root] ? PRON_EN[a.root][1] : (posOf(a) === 'n' ? 'the ' + g0 : g0)); continue; }
    if (PRON_EN[a.root] && words.length === 1 + (a.pre.includes('ju') ? 0 : 0)) {
      if (words.length === 1) { pron = a.root; continue; }
    }
    if (a.root === 'dito' || a.root === 'dato') { dem = a.root === 'dito' ? 'this' : 'that'; continue; }
    if (a.root === 'mera') { comp = 'more'; continue; }
    if (a.root === 'masima') { comp = 'most'; continue; }
    if (a.root === 'dan') { other.push('than'); continue; }
    if (a.num !== null) { if (a.suf) adjs.push(ordinal(a.num)); else nums.push(a.num); continue; }
    if (a.pre.includes('ju')) plural = true;
    const p = posOf(a);
    if (p === 'det') { qdet.push(a.entries.length ? senses(a.entries[0].m)[0] : a.w); if (a.root === 'aro' || a.root === 'manige' || a.root === 'venigu') plural = true; continue; }
    const g = a.entries.length ? (senses((a.entries.find(x => x.p !== 'gram') || a.entries[0]).m)[0]) : a.w;
    if (other.length) { other.push(PRON_EN[a.root] ? PRON_EN[a.root][1] : (p === 'n' ? 'the ' + g : g)); continue; }
    if (p === 'adj') adjs.push(comp ? (comp + ' ' + g) : g), comp = '';
    else if (p === 'n' || p === 'pron' || p === '?' || p === 'int') nouns.push(g);
    else adjs.push(g);
  }
  if (pron) {
    const P = PRON_EN[pron];
    const t = role === 'obj' ? P[1] : role === 'poss' ? (P[2] || P[0]) : P[0];
    return { text: t, person: P[3], pron: true, poss: P[2] || P[0] };
  }
  if (!nouns.length && dem) return { text: dem, person: '3s' };
  if (!nouns.length) {
    const text = adjs.join(' and ') + (other.length ? ' ' + other.join(' ') : '');
    return { text: comp ? comp + ' ' + text : text, person: '3s', adj: true };
  }
  let head = nouns[nouns.length - 1];
  const mods = nouns.slice(0, -1);
  const n = nums.reduce((s, x) => s + x, 0);
  if (n > 1) plural = true;
  if (plural) head = enPlural(head);
  let det = '';
  if (dem) det = plural ? (dem === 'this' ? 'these' : 'those') : dem;
  else if (n) det = n === 1 ? 'one' : (n <= 10 ? NUM_EN[n] : String(n));
  else if (qdet.length) det = qdet[0];
  else if (!plural && !MASS.has(head) && !/^[A-Z]/.test(head) && head !== 'home') det = role === 'obj' || role === 'pred' ? 'a' : 'the';
  let text = [det, ...adjs, ...mods, head].filter(Boolean).join(' ');
  text = text.replace(/^a ([aeiou])/, 'an $1');
  if (other.length) text += ' ' + other.join(' ');
  return { text, person: plural ? '3p' : '3s', plural };
}

// ------------------------------------------------------------------ dictionary search
function search(q) {
  q = q.trim().toLowerCase();
  if (!q) return [];
  const hits = [];
  for (const e of LEX) {
    const sc = e.r === q ? 0 : senses(e.m).includes(q) ? 1 : e.r.startsWith(q) ? 2 : senses(e.m).some(s => s.startsWith(q)) ? 3 : new RegExp('\\b' + q.replace(/[^a-z ]/g, '')).test(e.m.toLowerCase()) ? 4 : -1;
    if (sc >= 0) hits.push([sc, e]);
  }
  for (const [r, f] of Object.entries(FUNC)) {
    if (LEX.some(e => e.r === r)) continue;
    const sc = r === q ? 0 : f.m.toLowerCase().split(/[,;() ]+/).includes(q) ? 1 : r.startsWith(q) ? 2 : f.m.toLowerCase().includes(q) ? 4 : -1;
    if (sc >= 0) hits.push([sc, { r, p: f.p === 'part' ? 'particle' : f.p, m: f.m, e: 'see 02-grammar.md', s: 'Grammar words' }]);
  }
  return hits.sort((a, b) => a[0] - b[0]).map(x => x[1]).slice(0, 40);
}

return { enToRinga, ringaToEn, ringaGloss, analyze, search, FUNC, size: new Set(LEX.map(e => e.r).concat(Object.keys(FUNC))).size };
}
if (typeof module !== 'undefined') module.exports = makeRinga;
