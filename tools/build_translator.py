#!/usr/bin/env python3
"""Build docs/translator.html, the English <-> Ringa translator page.

Usage: python3 tools/build_translator.py

The page is one self-contained HTML file. This script fills the template
tools/translator_template.html with:
  * the translation engine, tools/translator_engine.js (also runnable in Node),
  * the dictionary, read from ringa/03-lexicon.md (every table row, the closed
    adjective lists in section 8 and the grammar-word summary in section 11), and
  * the Shibo font (ringa/font/Shibo-Regular.woff2), inlined as base64.

Run it again after any lexicon edit so the translator knows the new words.
The grammar the translator follows (OSV, particles, prefixes) is coded in the
template's script and documented in ringa/02-grammar.md.
"""
import base64, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LEX = os.path.join(ROOT, 'ringa', '03-lexicon.md')
FONT = os.path.join(ROOT, 'ringa', 'font', 'Shibo-Regular.woff2')
TEMPLATE = os.path.join(HERE, 'translator_template.html')
ENGINE = os.path.join(HERE, 'translator_engine.js')
OUT = os.path.join(ROOT, 'docs', 'translator.html')

POS_NAMES = {'n': 'n', 'v': 'v', 'adj': 'adj', 'adj/v': 'adj', 'int': 'int', 'adv': 'adv',
             'interj': 'interj', 'num': 'num', 'pron': 'pron', 'suf': 'suf'}
NUMERALS = ['un', 'du', 'tiri', 'fia', 'fifu', 'se', 'sete', 'oto', 'nove', 'deka']


def plain(md):
    """Markdown cell -> plain text."""
    return re.sub(r'[*_`]', '', md).strip()


def lexicon():
    text = open(LEX, encoding='utf-8').read()
    entries, section = [], ''

    def add(r, pos, meaning, etym=''):
        r = r.strip().lower()
        if re.fullmatch(r'[a-z]+', r):
            entries.append({'r': r, 'p': pos, 'm': meaning.strip(), 'e': plain(etym), 's': section})

    for line in text.splitlines():
        h = re.match(r'^## \d+\. (.*)', line)
        if h:
            section = plain(h.group(1)).split(' — ')[0].split(' (')[0]
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) < 3 or not re.fullmatch(r'[a-z][a-z ,/-]*', cells[0]) or cells[0] in ('word', 'form'):
            continue
        if section.startswith('Sample'):
            continue                                  # compounds, not words
        if len(cells) >= 4:
            pos, meaning, etym = POS_NAMES.get(cells[1], cells[1]), cells[2], cells[3]
        else:                                         # the verb table has no POS column
            pos, meaning, etym = 'v', cells[1], cells[2]
        forms = re.split(r'\s*[,/]\s*', cells[0])
        if forms == NUMERALS:
            for k, w in enumerate(forms):
                add(w, 'num', str(k + 1), etym)
            continue
        core = re.sub(r'\([^)]*\)', '', meaning)
        parts = [p.strip() for p in core.split(' / ')]
        for k, w in enumerate(forms):
            if len(parts) == len(forms) and len(forms) > 1:
                note = re.search(r'\(([^)]*)\)', meaning)
                m = parts[k] + (f' ({note.group(1)})' if note and k == len(forms) - 1 else '')
            else:
                m = meaning
            add(w, pos, m, etym)

    # section 8: **Colors (10):** roto red · vaito white ...
    section = 'Qualities'
    for line in re.findall(r'^\*\*[A-Z][^*]*\(\d+\):\*\* (.*)$', text, re.M):
        for item in line.split(' · '):
            w, _, gloss = item.partition(' ')
            add(w, 'adj', re.sub(r'\(cross-ref[^)]*\)', '', gloss))

    # section 11: - Label: **w** gloss, **w** gloss
    section = 'Grammar words'
    sec = text[text.index('## 11.'):text.index('## 12.')]
    for w, gloss in re.findall(r'\*\*([a-z]+)!?\*\* ([a-z][a-z /]*)', sec):
        add(w, 'gram', gloss)

    # one entry per (word, meaning): drop exact duplicates (doma, eda, dia ... are listed twice)
    seen, out = set(), []
    for e in entries:
        key = (e['r'], e['m'])
        if key not in seen:
            seen.add(key)
            out.append(e)
    return out


def main():
    lex = lexicon()
    font = base64.b64encode(open(FONT, 'rb').read()).decode('ascii')
    html = open(TEMPLATE, encoding='utf-8').read()
    html = html.replace('/*SHIBO-WOFF2*/', font)
    html = html.replace('/*ENGINE*/', open(ENGINE, encoding='utf-8').read())
    html = html.replace('/*RINGA-LEXICON*/[]', json.dumps(lex, ensure_ascii=False, separators=(',', ':')))
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, 'w', encoding='utf-8') as fh:
        fh.write(html)
    print(f'{os.path.relpath(OUT, ROOT)}: {len(lex)} dictionary entries, {len(html) // 1024} KB')


if __name__ == '__main__':
    main()
