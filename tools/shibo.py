#!/usr/bin/env python3
"""Shibo v2: the Ringa script, its glyph geometry and its Unicode (Private Use Area) mapping.

This one module is the single source of truth. The font builder, the chart and the
text converter all import it, so the drawings, the code points and the spelling rules
can never drift apart.

Design (see ringa/06-script.md for the full description): a cursive brush script that
should pass for Japanese handwriting without any sign being a real kana.
  * every syllable sign is a HEAD (the consonant, upper left) and a falling STEM
    whose ending is the vowel: a hook, e zig, i plain stem + low tick, o loop, u curl
  * heads are featural: one shape per place of articulation, one regular change per manner
        place   labial bowl  p    alveolar dash  t    palatal curl  (no stop)    velar angle  k
        manner  stop         the plain head
                fricative    a tick beside the top of the stem
                nasal        the head closed into a loop
                approximant  the head turned into a wave
                affricate    a tick across the head
                voiced       two short marks at the top right (dakuten, made universal)
  * a small ring means "nothing": in the head = bare vowel, instead of the stem = bare consonant
    (written small on the line)
  * final -n is its own hook sign
  * every stroke is drawn with a round brush that swells and tapers (see _brush)

Geometry lives in a 100 x 100 box, y pointing down, baseline at y = 90.
"""
import math

from shapely.geometry import LineString, Point
from shapely.ops import unary_union

# ------------------------------------------------------------------ inventory
import ringa_data

# The inventory comes from data/phonology.json, so the script and the phonology can never drift apart.
VOWELS = ringa_data.vowels()
# Row order of the code chart (the null consonant first, then the grid order of data/phonology.json).
# The code points depend on this order: changing it re-encodes every sign.
CONSONANTS = [''] + ringa_data.consonants()
assert CONSONANTS == ['', 'p', 'b', 't', 'd', 'k', 'g', 'f', 'v', 's', 'z', 'sh', 'j', 'h', 'm', 'n', 'ny',
                      'w', 'r', 'y', 'ts', 'dz', 'ch'], 'data/phonology.json changed the consonant order: Shibo code points would move'

# --------------------------------------------------------------- Unicode map
# U+EE00-U+EEFF lies in the BMP Private Use Area. The ConScript registries
# (CSUR and UCSUR) use E000-EDFF and F4C0-F4EF / F8A0-F8FF, so EE00 is free.
BLOCK_START = 0xEE00
BARE_COL = 5            # column of the bare consonant mora in each row
ROW_LEN = 8             # columns 6 and 7 of each row are reserved
SIGNS_ROW = 23          # row 23 holds the hook and the punctuation
SIGNS = {'n-hook': 0, '.': 1, ',': 2, '?': 3, '!': 4}
SIGN_NAMES = {'n-hook': 'final -n hook', '.': 'full stop', ',': 'comma',
              '?': 'question mark', '!': 'exclamation mark'}


# U+EEC0-U+EEDA: the Shibo LETTERS. One code point per letter of the Ringa alphabet, at
# U+EEC0 + its position in a-z (so l, q and x stay unassigned), plus U+EEDA, the
# separator (the apostrophe of kan'a). They are only ever the INPUT of the font's
# ligatures: a run of letters such as k a t o is shaped into the syllable signs ka to.
# The syllable, bare-mora and punctuation signs above (U+EE00-U+EEBF) are never
# ligature components, so text written with them is drawn exactly as encoded.
LETTERS_START = 0xEEC0
RINGA_LETTERS = 'abcdefghijkmnoprstuvwyz'
SEPARATOR = 0xEEDA


def letter_codepoint(ch):
    """Code point of a Ringa letter (a-z without l, q, x) or of the separator (')."""
    if ch == "'":
        return SEPARATOR
    ch = ch.lower()
    if ch not in RINGA_LETTERS:
        raise ValueError(f'{ch!r} is not a letter of the Ringa alphabet')
    return LETTERS_START + ord(ch) - ord('a')


