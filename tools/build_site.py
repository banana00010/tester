#!/usr/bin/env python3
"""Build the data files for the Ringa website (docs/).

Usage: python3 tools/build_site.py

Reads ringa/03-lexicon.md and writes:
  docs/data/lexicon.json   the dictionary as JSON
  docs/data/lexicon.js     the same, as `window.RINGA_LEXICON = [...]`, so the
                           pages also work when opened straight from disk
and copies the Shibo font into docs/assets/.
Run it after any lexicon edit (after tools/check_ringa.py passes).
"""
import json, os, re, shutil

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(HERE, 'ringa')
OUT = os.path.join(HERE, 'docs')

POS_NAMES = {'n': 'noun', 'v': 'verb', 'adj': 'adjective', 'adv': 'adverb', 'int': 'question word',
             'interj': 'interjection', 'num': 'number', 'pron': 'pronoun', 'prep': 'preposition',
             'conj': 'connector', 'part': 'particle', 'det': 'determiner', 'pfx': 'prefix'}


def clean(md):
    """Markdown cell -> plain text with *italics* kept as <i>."""
    md = re.sub(r'\*\*([^*]+)\*\*', r'\1', md)
    md = re.sub(r'\*([^*]+)\*', r'<i>\1</i>', md)
    md = md.replace('`', '')
    return md.strip()


def section_name(h):
    h = re.sub(r'^##\s*\d+\.\s*', '', h)
    h = re.sub(r'\s*\(.*', '', h)
    return h.split(' — ')[0].strip()


def parse():
    text = open(os.path.join(SRC, '03-lexicon.md'), encoding='utf-8').read()
    entries, seen = [], set()
    section = ''
    default_pos = ''
    for line in text.splitlines():
        if line.startswith('## '):
            if line.startswith('## 11.') or line.startswith('## 12.'):
                section = None
                continue
            section = section_name(line)
            default_pos = 'v' if section.startswith('Verbs') else ''
            continue
        if section is None:
            continue
        m = re.match(r'^\*\*([A-Z][^*]*)\((\d+)\):\*\* (.*)$', line)
        if m:            # adjective lists
            for item in m.group(3).split(' · '):
                w, _, gloss = item.partition(' ')
                gloss = re.sub(r'\s*\(cross-ref.*\)', '', gloss)
                key = (w, gloss)
                if key not in seen:
                    seen.add(key)
                    entries.append(dict(word=w, pos='adj', meaning=gloss, etym='', section='Qualities',
                                        group=m.group(1).strip()))
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if not line.startswith('|') or len(cells) < 3 or cells[0].lower() in ('word', 'form') or set(cells[0]) <= set('-: '):
            continue
        if not re.fullmatch(r'[a-z][a-z \-,/]*', cells[0]):
            continue
        if len(cells) >= 4:
            word, pos, meaning, etym = cells[:4]
        else:
            word, meaning, etym = cells[:3]
            pos = default_pos
        forms = [f for f in re.split(r'\s*/\s*', word) if f]
        parts = re.split(r'\s*/\s*', meaning)
        split = len(forms) > 1 and len(parts) == len(forms)
        for k, f in enumerate(forms):
            mean = parts[k] if split else meaning
            key = (f, mean)
            if key in seen:
                continue
            seen.add(key)
            entries.append(dict(word=f, pos=pos, meaning=clean(mean), etym=clean(etym), section=section,
                                related=[x for x in forms if x != f] if len(forms) > 1 else []))
    entries += grammar_words(text, {e['word'] for e in entries})
    for e in entries:
        e['posName'] = POS_NAMES.get(e['pos'], e['pos'])
    return entries


