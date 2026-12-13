#!/usr/bin/env python3
"""Teach a Shibo font to spell: add the LETTER glyphs and the ligatures that turn a
run of letters (k a t o) into syllable signs (ka to).

Two kinds of input are wired to the same letter glyphs:
  * the Shibo LETTER code points U+EEC0-U+EEDA (see tools/shibo.py). Every Shibo
    font gets these: it is the primary, Private Use Area way to write with ligatures.
  * plain ASCII a-z / A-Z, ' and -, only in the alternate "Shibo Latin" fonts, so
    ordinary romanized Ringa (Kato su eda.) shows up as Shibo and still copies,
    searches and spell-checks as Latin text.

The syllable, bare-mora and punctuation signs (U+EE00-U+EEBF) are never used as
ligature components, so mora text and letter text can never run into each other.

The rules mirror shibo.syllabify() exactly; tools/test_shibo_ligatures.py shapes the
whole dictionary with HarfBuzz and checks it against the converter.

Usage:
    python3 tools/shibo_ligatures.py IN.ttf OUT.ttf [--latin "Family Name"]
Normally you do not call this by hand: tools/build_shibo_font.py runs it for every font.
"""
import copy
import os
import sys

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shibo

V = shibo.VOWELS
FIRST_OF_GEMINATE = {'ts': 't', 'sh': 's', 'ch': 't', 'dz': 'd', 'ny': 'n'}   # tts ssh tch ddz nny
LETTER = lambda ch: 'let_' + ('sep' if ch == "'" else ch)
FALLBACK = 'let_unknown'     # c on its own, and l q x in the Latin fonts
HYPHEN = 'let_hyphen'        # Latin fonts: a hyphen joins words and is not written


def _fea(cmap):
    """The OpenType feature code. cmap: code point -> glyph name of the PUA signs."""
    syl = lambda c, v: cmap[shibo.codepoint(c, v)]
    bare = lambda c: cmap[shibo.codepoint(c, None)]
    hook = cmap[shibo.sign_codepoint('n-hook')]
    seq = lambda s: ' '.join(LETTER(ch) for ch in s)
    vowels = '[' + seq(V) + ']'
    all_syl = [syl(c, v) for c in shibo.CONSONANTS for v in V] + [LETTER(v) for v in V]

    L = ['languagesystem DFLT dflt;', 'languagesystem latn dflt;', '',
         '@SYL = [' + ' '.join(all_syl) + '];', '']

    # 1. a doubled consonant before a vowel is the bare mora of that consonant:
    #    t-ts-a is bare ts + tsa (the single-letter ones, kk pp mm..., need no rule:
    #    a k that starts no syllable is already the bare k)
    L.append('lookup gemination {')
    for dig, first in FIRST_OF_GEMINATE.items():
        if dig != 'ny':
            L.append(f"  sub {LETTER(first)}' {seq(dig)} {vowels} by {bare(dig)};")
    L.append('} gemination;')
    # ...but n-ny after a vowel is the final -n hook + nya (handled by the n rules below)
    L.append('lookup gemination_ny {')
    L.append(f"  ignore sub {vowels} {LETTER('n')}' {seq('ny')} {vowels};")
    L.append(f"  sub {LETTER('n')}' {seq('ny')} {vowels} by {bare('ny')};")
    L.append('} gemination_ny;')

    # 2. syllables, longest match first (feaLib sorts each ligature set by length)
    L.append('lookup syllables {')
    for c in shibo.CONSONANTS:
        for v in V:
            if c:
                L.append(f'  sub {seq(c + v)} by {syl(c, v)};')
        if len(c) == 2:
            L.append(f'  sub {seq(c)} by {bare(c)};')       # sh at the end of a word
    L.append(f"  sub {seq('n')} {LETTER(chr(39))} by {hook};")  # kan'a: the apostrophe only separates
    L.append('} syllables;')

    # 3. an n left over after a syllable is the final -n hook (its letter glyph already is);
    #    an n that follows no syllable is the bare n mora
    L.append('lookup bare_n {')
    L.append(f"  ignore sub @SYL {LETTER('n')}';")
    L.append(f"  sub {LETTER('n')}' by {bare('n')};")
    L.append('} bare_n;')

    # 4. every letter still on its own becomes its sign: a vowel, a bare consonant, the hook
    L.append('lookup single_letters {')
    for v in V:
        L.append(f'  sub {LETTER(v)} by {syl("", v)};')
    for c in shibo.CONSONANTS:
        if len(c) == 1 and c != 'n':
            L.append(f'  sub {LETTER(c)} by {bare(c)};')
    L.append(f"  sub {LETTER('n')} by {hook};")
    L.append('} single_letters;')

    lookups = ' '.join(f'lookup {n};' for n in ('gemination', 'gemination_ny', 'syllables', 'bare_n', 'single_letters'))
    for feat in ('rlig', 'liga', 'calt'):   # rlig cannot be switched off (letter-spacing turns liga off)
        L.append(f'feature {feat} {{ {lookups} }} {feat};')
    return '\n'.join(L) + '\n'