def codepoint(cons, vowel):
    """Code point of a syllable (vowel in aeiou) or bare mora (vowel None)."""
    row = CONSONANTS.index(cons)
    if vowel is None:
        if not cons:
            raise ValueError('the null consonant has no bare form')
        return BLOCK_START + row * ROW_LEN + BARE_COL
    return BLOCK_START + row * ROW_LEN + VOWELS.index(vowel)


def sign_codepoint(name):
    return BLOCK_START + SIGNS_ROW * ROW_LEN + SIGNS[name]


def all_signs():
    """Every encoded sign as (codepoint, glyph_name, label, kind, cons, vowel)."""
    out = []
    for cons in CONSONANTS:
        for v in VOWELS:
            out.append((codepoint(cons, v), f'shibo_{cons or "q"}{v}', (cons + v), 'syllable', cons, v))
        if cons:
            out.append((codepoint(cons, None), f'shibo_{cons}_bare', cons, 'bare', cons, None))
    for name in SIGNS:
        gname = {'n-hook': 'shibo_nhook', '.': 'shibo_stop', ',': 'shibo_comma',
                 '?': 'shibo_question', '!': 'shibo_exclam'}[name]
        out.append((sign_codepoint(name), gname, name, 'sign', None, None))
    return sorted(out)


# ------------------------------------------------------------------ geometry
# Every sign is written with a round brush whose width swells and tapers along each
# stroke: a light entry, full pressure in the middle, a long thin exit. Strokes are
# cubic Bezier curves, so the signs flow like handwriting.
BASE = 90.0          # baseline
BRUSH = 10.5         # full brush width


def arc(cx, cy, rx, ry, a0, a1, step=4.0):
    """Points along an ellipse arc; angles in degrees, y down (90 = bottom)."""
    n = max(2, int(abs(a1 - a0) / step) + 1)
    return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * k / (n - 1))),
             cy + ry * math.sin(math.radians(a0 + (a1 - a0) * k / (n - 1)))) for k in range(n)]


def bez(start, *segs, step=0.04):
    """A path of cubic Bezier segments: bez(p0, (c1, c2, p1), (c1, c2, p2), ...)."""
    pts, p0 = [start], start
    for c1, c2, p1 in segs:
        n = max(4, int(1 / step))
        for k in range(1, n + 1):
            t = k / n
            mt = 1 - t
            pts.append((mt**3 * p0[0] + 3 * mt**2 * t * c1[0] + 3 * mt * t**2 * c2[0] + t**3 * p1[0],
                        mt**3 * p0[1] + 3 * mt**2 * t * c1[1] + 3 * mt * t**2 * c2[1] + t**3 * p1[1]))
        p0 = p1
    return pts


# A sign is a list of strokes: ('b', points, width, entry, exit)
#   width  full brush width at the stroke's heaviest point
#   entry  share of the stroke spent pressing the brush down (0 = blunt start)
#   exit   share of the stroke spent lifting it (the thin tail)
# and ('d', x, y, r) for a dot.
def S(points, w=BRUSH, entry=0.15, exit=0.35):
    return ('b', points, w, entry, exit)


# --- the main stroke: a body that falls from the top, and the vowel's tail ---------
BODY_TOP = (58, 13)
BODY_END = (50, 64)
BODY = ((62, 32), (48, 48), BODY_END)

TAILS = {
    # a: a hook that turns back up to the left
    'a': [((51, 80), (46, 89), (34, 82))],
    # e: a quick turn back to the left, then the sweep
    'e': [((50, 72), (45, 76), (40, 71)), ((47, 80), (62, 90), (79, 85))],
    # i: the body stops plain, with one short tick beside it
    'i': [],
    # o: a round loop, crossing the stem, then a short exit
    'o': [((50, 80), (38, 88), (37, 79)), ((36, 68), (61, 68), (63, 80)), ((64, 86), (70, 88), (78, 84))],
    # u: a cup that curls up and back in on itself
    'u': [((47, 84), (70, 92), (75, 72)), ((77, 62), (70, 56), (64, 62))],
}


