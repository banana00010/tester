#!/usr/bin/env python3
"""Consistency checker for the Ringa data and docs.

Usage: python3 tools/check_ringa.py

Reads the dictionary from data/lexicon/ (see tools/ringa_data.py) and checks, exiting
non-zero on any failure:
  1. phonology: every word is built from the grid in data/phonology.json ((C)V(n)
     syllables, no /l/, no clusters, 1-4 morae; core words end in a vowel or -n);
  2. one entry per word: a word is listed in full once; other sections use a
     {"see": word} cross-reference, and every reference points at a real word.
     Words spelled alike with unrelated senses must be numbered with "homonym";
  3. etymology: every entry has one, and every key is "comment" or a language
     code from data/languages.json;
  4. gender (data/gender.json, ringa/07-gender.md): gendered forms only inside a
     declared set of an allowed kind, every set has one neutral member plus male and
     female ones, family sets use -o/-a/-u unless listed as irregular, and every
     meaning that uses a gendered English word (king, wife, ...) says how it handles
     gender;
  5. examples: every word in the bold example sentences of the hand-written docs
     (ringa/*.md) is in the dictionary (after removing the prefixes zo- zi- nyu- ju-
     in- and the ordinal suffix -esu).
Prints the dictionary size.

Candidate mode, for proposing new words:
  python3 tools/check_ringa.py --candidate WORD [WORD ...]
checks each proposed word against the phonology and the current dictionary
(exact clash, one-letter neighbours, prefix/suffix look-alikes) and exits
non-zero if any candidate is illegal or already taken.
"""
import os, re, sys

import ringa_data as rd

DOCS = os.path.join(rd.ROOT, 'ringa')
PHON = rd.phonology()
CONS = sorted(rd.consonants(), key=len, reverse=True)
VOWELS = rd.vowels()
RULES = PHON['rules']
SHAPE_OK = set(RULES.get('interjectionsOutsideShape', []))
PREFIXES = ('nyu', 'zo', 'zi', 'ju')


def shape_error(word):
    """Return a reason string if `word` breaks Ringa phonotactics, else None."""
    for bad in RULES['forbiddenLetters']:
        if bad in word:
            return f'contains /{bad}/'
    i = 0
    while i < len(word):
        if word[i] in VOWELS:
            i += 1
        else:
            c = next((c for c in CONS if word.startswith(c, i)), None)
            if c is None:
                return f'letter {word[i]!r} is not in the alphabet'
            j = i + len(c)
            if j < len(word) and word[j] in VOWELS:
                i = j + 1
            elif c in RULES['syllableFinal'] and i > 0:
                i = j            # syllable-final n (pan, rinpa)
                continue
            else:
                return f'consonant {c!r} not followed by a vowel'
        # optional syllable-final n: before a consonant or at word end
        if i < len(word) and word[i] == 'n' and (i + 1 == len(word) or word[i + 1] not in VOWELS + 'y'):
            i += 1
    return None


def morae(word):
    """Each vowel is one mora; a syllable-final n is one more."""
    return len(re.findall(f'[{VOWELS}]', word)) + len(re.findall(f'n(?![{VOWELS}y])', word))


def words():
    """{word without hyphens: [meaning, ...]} for every dictionary word."""
    out = {}
    for e in rd.lexicon().entries:
        out.setdefault(e['word'].strip('-'), []).append(e['meaning'])
    return out


def known(tok, ws):
    if tok in ws:
        return True
    if tok.startswith('in-') and known(tok[3:], ws):
        return True
    if tok.endswith('esu') and tok[:-3] in ws:
        return True
    for p in PREFIXES:
        if tok.startswith(p) and len(tok) > len(p) and known(tok[len(p):], ws):
            return True
    return False


