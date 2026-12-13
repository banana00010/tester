#!/usr/bin/env node
// Keeps the word checks on suggest.html (docs/assets/ringa-check.js) in step with
// tools/check_ringa.py: every dictionary word must pass the sound rules in both, and a
// list of test candidates must get the same verdict and the same reasons from both.
// Usage: python3 tools/build_site.py && node tools/test_suggest.js
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const ROOT = path.join(__dirname, '..');
const LEX = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs', 'data', 'lexicon.json'), 'utf8'));
const PHON = JSON.parse(fs.readFileSync(path.join(ROOT, 'data', 'phonology.json'), 'utf8'));
const C = require(path.join(ROOT, 'docs', 'assets', 'ringa-check.js'))(PHON, LEX);

let bad = 0;
const fail = msg => { bad++; console.log('FAIL', msg); };

// 1. the dictionary itself obeys the rules
const shapeOk = new Set(PHON.rules.interjectionsOutsideShape || []);
for (const e of LEX) {
  const w = e.word.replace(/^-+|-+$/g, '');
  if (shapeOk.has(w)) continue;
  const why = C.shapeError(w) || (C.morae(w) > PHON.rules.maxMorae && 'too long');
  if (why) fail(`dictionary word ${w}: ${why}`);
}

// 2. same verdicts as check_ringa.py --candidate
const CANDS = ['kato', 'mivo', 'rinpa', 'sakura', 'tsunami', 'akuranto', 'kanpankan', 'lamo', 'strasa', 'pat',
  'nyukato', 'zoeda', 'juranu', 'inbaru', 'kanesu', 'shabe', 'dzoro', 'nyako', 'yanyo', 'chiyo', 'hon', 'aa',
  'baru', 'vata', 'vato', 'kakato', 'onsen', 'xeno', 'qa', 'mi', 'ummo', 'amn', 'nna', 'ninon'];
let py;
try {
  py = execFileSync('python3', [path.join(__dirname, 'check_ringa.py'), '--candidate', ...CANDS], { encoding: 'utf8' });
} catch (e) { py = e.stdout; }         // non-zero exit when a candidate fails: expected
const pyRes = {};
let cur;
for (const line of py.split('\n')) {
  const head = line.match(/^(OK|WARN|FAIL) (\S+)/);
  if (head) { cur = pyRes[head[2]] = { status: head[1], fails: 0, warns: 0 }; continue; }
  if (/^\s+- fail:/.test(line)) cur.fails++;
  if (/^\s+- warn:/.test(line)) cur.warns++;
}
for (const w of CANDS) {
  const js = C.form(w), p = pyRes[w];
  if (!p) { fail(`${w}: no answer from check_ringa.py`); continue; }
  if (js.status !== p.status || js.fails.length !== p.fails || js.warns.length !== p.warns)
    fail(`${w}: JS says ${js.status} (${js.fails.length} fail, ${js.warns.length} warn), Python says ${p.status} (${p.fails} fail, ${p.warns} warn)`);
}

// 3. meanings: a word already in the dictionary is found by its own meaning
const probe = [['cat', 'kato'], ['to eat', 'eda'], ['water', 'vata']];
for (const [m, w] of probe) {
  if (!C.meaning(m).same.some(s => s.entry.word === w)) fail(`meaning "${m}" should find ${w}`);
}

console.log(bad ? `${bad} problem(s)` : `OK: ${LEX.length} dictionary words and ${CANDS.length} candidates agree with check_ringa.py`);
process.exit(bad ? 1 : 0);
