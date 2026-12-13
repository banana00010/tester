# Ringa — a language that sounds Japanese, works like a toy, and is documented like a lab

**Ringa** (from *lingua* → *ringa* — the l→r loan filter in action) is a constructed language that is **Japanese-inspired, not Japanese-borrowed**:

- **The machine is Japanese:** mora timing, a complete filled kana-style syllable grid, CV word shapes ending in vowels or -n, no /l/, clusters shattered with vowel inserts, 1–4 mora words. It *sounds* like Japanese.
- **The fuel is not:** the grammar words are coined from international material (*su* subject, *obu* object), the four prefixes (*zo-* past, *zi-* future, *nyu-* not, *ju-* plural) are invented so they lean on no language, and the vocabulary is international roots pushed through the Japanese-style filter, balanced across families — *water/Wasser → vata*, *luna → runa*, *book/Buch → buku*, *música → muzika*, *gracias → gurashi*, *Haus → hausu*, Slavic *oko → oko*. No word is taken from Japanese. A few international words also exist in Japanese because Japanese borrowed them too (*pan* "bread", *takusi* "taxi", *kamera* "camera"), and some words sound like an unrelated Japanese word by chance (*man* "man", *hara* "hair").
- **Far simpler than Japanese:** no conjugation, no politeness registers, no pitch accent, no keigo — about 30 grammar items total.
- **Borrows from the world:** nursery universals (*mama, papa, opa, oma*), travel words (*takusi, kafe, choko, piza, banana, wifi*), shared Indo-European numerals (*un du tiri fia fifu se sete oto nove deka*).
- **Gender-neutral by default:** one word for partner, neutral job titles, and a neutral form for every gendered family word and pronoun (*onu* they, *paren* parent, *burudu* sibling).
- **The world's rarest word order** — **O-S-V** — made robust by the particle system.
- **A complete alphabet with zero gaps:** every consonant × every vowel, filled row to column, **plus a bare moraic form of every consonant** (Japanese's ん/っ, generalized to all 22). Where Japanese lost *si, ti, tu, zi, di, hu, wi, we*, Ringa has every single cell — and every coda.

## File map

These files are **templates**: the prose is written by hand, and the `{{table:...}}`, `{{count:...}}` and `{{words}}` placeholders are filled from [`data/`](../data/) by `tools/build_docs.py`, which writes the finished pages to `docs/ringa/` (and the website). The dictionary itself has no template: it lives in [`data/lexicon/`](../data/lexicon/).

| File | Contents |
|---|---|
| [PLAN.md](PLAN.md) | Design brief, the v2 rework rationale, research log, decisions, milestones |
| [01-phonology.md](01-phonology.md) | Vowels, consonants, the complete 115-syllable grid, phonotactics, the l→r loan lens, orthography |
| [02-grammar.md](02-grammar.md) | OSV order, 10 coined particles, tense/negation/plural prefixes, adjectives, prepositions, clauses |
| [03-lexicon.md](03-lexicon.md) | {{words}}-word dictionary with etymologies, by semantic field (357-word core + the 2026-12 expansion). Generated from [`data/lexicon/`](../data/lexicon/) by `tools/build_docs.py`; read it on the website or build it locally |
| [04-lessons.md](04-lessons.md) | 10-lesson course with exercises + answer key + graduation text |
| [05-reference.md](05-reference.md) | One-page cheat sheet: grid, particles, prefixes, 40 power words, courtesy phrases |
| [06-script.md](06-script.md) | Shibo: the native featural syllabary in brush strokes — 4 heads, 4 changes, voicing marks, 5 stem endings; its Unicode block U+EE00–U+EEFF |
| [07-gender.md](07-gender.md) | What is gendered and what is not: the policy, every gender set, and how the checker enforces it |
| [font/](font/) | The Shibo font (`Shibo-Regular.ttf`, `.woff2`) and `specimen.html`, a live romanization → Shibo converter |
| `tools/shibo.py` | Single source of truth: every sign's drawing, its code point, and the spelling rules |
| `tools/build_shibo_font.py` | Builds the font from `shibo.py` |
| `tools/generate_shibo.py` | Draws the code chart of all 142 signs (`shibo-chart.svg` / `.png`) |
| `tools/render_shibo_text.py` | Converts romanized Ringa to Shibo text (Unicode) or a picture, and back |
| `tools/check_ringa.py` | Checks the whole dictionary and docs (phonology, etymology, gender, examples); `--candidate WORD ...` checks proposed new words |
| `tools/build_docs.py` | Builds these docs into `docs/ringa/` (Markdown and HTML), filling the `{{...}}` placeholders from `data/` |
| `tools/build_all.py` | Runs every check and generator, in the same order as CI |
| [`../prompts/ringa-word-suggester.md`](../prompts/ringa-word-suggester.md) | Agent prompt that suggests new Ringa words by the rules and checks them for clashes |
| [../docs/translator.html](../docs/translator.html) | English ↔ Ringa translator with word-by-word breakdown and Shibo output. Built on deploy by GitHub Actions (not kept in git); to preview locally run `python3 tools/build_translator.py`, test with `node tools/test_translator.js` |

## The script

Ringa is written in **Shibo** — a flowing, brush-written featural syllabary with its own Unicode block (U+EE00–U+EEFF, Private Use Area) and font. It is meant to pass for Japanese handwriting at a glance without containing a single real kana. Each sign is a small head (the consonant) and a falling stem whose ending is the vowel. The head's shape shows where the consonant is made (bowl = lips, dash = tongue tip, curl = palate, angle = back of the tongue), and one regular change shows how (tick beside = fricative, loop = nasal, wave = approximant, tick across = affricate, two marks = voiced).

![Shibo chart](shibo-chart.png)

## The language in five lines

1. **Grid:** every consonant (p b t d k g f v s z sh j h m n ny w r y ts dz ch) × every vowel (a e i o u) — 110 syllables + 5 bare vowels, no gaps, no allophony, no /l/.
2. **Order:** Object–Subject–Verb by default. *Apo obu mi su eda.* — "I eat an apple." Particles make other orders fine too (*Mi su apo obu eda*), and casual speech can drop them (*Apo mi eda*).
3. **Particles:** su (subj), obu (obj), tema (topic), de (of), na (to), bi (at/with), kue (?), anka (also), e (and), ya (right?).
4. **Prefixes:** zo- past, zi- future, nyu- not, ju- plural. Verbs never conjugate; nouns never decline.
5. **Adjuncts:** adjectives *after* nouns (*kato suvato* — black cat), prepositions *before* nouns (*in-hausu* — at home), numbers *before* nouns (*tiri kato* — three cats).

## What it takes to learn it

- Grammar: ~30 items (see 02-grammar.md §15).
- Sounds: 22 consonants + 5 vowels, one reading rule each, plus the loan filter (l→r).
- Core conversation: the top ~120 words.
- A motivated learner can hold simple conversations after a weekend; the 357-word core is a week of casual study (the full dictionary now has {{words}} words).
