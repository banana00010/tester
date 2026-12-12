#!/usr/bin/env python3
"""Consistency checker for the Ringa docs.

Usage: python3 tools/check_ringa.py

Checks, and exits non-zero on any failure:
  1. every dictionary word in ringa/03-lexicon.md obeys the phonology
     (01-phonology.md: (C)V(n) syllables from the 22-consonant grid, no /l/,
     no clusters, core words end in a vowel or -n, 1-4 morae);
  2. no word form is listed twice with unrelated meanings (allowlist below);
  3. every word in the bold example sentences of the grammar, lessons,
     reference and script docs is in the dictionary (after removing the
     prefixes zo- zi- nyu- ju- in- and the ordinal suffix -esu).
Prints the dictionary size so the docs can quote a real number.

Candidate mode, for proposing new words:
  python3 tools/check_ringa.py --candidate WORD [WORD ...]
checks each proposed word against the phonology and the current dictionary
(exact clash, one-letter neighbours, prefix/suffix look-alikes) and exits
non-zero if any candidate is illegal or already taken.
"""
import os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'ringa')
CONS = sorted('p b t d k g f v s z sh j h m n ny w r y ts dz ch'.split(), key=len, reverse=True)
VOWELS = 'aeiou'

# Same spelling, two meanings, on purpose (documented in the lexicon).
HOMOPHONES_OK = {'ya', 'dato', 'kafe'}
# Interjections allowed outside the core shape rules.
SHAPE_OK = {'aa'}


def read(name):
    with open(os.path.join(ROOT, name), encoding='utf-8') as fh:
        return fh.read()


def shape_error(word):
    """Return a reason string if `word` breaks Ringa phonotactics, else None."""
    if 'l' in word:
        return 'contains /l/'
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
            elif c == 'n' and i > 0:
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
    return len(re.findall('[aeiou]', word)) + len(re.findall('n(?![aeiouy])', word))


def lexicon():
    """Return {word: [meaning, ...]} from 03-lexicon.md."""
    text = read('03-lexicon.md')
    words = {}

    def add(w, meaning):
        w = w.strip().lower()
        if re.fullmatch(r'[a-z]+', w):
            words.setdefault(w, []).append(meaning.strip())

    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 3 and re.fullmatch(r'[a-z][a-z ,/]*', cells[0]) and cells[0] not in ('word', 'form'):
            if ' ' in cells[0].replace(', ', ',').replace(' / ', '/'):
                continue          # compounds like "kato negu"
            meaning = cells[2] if len(cells) >= 4 else cells[1]
            forms = re.split(r'\s*[,/]\s*', cells[0])
            parts = re.split(r'\s*/\s*', meaning)
            for k, w in enumerate(forms):
                add(w, parts[k] if len(parts) == len(forms) else meaning)
    # adjective lists: **Label (n):** word gloss · word gloss
    for line in re.findall(r'^\*\*[A-Z][^*]*\(\d+\):\*\* (.*)$', text, re.M):
        for item in line.split(' · '):
            w, _, gloss = item.partition(' ')
            add(w, gloss)
    # grammar-word summary: - Label: **w** gloss, **w w w**
    sec = text[text.index('## 11.'):text.index('## 12.')]
    for bold in re.findall(r'\*\*([^*]+)\*\*', sec):
        for w in re.split(r'[\s/]+', bold.replace('-', ' ')):
            if w and w not in ('nyu', 'zo', 'zi', 'ju', 'in'):
                add(w, 'grammar word')
    return words


STOP = {'a', 'an', 'the', 'to', 'up', 'be', 'of'}
PREFIXES = ('nyu', 'zo', 'zi', 'ju')
# words that really are prefix + word (plural pronouns)
PREFIXED_OK = {'jumi', 'jutu', 'juonu', 'juono', 'juona'}


