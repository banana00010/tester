#!/usr/bin/env python3
"""Build docs/translator.html, the English <-> Ringa translator page.

Usage: python3 tools/build_translator.py

The page is one self-contained HTML file. This script fills the template
tools/translator_template.html with:
  * the translation engine, tools/translator_engine.js (also runnable in Node),
  * the dictionary, read from data/lexicon/ through tools/ringa_data.py, and
  * the Shibo font (ringa/font/Shibo-Regular.woff2), inlined as base64.

Run it again after any edit in data/ so the translator knows the new words.
The grammar the translator follows (OSV, particles, prefixes) is coded in the
template's script and documented in ringa/02-grammar.md.
"""
import base64, json, os, re

import ringa_data as rd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONT = os.path.join(ROOT, 'ringa', 'font', 'Shibo-Regular.woff2')
TEMPLATE = os.path.join(HERE, 'translator_template.html')
ENGINE = os.path.join(HERE, 'translator_engine.js')
OUT = os.path.join(ROOT, 'docs', 'translator.html')

NUMERALS = ['un', 'du', 'tiri', 'fia', 'fifu', 'se', 'sete', 'oto', 'nove', 'deka']


def plain(md):
    """Markdown -> plain text."""
    return re.sub(r'[*_`]', '', md).replace('\\', '').strip()


def lexicon():
    """The dictionary for the engine: {r: word, p: part of speech, m: meaning, e: etymology, s: section}.
    Closed-class words of section 11 get p "gram" (the engine's grammar table FUNC knows their roles);
    prefixes and suffixes are left out (the engine handles them itself)."""
    out = []
    for e in rd.lexicon().entries:
        if '-' in e['word']:
            continue
        pos = rd.pos_list(e['pos'])[0]
        if e['section'] == 11:
            pos = 'gram'
        out.append({'r': e['word'], 'p': pos, 'm': plain(e['meaning']), 'e': rd.etym_text(e['etymology']),
                    's': e['sectionTitle']})
    lex = rd.lexicon()
    for sec in lex.sections:              # a cross-reference that gives the word another sense (herupu, the noun)
        for ref in lex.section_entries(sec):
            if 'see' in ref and 'meaning' in ref and 'pos' in ref:
                e = lex.resolve(ref)
                out.append({'r': e['word'], 'p': ref['pos'], 'm': plain(ref['meaning']), 'e': rd.etym_text(e['etymology']),
                            's': sec['title']})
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
