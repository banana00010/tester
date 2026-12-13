#!/usr/bin/env python3
"""Check the Shibo ligature fonts against the converter in tools/shibo.py.

    pip install uharfbuzz fonttools shapely
    python3 tools/test_shibo_ligatures.py

For every dictionary word, every example sentence and a list of tricky spellings it
shapes the text with HarfBuzz (the engine Chrome, Firefox and Android use) and checks
that the glyphs are exactly the signs shibo.to_shibo() gives:
  * Shibo-Regular / Shibo-Sans with the Shibo LETTER code points (U+EEC0-U+EEDA)
  * ShiboLatin-Regular / ShiboLatin-Sans with plain ASCII, lower case and Capitalized
It also shapes every pair of mora signs (U+EE00-U+EEBF) to prove they never ligate.
"""
import os
import sys

import uharfbuzz as hb
from fontTools.ttLib import TTFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shibo
import check_ringa

FONT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'ringa', 'font')
INVISIBLE = {'let_sep', 'let_hyphen'}

TRICKY = ["kan'a", "kan'ya", 'kanya', 'anna', 'annya', 'nnya', 'katta', 'kattsa', 'massha', 'matcha',
          'kaddza', 'tsu', 'chi', 'shu', 'nyo', 'kats', 'kash', 'n', 'sh', 'kanto', 'kansha', 'onyu',
          'hayo', 'chao', 'ai', 'aoi', 'kakka', 'mamma', 'an', 'in', 'un', "n'a", 'yya', 'ryo', 'dzo',
          'Kato su eda.', 'Pan obu kindu su eda!', 'Hayo, onu?', 'kato-su']


class Shaper:
    def __init__(self, path):
        blob = hb.Blob.from_file_path(path)
        self.font = hb.Font(hb.Face(blob))
        tt = TTFont(path)
        self.names = tt.getGlyphOrder()
        self.cmap = tt.getBestCmap()

    def glyphs(self, text):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.font, buf, {})
        return [self.names[i.codepoint] for i in buf.glyph_infos if self.names[i.codepoint] not in INVISIBLE]

    def expected(self, text):
        return [self.cmap[ord(c)] for c in shibo.to_shibo(text.replace('-', ''))]


def main():
    words = sorted(check_ringa.lexicon())
    sentences = [span for _, span, _ in check_ringa.example_sentences()]
    texts = []
    for t in words + TRICKY + sentences:
        try:
            shibo.to_shibo(t.replace('-', ''))
            texts.append(t)
        except shibo.RingaSpellingError:
            pass
    fails, checks = [], 0
    for name, latin in [('Shibo-Regular', False), ('Shibo-Sans', False),
                        ('ShiboLatin-Regular', True), ('ShiboLatin-Sans', True)]:
        s = Shaper(os.path.join(FONT, name + '.ttf'))
        for t in texts:
            want = s.expected(t)
            inputs = [t, t.capitalize(), t.upper()] if latin else [shibo.to_letters(t.replace('-', ''))]
            for inp in inputs:
                got = s.glyphs(inp)
                checks += 1
                if got != want:
                    fails.append(f'{name}: {inp!r} -> {got} (want {want})')
        # mora signs must stay exactly as encoded, alone and in every pair
        signs = [cp for cp in s.cmap if shibo.BLOCK_START <= cp < shibo.LETTERS_START]
        for a in signs:
            for b in signs:
                checks += 1
                if s.glyphs(chr(a) + chr(b)) != [s.cmap[a], s.cmap[b]]:
                    fails.append(f'{name}: mora pair U+{a:04X} U+{b:04X} did not stay as encoded')
    print(f'{checks} shaping checks on {len(texts)} texts ({len(words)} dictionary words)')
    for f in fails[:40]:
        print('FAIL', f)
    if fails:
        print(f'{len(fails)} failures')
        sys.exit(1)
    print('all passed')


if __name__ == '__main__':
    main()