def example_sentences():
    """Bold spans in the hand-written docs that look like Ringa sentences (contain a particle)."""
    out = []
    for name in sorted(os.listdir(DOCS)):
        if not name.endswith('.md') or name == 'PLAN.md':
            continue
        text = open(os.path.join(DOCS, name), encoding='utf-8').read()
        for span in re.findall(r'\*\*([^*\n]+)\*\*', text):
            toks = re.findall(r"[A-Za-z][A-Za-z'\-]*", span)
            low = [t.lower() for t in toks]
            if '`' in span or '{{' in span or any(len(t) > 1 and t.isupper() for t in toks):
                continue      # templates and English rules, not Ringa
            if any(p in low for p in ('su', 'obu', 'tema', 'kue', 'ya', 'po')) and len(toks) >= 2:
                out.append((name, span, low))
    return out


def neighbours(a, b):
    """True if a and b differ by one substitution, insertion or deletion."""
    if a == b or abs(len(a) - len(b)) > 1:
        return False
    if len(a) == len(b):
        return sum(x != y for x, y in zip(a, b)) == 1
    if len(a) > len(b):
        a, b = b, a
    return any(b[:i] + b[i + 1:] == a for i in range(len(b)))


def check_candidates(cands):
    ws = words()
    bad = 0
    for raw in cands:
        w = raw.strip().lower()
        fails, warns = [], []
        why = shape_error(w)
        if why:
            fails.append(f'breaks the phonology ({why})')
        elif morae(w) > RULES['maxMorae']:
            fails.append(f'{morae(w)} morae (max {RULES["maxMorae"]})')
        if w in ws:
            fails.append(f'already in the dictionary: {"; ".join(ws[w])}')
        for p in PREFIXES:
            if w.startswith(p) and len(w) > len(p) and known(w[len(p):], ws):
                fails.append(f'reads as {p}- + {w[len(p):]!r} (a grammar prefix on an existing word)')
        if w.endswith('esu') and w[:-3] in ws:
            fails.append(f'reads as {w[:-3]!r} + ordinal -esu')
        for p in PREFIXES + ('in',):
            if w.startswith(p) and not any(f.startswith('reads as') for f in fails):
                warns.append(f'starts with {p}-, which learners may parse as a prefix')
        if not why and w[-1] not in VOWELS + 'n':
            warns.append('ends in a bare consonant: loans and interjections only, not core words')
        near = sorted(x for x in ws if neighbours(w, x))
        if near:
            warns.append('one letter from: ' + ', '.join(f'{x} ({ws[x][0]})' for x in near))
        status = 'FAIL' if fails else ('WARN' if warns else 'OK')
        bad += bool(fails)
        print(f'{status} {w} ({morae(w) if not why else "?"} morae)')
        for f in fails:
            print(f'  - fail: {f}')
        for x in warns:
            print(f'  - warn: {x}')
    return 1 if bad else 0


# ------------------------------------------------------------------ the checks
def check_phonology(lex, errors):
    for w in lex.words:
        bare = w.strip('-')
        if bare in SHAPE_OK:
            continue
        why = shape_error(bare) or (morae(bare) > RULES['maxMorae'] and f'{morae(bare)} morae (max {RULES["maxMorae"]})')
        if why:
            errors.append(f'lexicon: {w!r} breaks the phonology ({why})')


def check_structure(lex, errors):
    for sec in lex.sections:
        if not sec['file'].startswith(f'{sec["number"]:02d}-'):
            errors.append(f'{sec["file"]}: "number" is {sec["number"]}, the file name says otherwise')
        for e in lex.section_entries(sec):
            if 'see' in e:
                try:
                    lex.resolve(e)
                except (KeyError, StopIteration):
                    errors.append(f'{sec["file"]}: cross-reference to {e["see"]!r}, which has no entry')
    for w, es in lex.by_word.items():
        if len(es) > 1:
            nums = sorted(e.get('homonym', 0) for e in es)
            if nums != list(range(1, len(es) + 1)):
                where = ', '.join(f'§{e["section"]}' for e in es)
                errors.append(f'lexicon: {w!r} has {len(es)} full entries ({where}); keep one and use {{"see": "{w}"}} '
                              f'elsewhere, or number true homonyms "homonym": 1, 2, ...')
        elif 'homonym' in es[0]:
            errors.append(f'lexicon: {w!r} has "homonym" but only one entry')