def main_stroke(vowel):
    if vowel == 'i':
        return [S(bez(BODY_TOP, BODY, ((51, 72), (50, 78), (48, 84))), entry=0.08, exit=0.4),
                S(bez((66, 62), ((69, 66), (72, 71), (74, 78))), 8.5, 0.05, 0.6)]
    return [S(bez(BODY_TOP, BODY, *TAILS[vowel]), entry=0.08, exit=0.28)]


def stub_stroke():
    """No vowel: a small closed ring where the body would be (the ring always means 'nothing')."""
    return [S(bez((58, 30), ((46, 30), (46, 48), (58, 48)), ((70, 48), (70, 30), (58, 30))), 7.0, 0.0, 0.0)]


# --- the consonant: a head stroke above the body ------------------------------------
# The head's shape is where the sound is made; one regular change is how it is made.
W_HEAD = 9.0

def labial(manner):              # lips: a small bowl
    if manner == 'nasal':        # the bowl closed into a loop
        return [S(bez((44, 20), ((42, 32), (24, 34), (24, 22)), ((24, 12), (40, 10), (46, 20)), ((48, 24), (48, 26), (47, 28))), W_HEAD, 0.1, 0.2)]
    if manner == 'approx':       # a double bowl, a wavy lip
        return [S(bez((20, 18), ((20, 30), (32, 32), (34, 22)), ((36, 32), (46, 32), (47, 18))), W_HEAD, 0.15, 0.3)]
    bowl = [S(bez((24, 16), ((24, 32), (42, 34), (46, 18))), W_HEAD, 0.2, 0.35)]
    return bowl


def alveolar(manner):            # tongue tip: a short rising dash, like the tongue lifting
    if manner == 'nasal':        # the dash starts with a small loop
        return [S(bez((28, 34), ((18, 40), (12, 28), (22, 27)), ((29, 26), (35, 24), (41, 20))), W_HEAD, 0.1, 0.4)]
    if manner == 'approx':       # a wavy dash
        return [S(bez((16, 32), ((22, 22), (28, 34), (34, 27)), ((37, 22), (39, 22), (42, 19))), W_HEAD, 0.15, 0.4)]
    return [S(bez((16, 34), ((24, 30), (33, 26), (41, 20))), W_HEAD, 0.25, 0.45)]


def palatal(manner):             # tongue body: a curl like a raised tongue
    if manner == 'nasal':        # the curl closed into a loop
        return [S(bez((42, 14), ((26, 12), (22, 34), (36, 34)), ((46, 34), (48, 20), (38, 20))), W_HEAD, 0.1, 0.25)]
    if manner == 'approx':       # the curl with a flick out to the left
        return [S(bez((44, 12), ((28, 14), (26, 32), (40, 34)), ((34, 38), (24, 40), (18, 46))), W_HEAD, 0.1, 0.35)]
    return [S(bez((45, 12), ((28, 13), (25, 32), (42, 35))), W_HEAD, 0.15, 0.35)]


def velar(manner):               # back of the tongue: a sharp turn
    return [S(bez((44, 11), ((38, 16), (30, 21), (27, 24)), ((32, 28), (38, 32), (42, 37))), W_HEAD, 0.15, 0.35)]


def null_head():                 # no consonant: a small open ring, an empty mouth
    return [S(bez((38, 15), ((28, 13), (26, 27), (35, 28)), ((44, 29), (46, 17), (38, 15))), 6.0, 0.05, 0.05)]


# (head coordinates, before the head is scaled up by HEAD_SCALE)
FRIC_TICK = [S(bez((63, 28), ((64.2, 31), (65.4, 34), (66.6, 37))), 7.0, 0.05, 0.7)]   # breath: a tick beside the body
AFFR_TICK_T = [S(bez((30, 18), ((29.5, 25), (29, 31), (28.5, 38))), 6.5, 0.1, 0.6)]        # release: a tick across the head
AFFR_TICK_CH = [S(bez((36, 18), ((35, 26), (34, 33), (33, 40))), 6.5, 0.1, 0.6)]
VOICED = [S(bez((73, 9), ((75, 12), (76, 15), (77, 19))), 6.0, 0.1, 0.6),       # two marks at the top right
          S(bez((81, 7), ((83, 10), (84, 13), (85, 17))), 6.0, 0.1, 0.6)]

