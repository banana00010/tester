# 06 — Shibo: the Ringa Script

> **Shibo** (from *skribo* → **shibo**, Ringa's own word for "write") is Ringa's native writing system: a **featural syllabary** written in flowing brush strokes, with its own block of Unicode code points and its own font. At a glance it should pass for Japanese handwriting, yet no sign is a real kana. Learn **4 head shapes, 4 ways to change them, 1 voicing mark and 5 stem endings**, and you can read and write all 115 syllables and all 22 bare consonants.

![The Shibo code chart](shibo-chart.png)

*Version 2 (2026-11-30). This replaces the first Shibo design, which was redrawn from scratch: first as a geometric script, then, on review, as the cursive brush script described here.*

---

## 1. Design principles

1. **Looks like kana, is not kana.** Signs are written with a round brush that presses down and lifts off, so strokes swell and taper; they curve, hook and loop like hiragana. Every sign was checked by script against all hiragana and katakana, and the shapes that kana are built from (a bar crossing the top of the stem, a long falling sweep to the left) were taken out so that no sign reads as a real kana.
2. **One sign = one mora.** A syllable is one sign, a bare consonant is one small sign, final *-n* is one hook sign. Nothing fuses, nothing changes shape in context.
3. **Head and stem.** Every syllable sign is a small **head** at the upper left (the consonant) and a **stem** that falls from the top right and ends in one of five **endings** (the vowel).
4. **The shape is the sound.** The head's shape shows where the consonant is made, and one regular change shows how. Sounds that are related look related.
5. **The grid is the alphabet.** There are no gaps and no exceptions: every cell of the phonology grid (01-phonology.md §3) has a sign, and every sign is built by the rules below.

## 2. The consonant: four head shapes

The head is a picture of the place in the mouth where the sound is made.

| Place | Head | Picture | Stop |
|---|---|---|---|
| **Labial** (lips) | a small **bowl** | the lower lip | **p** |
| **Alveolar** (tongue tip) | a short rising **dash** | the tongue tip lifting | **t** |
| **Palatal** (tongue body) | a **curl**, like a backwards c | the tongue body arching | — (only the changes below) |
| **Velar** (back of tongue) | a sharp **angle** < | the back of the tongue meeting the soft palate | **k** |

The plain head is the **stop**. Palatal has no stop in Ringa, so the plain curl never appears alone; it always carries one of the changes below.

## 3. The consonant: four changes and the voicing mark

Each manner of articulation changes the head the same way for every shape:

| Manner | Change | Why | Signs |
|---|---|---|---|
| **Fricative** | a short **tick beside the top of the stem** | a puff of air | f, s, sh, h |
| **Nasal** | the head **closes into a loop** | the mouth is shut, the air goes round through the nose | m (bowl → loop), n (dash starts with a loop), ny (curl → loop) |
| **Approximant** | the head becomes a **wave** | the tongue or lips barely touch | w (double bowl), r (wavy dash), y (curl with a flick) |
| **Affricate** | a short **tick across the head** | a stop and its release in one | ts (dash + tick), ch (curl + tick) |
| **Voiced** | **two short marks** at the top right | voicing added to the voiceless sign | b d g v z j dz |

**Every voiced sound is its voiceless sign plus the two marks**, with no exceptions: p/b, t/d, k/g, f/v, s/z, sh/j, ts/dz. This is Japanese *dakuten*, made universal.

| | Labial (bowl) | Alveolar (dash) | Palatal (curl) | Velar (angle) |
|---|---|---|---|---|
| stop | p · b | t · d | | k · g |
| fricative (tick beside) | f · v | s · z | sh · j | h |
| nasal (loop) | m | n | ny | |
| approximant (wave) | w | r | y | |
| affricate (tick across) | | ts · dz | ch | |

## 4. The vowel: five stem endings

The stem falls from the top right of the sign. How it ends is the vowel.

| Vowel | Ending | Mnemonic |
|---|---|---|
| **a** | a **hook** turning back up to the left | the open, default ending |
| **e** | a quick **zig** to the left, then a long sweep out to the right | a turn and a glide |
| **i** | the stem stops plain, with a short **tick** low beside it | the small, tight vowel |
| **o** | a round **loop** that crosses the stem, then exits right | lips rounded into an O |
| **u** | a **curl** that swings right and back in over itself | lips pushed forward |

The fricative tick sits high, beside the top of the stem; the *i* tick sits low, beside its foot.

## 5. Nothing: the ring. Bare vowels, bare consonants, final -n

A small closed **ring** always means "nothing here".

- **Bare vowel** (a, e, i, o, u with no consonant): a ring in the head's place, then the stem and its ending. So *o* = ring + looped stem.
- **Bare consonant** (a consonant mora with no vowel, 01-phonology.md §4a): the head with a ring in place of the stem, written **small on the line**, like the small kana っ. *tak* = *ta* + small angle-and-ring; gemination writes itself: *takki* = *ta* + small *k* + *ki*.
- **Final -n**: its own **hook** sign, a short stroke that falls and closes into a small curl low on the line. It always follows the syllable it closes: *pan* = *pa* + hook.

## 6. Punctuation

| Mark | Shape | Use |
|---|---|---|
| full stop | a small ring on the line | `.` |
| comma | a short falling tick | `,` |
| question | a hooked stroke over a small ring | `?` |
| exclamation | a falling teardrop over a dot | `!` |
| word space | **optional**: particles already mark the words, so spaces are a style choice | |

## 7. Writing direction

- **Everyday:** left to right, lines top to bottom.
- **Vertical:** top to bottom, columns right to left, for signs and poetry. The signs are not rotated.

## 8. Shibo in Unicode

Shibo has a block in the Unicode **Private Use Area**, the range Unicode leaves for scripts it does not encode itself (Klingon and Tengwar live there too). The block is **U+EE00–U+EEFF**. The ConScript registries (CSUR and UCSUR), which coordinate invented scripts, use U+E000–U+EDFF and a few ranges near U+F8FF, so U+EE00 does not collide with any registered script.

The layout is arithmetic, like Hangul: **row = consonant, column = vowel**.

```
code point = U+EE00 + 8 × row + column

column  0  1  2  3  4  5          6–7
        a  e  i  o  u  bare mora  reserved

row  0 Ø (bare vowels)   8 v    16 ny
     1 p                 9 s    17 w
     2 b                10 z    18 r
     3 t                11 sh   19 y
     4 d                12 j    20 ts
     5 k                13 h    21 dz
     6 g                14 m    22 ch
     7 f                15 n    23 signs
```

Row 23 holds the signs: **U+EEB8** final-*n* hook, **U+EEB9** full stop, **U+EEBA** comma, **U+EEBB** question mark, **U+EEBC** exclamation mark.

Examples: *pa* = EE00 + 8×1 + 0 = **U+EE08**. *chu* = EE00 + 8×22 + 4 = **U+EEB4**. Bare *k* = EE00 + 8×5 + 5 = **U+EE2D**.

{{count:codepoints}} code points are used for signs ({{count:syllables}} syllables, {{count:bare}} bare consonants, the hook and 4 punctuation marks), U+EE00–U+EEBF.

### 8a. Shibo letters and ligatures

Shibo can also be written **letter by letter**, the way you type romanization, and the font joins the letters into signs with OpenType ligatures. The letters have their own code points, **U+EEC0–U+EEDA**, after the signs and never overlapping them:

```
letter code point = U+EEC0 + position in a–z     a = U+EEC0, k = U+EECA, z = U+EED9
U+EEDA = separator (the apostrophe of kan'a)     l, q, x (U+EECB, U+EED0, U+EED7) stay unassigned
```

So *kato* can be stored two ways, and both look the same in the Shibo font:

| Stored as | Code points | Good for |
|---|---|---|
| signs | U+EE28 U+EE1B (*ka*, *to*) | one character per sign; the canonical form |
| letters | U+EECA U+EEC0 U+EED3 U+EECE (*k a t o*) | typing with a keyboard layout; keeps the exact spelling |

The two never mix: **only letters are ligature input**. A sign is never part of a ligature, so a run of signs is always drawn exactly as encoded, whatever stands next to it (tested for every pair of signs).

**Shibo Latin** is the alternate font: the same ligatures on plain ASCII letters, so ordinary text such as *Kato su eda.* is shown in Shibo but stays Latin for copying, searching and spell-checking. Capitals look the same as small letters.

The ligature rules are exactly the converter's spelling rules (01-phonology.md §4a and §9), applied left to right, longest match first:

1. **Syllables.** A consonant (one letter or *sh ny ts dz ch*) plus a vowel is one sign: *k a* → *ka*, *t s u* → *tsu*. A vowel on its own is the bare vowel sign.
2. **Final -n.** An *n* that is not followed by a vowel or *y* is the hook: *pan*, *kanto*. Before *n* it is also the hook: *anna* = *a* + hook + *na*. An *n* that follows no syllable (*n* standing alone) is the bare *n* sign.
3. **The separator.** *n'* is always the hook, so *kan'a* = *ka* + hook + *a* and *kan'ya* = *ka* + hook + *ya* (without it, *kanya* = *ka* + *nya*). The apostrophe itself is not drawn.
4. **Bare consonants.** A consonant that starts no syllable is its small bare sign: *kk* in *takki*, a word-final *sh*. Doubled digraphs follow Hepburn: *tts*, *ssh*, *tch*, *ddz* before a vowel give the bare *ts*, *sh*, *ch*, *dz*.
5. **Punctuation and spaces.** `. , ? !` become the Shibo signs, spaces stay spaces, and in Shibo Latin a hyphen joins words without being drawn. A letter Ringa does not use (*c* on its own, *l*, *q*, *x*) shows as a small empty box.

The ligatures are registered as `rlig` (as well as `liga` and `calt`), so they cannot be switched off by letter-spacing or by turning off "common ligatures".

The rest of the block (U+EEDB–U+EEFF, and columns 6–7 of every row) is free for later additions, such as numerals.

Word spaces, line breaks and digits stay ordinary Unicode characters.

## 9. The font and the tools

| File | What it does |
|---|---|
| `font/Shibo-Regular.ttf` | The Shibo font. Install it like any font, then type or paste Shibo text. |
| `font/Shibo-Regular.woff2` | The same font for web pages (`@font-face`). |
| `font/ShiboLatin-Regular.ttf` / `.woff2` | The alternate font: type plain romanized Ringa and it is drawn as Shibo (§8a). |
| `font/Shibo-Sans.*`, `font/ShiboLatin-Sans.*` | The Sans style, in both versions. |
| `font/specimen.html` | Open in a browser: the chart, and a live box that turns romanized Ringa into Shibo as you type. |
| `tools/shibo.py` | The single source of truth: the drawing of every sign, the code point table and the spelling rules. |
| `tools/build_shibo_font.py` | Rebuilds all the fonts from `shibo.py` (`pip install fonttools shapely brotli`): Shibo, Shibo Latin, and the letter ligatures for both Sans fonts. |
| `tools/shibo_ligatures.py` | Writes the letter glyphs and the ligature rules of §8a into a font. |
| `tools/test_shibo_ligatures.py` | Shapes every dictionary word and example sentence with HarfBuzz in all four fonts and checks it against the converter (`pip install uharfbuzz`). |
| `tools/generate_shibo.py` | Redraws `shibo-chart.svg` / `.png`. |
| `tools/render_shibo_text.py` | Converts text: `"Pan obu kindu su eda!"` → Shibo text, `--codes` for code points, `--back` to romanize Shibo text, or give an output `.png` to draw it. |

The converter enforces the phonology: a word with an *l* or a consonant cluster is refused, not guessed at. Romanization rules it follows (01-phonology.md §4a and §9): geminates are spelled Hepburn-style (*takki*, *issha*, *mattsu*), and a syllable-final *n* before a vowel or *y* is written *n'* (*kan'ya*).

