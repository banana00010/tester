#!/usr/bin/env python3
"""Build the Shibo font (TrueType + WOFF2) from the geometry in tools/shibo.py.

Usage:  pip install fonttools shapely brotli
        python3 tools/build_shibo_font.py

Output: ringa/font/Shibo-Regular.ttf and ringa/font/Shibo-Regular.woff2
Every sign is mapped to its code point in the Private Use Area block U+EE00-U+EEFF,
and the Shibo LETTERS (U+EEC0-U+EEDA) are shaped into syllables by ligatures
(tools/shibo_ligatures.py).

It also writes the alternate fonts that read plain ASCII romanization through the same
ligatures: ringa/font/ShiboLatin-Regular.ttf/.woff2, and, from the hand-made
Shibo Sans, ShiboLatin-Sans.ttf/.woff2 (Shibo-Sans.ttf itself gets the letter ligatures).
"""
import os
import sys

from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from shapely.geometry.polygon import orient

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shibo
import shibo_ligatures

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'ringa', 'font')

UPM = 1000
K = 8.5                 # font units per design-box unit
SYL_SHIFT = -10.0       # syllables: box x -10..100 becomes the advance
SYL_ADV = 110.0
SIDE = 7.0              # side bearing of the narrow signs (bare morae, hook, punctuation)
VERSION = '2.000'


def draw(shape, dx):
    """Shapely shape (box units, y down) -> TrueType glyph, x shifted by -dx."""
    pen = TTGlyphPen(None)
    shape = shape.simplify(0.12, preserve_topology=True)
    for poly in getattr(shape, 'geoms', [shape]):
        poly = orient(poly, sign=1.0)  # counter-clockwise in y-down = clockwise in the font
        for ring in [poly.exterior, *poly.interiors]:
            pts = [(round((x - dx) * K), round((shibo.BASE - y) * K)) for x, y in ring.coords[:-1]]
            clean = [p for i, p in enumerate(pts) if p != pts[i - 1]]
            if len(clean) < 3:
                continue
            pen.moveTo(clean[0])
            for p in clean[1:]:
                pen.lineTo(p)
            pen.closePath()
    return pen.glyph()


def notdef():
    pen = TTGlyphPen(None)
    for box in [(60, 0, 540, 700), (110, 50, 490, 650)]:
        x0, y0, x1, y1 = box
        pts = [(x0, y0), (x0, y1), (x1, y1), (x1, y0)]
        if box[0] == 110:
            pts = pts[::-1]
        pen.moveTo(pts[0])
        for p in pts[1:]:
            pen.lineTo(p)
        pen.closePath()
    return pen.glyph()


def write_specimen(woff2):
    """Fill the font into the specimen page template (one self-contained HTML file)."""
    import base64
    with open(woff2, 'rb') as fh:
        b64 = base64.b64encode(fh.read()).decode()
    with open(os.path.join(ROOT, 'tools', 'shibo_specimen_template.html'), encoding='utf-8') as fh:
        page = fh.read().replace('/*SHIBO-WOFF2*/', b64)
    html = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n')
    head, body = page.split('</style>', 1)
    html += head + '</style>\n</head>\n<body>' + body + '</body>\n</html>\n'
    out = os.path.join(OUT, 'specimen.html')
    with open(out, 'w', encoding='utf-8') as fh:
        fh.write(html)
    print('wrote', out)
    return page


def build():
    glyphs, metrics, cmap = {}, {}, {}
    glyphs['.notdef'] = notdef()
    metrics['.notdef'] = (600, 60)
    glyphs['space'] = TTGlyphPen(None).glyph()
    metrics['space'] = (round(30 * K), 0)
    cmap[0x20] = cmap[0xA0] = 'space'

    for cp, gname, label, kind, cons, vowel in shibo.all_signs():
        shape, adv = shibo.sign_shape(kind, cons, vowel, name=label if kind == 'sign' else None)
        if kind == 'syllable':
            dx, width = SYL_SHIFT, SYL_ADV
        else:
            minx, _, maxx, _ = shape.bounds
            dx, width = minx - SIDE, (maxx - minx) + 2 * SIDE
        glyphs[gname] = draw(shape, dx)
        metrics[gname] = (round(width * K), 0)
        cmap[cp] = gname

    order = list(glyphs)
    fb = FontBuilder(UPM, isTTF=True)
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    fb.setupGlyf(glyphs)
    for g in order:  # left side bearing = xMin of the glyph
        glyf = fb.font['glyf'][g]
        glyf.recalcBounds(fb.font['glyf'])
        metrics[g] = (metrics[g][0], getattr(glyf, 'xMin', 0))
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=850, descent=-250)
    fb.setupNameTable({
        'familyName': 'Shibo',
        'styleName': 'Regular',
        'uniqueFontIdentifier': f'Shibo-Regular-{VERSION}',
        'fullName': 'Shibo Regular',
        'psName': 'Shibo-Regular',
        'version': f'Version {VERSION}',
        'description': 'The Shibo syllabary of the Ringa language, encoded at U+EE00-U+EEFF (Private Use Area).',
    })
    fb.setupOS2(sTypoAscender=850, sTypoDescender=-250, sTypoLineGap=200,
                usWinAscent=900, usWinDescent=300, sxHeight=500, sCapHeight=650,
                achVendID='RNGA', fsType=0)
    fb.setupPost()
    from fontTools.misc.timeTools import timestampNow
    fb.setupHead(unitsPerEm=UPM, created=timestampNow(), modified=timestampNow())

    shibo_ligatures.add_ligatures(fb.font)

    os.makedirs(OUT, exist_ok=True)
    ttf = os.path.join(OUT, 'Shibo-Regular.ttf')
    fb.save(ttf)
    fb.font.flavor = 'woff2'
    woff2 = os.path.join(OUT, 'Shibo-Regular.woff2')
    fb.font.save(woff2)
    write_specimen(woff2)
    print(f'wrote {ttf} ({os.path.getsize(ttf)//1024} KB) and {woff2} ({os.path.getsize(woff2)//1024} KB), '
          f'{len(cmap) - 2} Shibo signs')
    build_alternates(ttf)


def build_alternates(regular_ttf):
    """The Latin-reading fonts, and the letter ligatures for the hand-made Shibo Sans."""
    out = [shibo_ligatures.process(regular_ttf, os.path.join(OUT, 'ShiboLatin-Regular.ttf'), 'Shibo Latin')]
    sans = os.path.join(OUT, 'Shibo-Sans.ttf')
    if os.path.exists(sans):
        out.append(shibo_ligatures.process(sans, sans))
        out.append(shibo_ligatures.process(sans, os.path.join(OUT, 'ShiboLatin-Sans.ttf'), 'Shibo Latin Sans'))
    for f in out:
        print('wrote', f, 'and .woff2')


if __name__ == '__main__':
    build()