VOICED_OF = {'b': 'p', 'd': 't', 'g': 'k', 'v': 'f', 'z': 's', 'j': 'sh', 'dz': 'ts'}
HEAD = {
    'p': lambda: labial('stop'), 'f': lambda: labial('stop') + FRIC_TICK,
    'm': lambda: labial('nasal'), 'w': lambda: labial('approx'),
    't': lambda: alveolar('stop'), 's': lambda: alveolar('stop') + FRIC_TICK,
    'n': lambda: alveolar('nasal'), 'r': lambda: alveolar('approx'),
    'ts': lambda: alveolar('stop') + AFFR_TICK_T,
    'sh': lambda: palatal('stop') + FRIC_TICK, 'ny': lambda: palatal('nasal'),
    'y': lambda: palatal('approx'), 'ch': lambda: palatal('stop') + AFFR_TICK_CH,
    'k': lambda: velar('stop'), 'h': lambda: velar('stop') + FRIC_TICK,
    '': null_head,
}


HEAD_SCALE = 1.42

def head(cons):
    base = VOICED_OF.get(cons, cons)
    h = transform(HEAD[base](), HEAD_SCALE, 32.0, 24.0, 32.0, 24.0)
    return h + (VOICED if cons in VOICED_OF else [])


def transform(prims, s, ox, oy, px=50.0, py=60.0):
    """Scale prims by s about (px, py), then move that point to (ox, oy)."""
    T = lambda x, y: (ox + (x - px) * s, oy + (y - py) * s)
    out = []
    for p in prims:
        if p[0] == 'b':
            out.append(('b', [T(x, y) for x, y in p[1]], p[2] * s, p[3], p[4]))
        else:
            out.append(('d', *T(p[1], p[2]), p[3] * s))
    return out


BARE_SCALE = 0.6
X_STRETCH = 1.22     # kana-like signs are about as wide as they are tall


def stretch(prims, sx, cx=52.0):
    out = []
    for p in prims:
        if p[0] == 'b':
            out.append(('b', [(cx + (x - cx) * sx, y) for x, y in p[1]], p[2], p[3], p[4]))
        else:
            out.append(('d', cx + (p[1] - cx) * sx, p[2], p[3]))
    return out


def sign_prims(kind, cons=None, vowel=None, name=None):
    """Brush strokes of one encoded sign, plus its advance width (box units)."""
    if kind == 'syllable':
        return stretch(head(cons) + main_stroke(vowel), X_STRETCH), 100.0
    if kind == 'bare':   # head and stem alone, small, standing on the baseline
        return transform(head(cons) + stub_stroke(), BARE_SCALE, 34.0, BASE - 2, 50.0, 48.0), 62.0
    if name == 'n-hook':  # a falling stroke that ends in a small closed curl, low on the line
        return [S(bez((24, 56), ((22, 70), (20, 84), (30, 86)), ((40, 88), (40, 76), (31, 78))), 7.5, 0.1, 0.3)], 48.0
    if name == '.':
        return [S(bez((24, 76), ((15, 76), (15, 90), (24, 90)), ((33, 90), (33, 76), (24, 76))), 5.0, 0.0, 0.0)], 46.0
    if name == ',':
        return [S(bez((18, 76), ((21, 80), (24, 85), (27, 91))), 7.5, 0.05, 0.6)], 40.0
    if name == '?':   # the stop with a hook above it
        return [S(bez((24, 78), ((16, 78), (16, 90), (24, 90)), ((32, 90), (32, 78), (24, 78))), 5.0, 0.0, 0.0),
                S(bez((16, 50), ((22, 38), (38, 44), (30, 56)), ((27, 60), (25, 64), (25, 69))), 6.5, 0.15, 0.5)], 48.0
    if name == '!':   # a falling teardrop over a dot
        return [S(bez((25, 44), ((25, 56), (25, 64), (25, 74))), 8.0, 0.05, 0.85), ('d', 25, 85, 4.2)], 42.0
    raise KeyError((kind, cons, vowel, name))