def grammar_words(lex, have):
    """Particles, prefixes, prepositions and the other closed-class words:
    tables in 02-grammar.md (§2 particles, §3 tense, §7 prepositions), then the
    `**word** gloss` pairs of 03-lexicon.md §11 for the rest."""
    gram = open(os.path.join(SRC, '02-grammar.md'), encoding='utf-8').read()
    out = []

    def add(w, pos, meaning, etym=''):
        if w and w not in have:
            have.add(w)
            out.append(dict(word=w, pos=pos, meaning=clean(meaning), etym=clean(etym),
                            section='Grammar words', related=[]))

    def table(sec_start, sec_end):
        sec = gram[gram.index(sec_start):gram.index(sec_end)]
        for line in sec.splitlines():
            c = [x.strip() for x in line.strip().strip('|').split('|')]
            m = re.fullmatch(r'\*\*([a-z\-]+)\*\*', c[0]) if c else None
            if m and len(c) >= 3:
                yield m.group(1), c

    for w, c in table('## 2. Particles', '### 2.1'):
        add(w, 'part', c[2], 'from ' + c[1])
    for w, c in table('## 3. Verbs', '### 3.1'):
        add(w, 'pfx', c[2], c[1])
    add('nyu-', 'pfx', 'not (before the tense prefix)', 'invented')
    add('ju-', 'pfx', 'plural', 'invented')
    for w, c in table('## 7. Prepositions', '## 8. Pronouns'):
        add(w.rstrip('-') if w != 'in-' else 'in-', 'prep', c[2], 'from ' + c[1])

    add('nei', 'interj', 'no', '<i>nein, nee, nei</i>')
    out.append(dict(word='ya', pos='interj', meaning='yes', etym='<i>ja</i>', section='Grammar words', related=[]))
    sec = lex[lex.index('## 11.'):lex.index('## 12.')]
    for line in sec.splitlines():
        label = line[2:].split(':')[0].lower()
        pos = ('interj' if 'interj' in label else 'conj' if 'connect' in label else 'det' if 'demonstr' in label
               else 'adv' if 'compar' in label or 'polite' in label else 'int' if 'question' in label else 'part')
        for w, gloss in re.findall(r'\*\*([a-z][a-z \-/.]*?)\*\*\s*((?:(?!\*\*).)*)', line):
            gloss = gloss.strip().rstrip(',;').strip()
            etym = ''
            m = re.match(r'^(.*?)\s*\((.*)\)\s*$', gloss)
            if m:
                gloss, etym = m.group(1), m.group(2)
            if 'politeness' in label:
                gloss, etym = 'please (polite softener at the end of a sentence)', etym or gloss
            for f in re.split(r'\s*/\s*', w):
                if ' ' not in f.strip() and gloss:
                    add(f.strip(), pos, gloss, etym)
    return out


def main():
    entries = parse()
    os.makedirs(os.path.join(OUT, 'data'), exist_ok=True)
    os.makedirs(os.path.join(OUT, 'assets'), exist_ok=True)
    data = json.dumps(entries, ensure_ascii=False, indent=1)
    open(os.path.join(OUT, 'data', 'lexicon.json'), 'w', encoding='utf-8').write(data + '\n')
    open(os.path.join(OUT, 'data', 'lexicon.js'), 'w', encoding='utf-8').write(
        '// Generated by tools/build_site.py from ringa/03-lexicon.md. Do not edit by hand.\n'
        'window.RINGA_LEXICON = ' + data + ';\n')
    shutil.copy(os.path.join(SRC, 'font', 'Shibo-Regular.woff2'), os.path.join(OUT, 'assets', 'Shibo-Regular.woff2'))
    shutil.copy(os.path.join(SRC, 'font', 'Shibo-Sans.woff2'), os.path.join(OUT, 'assets', 'Shibo-Sans.woff2'))
    for latin in ('ShiboLatin-Regular.woff2', 'ShiboLatin-Sans.woff2'):   # the fonts that read plain letters
        shutil.copy(os.path.join(SRC, 'font', latin), os.path.join(OUT, 'assets', latin))
    print(f'{len(entries)} dictionary entries, {len({e["word"] for e in entries})} distinct words -> docs/data/')


if __name__ == '__main__':
    main()