def _box(width):
    """A small hollow box for letters that are not Ringa (c alone, l, q, x)."""
    pen = TTGlyphPen(None)
    x0, x1, y0, y1 = 60, width - 60, 0, 420
    for (a, b, c, d), rev in [((x0, y0, x1, y1), False), ((x0 + 50, y0 + 50, x1 - 50, y1 - 50), True)]:
        pts = [(a, b), (a, d), (c, d), (c, b)]
        if rev:
            pts = pts[::-1]
        pen.moveTo(pts[0])
        for p in pts[1:]:
            pen.lineTo(p)
        pen.closePath()
    return pen.glyph()


def add_ligatures(font, latin_family=None):
    """Add letter glyphs, letter code points and the ligature lookups to a Shibo TTFont.
    With latin_family, also map ASCII letters and rename the font to that family."""
    glyf, hmtx = font['glyf'], font['hmtx']
    order = [g for g in font.getGlyphOrder() if not g.startswith('let_')]
    for g in list(glyf.keys()):
        if g.startswith('let_'):
            del glyf.glyphs[g]
            del hmtx.metrics[g]
    if 'GSUB' in font:
        del font['GSUB']
    pua = {cp: g for cp, g in font.getBestCmap().items()
           if shibo.BLOCK_START <= cp < shibo.LETTERS_START}

    # letter glyphs: each letter on its own looks like what it means on its own
    looks = {v: pua[shibo.codepoint('', v)] for v in V}
    looks.update({c: pua[shibo.codepoint(c, None)] for c in shibo.CONSONANTS if len(c) == 1})
    looks['n'] = pua[shibo.sign_codepoint('n-hook')]
    new = {}
    for ch in shibo.RINGA_LETTERS:
        if ch in looks:
            new[LETTER(ch)] = (copy.deepcopy(glyf[looks[ch]]), hmtx[looks[ch]])
    adv = hmtx[pua[shibo.codepoint('k', None)]][0]
    new[FALLBACK] = (_box(adv), (adv, 60))
    new[LETTER('c')] = (_box(adv), (adv, 60))
    new[LETTER("'")] = (TTGlyphPen(None).glyph(), (0, 0))
    if latin_family:
        new[HYPHEN] = (TTGlyphPen(None).glyph(), (0, 0))

    font.setGlyphOrder(order + list(new))
    glyf.glyphOrder = order + list(new)
    for g, (outline, metrics) in new.items():
        glyf[g] = outline
        hmtx[g] = metrics

    # code points
    letters = {shibo.letter_codepoint(ch): LETTER(ch) for ch in shibo.RINGA_LETTERS + "'"}
    if latin_family:
        for ch in 'abcdefghijklmnopqrstuvwxyz':
            g = LETTER(ch) if ch in shibo.RINGA_LETTERS else FALLBACK
            letters[ord(ch)] = letters[ord(ch.upper())] = g
        letters.update({0x27: LETTER("'"), 0x2019: LETTER("'"), 0x2D: HYPHEN, 0x2010: HYPHEN})
        for p in '.,?!':
            letters[ord(p)] = pua[shibo.sign_codepoint(p)]
    for table in font['cmap'].tables:
        if table.isUnicode():
            for cp, g in list(table.cmap.items()):
                if cp >= shibo.LETTERS_START and cp <= 0xEEFF or g.startswith('let_'):
                    del table.cmap[cp]
            table.cmap.update({cp: g for cp, g in letters.items() if table.format != 4 or cp <= 0xFFFF})

    addOpenTypeFeaturesFromString(font, _fea(pua))

    if latin_family:
        _rename(font, latin_family)
    return font


def _rename(font, family):
    name = font['name']
    old_family = name.getDebugName(1)
    style = name.getDebugName(2) or 'Regular'
    ps = family.replace(' ', '') + '-' + style.replace(' ', '')
    full = f'{family} {style}' if style != 'Regular' else f'{family} Regular'
    version = name.getDebugName(5) or 'Version 1.000'
    for rec in list(name.names):
        if rec.nameID in (1, 3, 4, 6, 16, 17):
            name.removeNames(nameID=rec.nameID)
    name.setName(family, 1, 3, 1, 0x409)
    name.setName(f'{ps}-{version.split()[-1]}', 3, 3, 1, 0x409)
    name.setName(full, 4, 3, 1, 0x409)
    name.setName(ps, 6, 3, 1, 0x409)
    name.setName(f'{old_family} that reads plain romanized Ringa: ASCII letters are shaped into Shibo '
                 'syllables by ligatures, so the text stays Latin.', 10, 3, 1, 0x409)


def process(src, dst, latin_family=None):
    font = TTFont(src)
    add_ligatures(font, latin_family)
    font.save(dst)
    if dst.endswith('.ttf'):
        font = TTFont(dst)
        font.flavor = 'woff2'
        font.save(dst[:-4] + '.woff2')
    return dst


if __name__ == '__main__':
    args = sys.argv[1:]
    fam = None
    if '--latin' in args:
        k = args.index('--latin')
        fam = args[k + 1]
        del args[k:k + 2]
    process(args[0], args[1], fam)
    print('wrote', args[1])