def _brush(points, w, entry, exit):
    line = LineString(points)
    L = line.length
    n = max(3, int(L / 0.9) + 1)
    pts = [line.interpolate(L * k / (n - 1)) for k in range(n)]
    circles = []
    for k, p in enumerate(pts):
        t = k / (n - 1)
        a = 1.0 if entry <= 0 else min(1.0, t / entry) ** 0.5
        b = 1.0 if exit <= 0 else min(1.0, (1 - t) / exit) ** 0.75
        r = (w / 2) * (0.3 + 0.7 * a * b)
        circles.append(Point(p.x, p.y).buffer(r, quad_segs=8))
    return unary_union([circles[k].union(circles[k + 1]).convex_hull for k in range(len(circles) - 1)])


def prims_to_shape(prims):
    parts = []
    for p in prims:
        if p[0] == 'b':
            parts.append(_brush(p[1], p[2], p[3], p[4]))
        elif p[0] == 'd':
            parts.append(Point(p[1], p[2]).buffer(p[3], quad_segs=16))
    return unary_union(parts).buffer(0)


def sign_shape(kind, cons=None, vowel=None, name=None):
    prims, adv = sign_prims(kind, cons, vowel, name)
    return prims_to_shape(prims), adv


def shape_to_svg_path(shape, ox=0.0, oy=0.0, scale=1.0):
    """SVG path data (fill-rule evenodd) for a shapely (Multi)Polygon."""
    polys = getattr(shape, 'geoms', [shape])
    d = []
    for poly in polys:
        for ring in [poly.exterior, *poly.interiors]:
            pts = list(ring.coords)[:-1]
            d.append('M' + ' L'.join(f'{ox + x*scale:.1f},{oy + y*scale:.1f}' for x, y in pts) + 'Z')
    return ''.join(d)


# ------------------------------------------------------------ spelling rules
import re

GEMI = {'kk': 'k', 'gg': 'g', 'ss': 's', 'zz': 'z', 'tt': 't', 'dd': 'd', 'pp': 'p', 'bb': 'b',
        'mm': 'm', 'ff': 'f', 'vv': 'v', 'hh': 'h', 'ww': 'w', 'rr': 'r', 'yy': 'y',
        'tts': 'ts', 'ddz': 'dz', 'ssh': 'sh', 'tch': 'ch', 'nny': 'ny'}
_CONS_LONGEST = sorted((c for c in CONSONANTS if c), key=len, reverse=True)


class RingaSpellingError(ValueError):
    pass


def syllabify(word):
    """Split one romanized word into units:
         (cons, vowel, coda)  a syllable; coda is '' or 'n'
         (cons, None, '')     a bare consonant mora (final coda or held geminate)
    Raises RingaSpellingError on anything Ringa's phonology does not allow."""
    w = word.lower()
    if not re.fullmatch(r"[a-z']+", w):
        raise RingaSpellingError(f'{word!r}: only the letters of the Ringa alphabet are allowed')
    out, i = [], 0
    while i < len(w):
        hit = next((g for g in sorted(GEMI, key=len, reverse=True)
                    if w.startswith(g, i) and i + len(g) < len(w) and w[i + len(g)] in VOWELS), None)
        if hit:
            bare = GEMI[hit]
            out.append((bare, None, ''))
            i += len(hit) - len(bare)
            continue
        c = next((c for c in _CONS_LONGEST if w.startswith(c, i)), '')
        if not c and w[i] not in VOWELS:
            raise RingaSpellingError(f'{word!r}: {w[i]!r} is not a Ringa letter')
        j = i + len(c)
        if j == len(w) and c:
            out.append((c, None, ''))
            break
        if j >= len(w) or w[j] not in VOWELS:
            raise RingaSpellingError(f'{word!r}: consonant {c!r} must be followed by a vowel '
                                     f'(clusters are not allowed) at "{w[i:]}"')
        v = w[j]
        i = j + 1
        n = ''
        if i < len(w) and w[i] == 'n':
            nxt = w[i + 1] if i + 1 < len(w) else ''
            if nxt == "'":
                n, i = 'n', i + 2
            elif nxt == '' or (nxt not in VOWELS and nxt != 'y' and nxt != 'n'):
                n, i = 'n', i + 1
            elif nxt == 'n' and not (i + 2 < len(w) and w[i + 2] in VOWELS + 'y'):
                raise RingaSpellingError(f'{word!r}: "nn" must be followed by a vowel')
            elif nxt == 'n':
                n, i = 'n', i + 1
        out.append((c, v, n))
    return out