def check_etymology(lex, errors):
    langs = rd.languages()
    for e in lex.entries:
        ety = e.get('etymology') or {}
        if not ety:
            errors.append(f'lexicon: {e["word"]!r} has no etymology')
        for k in ety:
            if k != 'comment' and k not in langs:
                errors.append(f'lexicon: {e["word"]!r} etymology uses unknown language code {k!r} (add it to data/languages.json)')


def check_gender(lex, errors):
    pol = rd.load('gender.json')
    sets, kinds, irregular = pol['sets'], pol['kinds'], pol['irregular']
    audit = re.compile(r'\b(' + '|'.join(map(re.escape, pol['auditWords'])) + r')\b', re.I)
    members = {}
    for e in lex.entries:
        g, s = e.get('gender'), e.get('genderSet')
        if s:
            if s not in sets:
                errors.append(f'gender: {e["word"]!r} names unknown set {s!r} (add it to data/gender.json)')
                continue
            if not g:
                errors.append(f'gender: {e["word"]!r} is in set {s!r} but has no "gender"')
            members.setdefault(s, []).append(e)
        elif g in ('m', 'f'):
            errors.append(f'gender: {e["word"]!r} is gendered ({g}) outside a gender set; '
                          'only family words, pronouns and man/woman may be gendered')
        if not g:
            hit = audit.search(e['meaning'])
            if hit:
                errors.append(f'gender: {e["word"]!r} means "{e["meaning"]}" ({hit.group(1)!r} is a gendered word): '
                              'mark it "gender": "n" if it is one neutral word, or put it in a gender set')
    for sid, spec in sets.items():
        if spec['kind'] not in kinds:
            errors.append(f'gender: set {sid!r} has kind {spec["kind"]!r}, which data/gender.json does not allow')
        ms = members.get(sid, [])
        by = {k: [m['word'] for m in ms if m.get('gender') == k] for k in 'mfn'}
        if len(by['n']) != 1:
            errors.append(f'gender: set {sid!r} needs exactly one neutral (n) member, has {by["n"] or "none"}')
        if not by['m'] or not by['f']:
            errors.append(f'gender: set {sid!r} needs a male and a female member, has m={by["m"]} f={by["f"]}')
        if spec['kind'] == 'family':
            for m in ms:
                want = {'m': 'o', 'f': 'a', 'n': 'u'}[m['gender']]
                if m['word'][-1] != want and m['word'] not in irregular:
                    errors.append(f'gender: {m["word"]!r} ({m["gender"]}) in family set {sid!r} should end in -{want}, '
                                  'or be listed under "irregular" with a reason')
    for w in irregular:
        if w not in lex.by_word:
            errors.append(f'gender: irregular word {w!r} is not in the dictionary')
        elif not lex.by_word[w][0].get('genderSet'):
            errors.append(f'gender: irregular word {w!r} is not in any gender set')


def main():
    if len(sys.argv) > 1:
        if sys.argv[1] != '--candidate' or len(sys.argv) < 3:
            print(__doc__)
            return 2
        return check_candidates(sys.argv[2:])
    lex = rd.lexicon()
    errors = []
    check_phonology(lex, errors)
    check_structure(lex, errors)
    check_etymology(lex, errors)
    check_gender(lex, errors)
    ws = words()
    for name, span, toks in example_sentences():
        for t in toks:
            if not known(t, ws):
                errors.append(f'ringa/{name}: {t!r} (in "{span[:60]}") is not in the dictionary')

    print(f'dictionary: {lex.count()} distinct words')
    for e in errors:
        print('FAIL', e)
    print('OK' if not errors else f'{len(errors)} problem(s)')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