def known(tok, words):
    if tok in words:
        return True
    if tok.startswith('in-') and known(tok[3:], words):
        return True
    if tok.endswith('esu') and tok[:-3] in words:
        return True
    for p in PREFIXES:
        if tok.startswith(p) and len(tok) > len(p) and known(tok[len(p):], words):
            return True
    return False


def example_sentences():
    """Bold spans that look like Ringa sentences (contain a particle)."""
    out = []
    for name in ('02-grammar.md', '04-lessons.md', '05-reference.md', '06-script.md', 'README.md'):
        for span in re.findall(r'\*\*([^*\n]+)\*\*', read(name)):
            toks = re.findall(r"[A-Za-z][A-Za-z'\-]*", span)
            low = [t.lower() for t in toks]
            if '`' in span or any(len(t) > 1 and t.isupper() for t in toks):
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
    words = lexicon()
    bad = 0
    for raw in cands:
        w = raw.strip().lower()
        fails, warns = [], []
        why = shape_error(w)
        if why:
            fails.append(f'breaks the phonology ({why})')
        elif morae(w) > 4:
            fails.append(f'{morae(w)} morae (max 4)')
        if w in words:
            fails.append(f'already in the dictionary: {"; ".join(words[w])}')
        for p in PREFIXES:
            if w.startswith(p) and len(w) > len(p) and known(w[len(p):], words):
                fails.append(f'reads as {p}- + {w[len(p):]!r} (a grammar prefix on an existing word)')
        if w.endswith('esu') and w[:-3] in words:
            fails.append(f'reads as {w[:-3]!r} + ordinal -esu')
        for p in PREFIXES + ('in',):
            if w.startswith(p) and not any(f.startswith('reads as') for f in fails):
                warns.append(f'starts with {p}-, which learners may parse as a prefix')
        if not why and w[-1] not in VOWELS + 'n':
            warns.append('ends in a bare consonant: loans and interjections only, not core words')
        near = sorted(x for x in words if neighbours(w, x))
        if near:
            warns.append('one letter from: ' + ', '.join(f'{x} ({words[x][0]})' for x in near))
        status = 'FAIL' if fails else ('WARN' if warns else 'OK')
        bad += bool(fails)
        print(f'{status} {w} ({morae(w) if not why else "?"} morae)')
        for f in fails:
            print(f'  - fail: {f}')
        for x in warns:
            print(f'  - warn: {x}')
    return 1 if bad else 0


def main():
    if len(sys.argv) > 1:
        if sys.argv[1] != '--candidate' or len(sys.argv) < 3:
            print(__doc__)
            return 2
        return check_candidates(sys.argv[2:])
    words = lexicon()
    errors = []

    for w in sorted(words):
        if w in SHAPE_OK:
            continue
        why = shape_error(w) or (morae(w) > 4 and f'{morae(w)} morae (max 4)')
        if why:
            errors.append(f'lexicon: {w!r} breaks the phonology ({why})')

    for w, meanings in sorted(words.items()):
        senses = [set(re.findall(r'[a-z]+', m.lower().split('(')[0])) - STOP
                  for m in meanings if m != 'grammar word']
        clash = any(not (a & b) for i, a in enumerate(senses) for b in senses[i + 1:])
        if clash and w not in HOMOPHONES_OK:
            errors.append(f'lexicon: {w!r} has unrelated meanings: {meanings}')

    for w in sorted(words):
        for p in PREFIXES:
            rest = w[len(p):]
            if w.startswith(p) and rest in words and w not in PREFIXED_OK:
                errors.append(f'lexicon: {w!r} reads as {p}- + {rest!r} (a grammar prefix on an existing word)')

    for name, span, toks in example_sentences():
        for t in toks:
            if not known(t, words):
                errors.append(f'{name}: {t!r} (in "{span[:60]}") is not in the dictionary')

    print(f'dictionary: {len(words)} distinct words')
    for e in errors:
        print('FAIL', e)
    print('OK' if not errors else f'{len(errors)} problem(s)')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