def to_shibo(text, spaces=True):
    """Convert romanized Ringa to Shibo Private Use Area text.
    Letters become syllable signs, . , ? ! become Shibo punctuation, and spaces are
    kept (Shibo needs no word spaces; pass spaces=False to drop them)."""
    out = []
    for tok in re.findall(r"[A-Za-z']+|[.,?!]|\s+|.", text):
        if tok[0].isalpha() or tok[0] == "'":
            for c, v, n in syllabify(tok):
                out.append(chr(codepoint(c, v)))
                if n:
                    out.append(chr(sign_codepoint('n-hook')))
        elif tok in SIGNS:
            out.append(chr(sign_codepoint(tok)))
        elif tok.isspace():
            if spaces:
                out.append(' ' if '\n' not in tok else '\n')
        else:
            raise RingaSpellingError(f'{tok!r} is not part of Ringa writing')
    return ''.join(out)


def from_shibo(text):
    """Convert Shibo Private Use Area text back to romanized Ringa."""
    table = {}
    for cp, _, label, kind, cons, v in all_signs():
        table[cp] = (kind, cons, v, label)
    out = []
    chars = list(text)
    for k, ch in enumerate(chars):
        info = table.get(ord(ch))
        if info is None:
            out.append(ch)
            continue
        kind, cons, v, label = info
        nxt = table.get(ord(chars[k + 1])) if k + 1 < len(chars) else None
        if kind == 'syllable':
            out.append(cons + v)
        elif kind == 'bare':
            # a geminate doubles only the first letter of a digraph (tts, ssh, tch, nny, ddz)
            same = nxt and nxt[0] == 'syllable' and nxt[1] == cons
            out.append(cons[0] if same else cons)
        elif label == 'n-hook':
            # write n' when the next syllable starts with a vowel or y, or n-n would misread
            starts = nxt[1] if nxt and nxt[0] == 'syllable' else None
            out.append("n'" if starts in ('', 'y', 'ny') else 'n')
        else:
            out.append(label)
    return ''.join(out)


def to_letters(text):
    """Convert romanized Ringa to Shibo LETTER code points (U+EEC0-U+EEDA).
    The text keeps its spelling letter for letter; a font with the Shibo ligatures
    draws it as syllable signs. Punctuation becomes the Shibo signs, spaces stay."""
    out = []
    for tok in re.findall(r"[A-Za-z']+|[.,?!]|\s+|.", text):
        if tok[0].isalpha() or tok[0] == "'":
            syllabify(tok)  # refuse anything the spelling rules refuse
            out.extend(chr(letter_codepoint(ch)) for ch in tok)
        elif tok in SIGNS:
            out.append(chr(sign_codepoint(tok)))
        elif tok.isspace():
            out.append(tok)
        else:
            raise RingaSpellingError(f'{tok!r} is not part of Ringa writing')
    return ''.join(out)


def from_letters(text):
    """Shibo LETTER code points back to romanized Ringa (other characters pass through)."""
    back = {sign_codepoint(k): k for k in SIGNS if k != 'n-hook'}
    out = []
    for ch in text:
        c = ord(ch)
        if c == SEPARATOR:
            out.append("'")
        elif LETTERS_START <= c < SEPARATOR:
            out.append(chr(ord('a') + c - LETTERS_START))
        else:
            out.append(back.get(c, ch))
    return ''.join(out)