## 10. A sample, sign by sign

![Pan obu kindu su eda!](shibo-sample.png)

**Pan obu kindu su eda!** — "The child eats bread!"

| Sound | Sign | Built from |
|---|---|---|
| pa | U+EE08 | bowl (labial stop) + stem with hook (a) |
| -n | U+EEB8 | the -n hook |
| o | U+EE03 | ring (no consonant) + stem with loop (o) |
| bu | U+EE14 | bowl + two voicing marks + stem with curl (u) |
| ki | U+EE2A | angle (velar stop) + plain stem and low tick (i) |
| -n | U+EEB8 | the -n hook |
| du | U+EE24 | dash + voicing marks + stem with curl (u) |
| su | U+EE4C | dash + high tick (alveolar fricative) + stem with curl |
| e | U+EE01 | ring + stem with zig (e) |
| da | U+EE20 | dash + voicing marks + stem with hook |
| ! | U+EEBC | teardrop over a dot |

## 11. Learning load

| System | What to memorize |
|---|---|
| Japanese kana (with dakuten) | ~100 signs, irregular voicing, historical spellings |
| Hangul | ~24 letters + block-building rules |
| **Shibo** | **4 heads + 4 changes + voicing marks + 5 stem endings + the ring + the -n hook + 4 punctuation = 20 items**; every other sign is built from them |
