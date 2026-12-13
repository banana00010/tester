# PLAN.md — Building the Conlang "Ringa" (v2)

This is the working plan for constructing a fully documented constructed language.
The plan is the spec; the other files are the product.

## 0. v2 RETWORK — "Japanese-inspired, not Japanese with inspiration"

The v1 build ("Kotama") failed a core design test: its vocabulary was
relexified Japanese (*taberu, nomu, neko, sensei, genki, aru, ichi-ni-san*)
and its particles were Japanese's own (*ga, o, wa, no, ni, ne, desu*).
It read as "Japanese with a coat of paint."

**The v2 principle:** Japanese is the *phonological and architectural*
inspiration only. What we borrow from Japanese is the machine — the
mora grid, CV rhythm, the loanword adaptation filters (no /l/, clusters
broken up, words truncated to a few morae). What we do NOT borrow is
Japanese words.

| Layer | v1 (wrong) | v2 (right) |
|---|---|---|
| Vocabulary | Japanese roots + a few loans | International roots (aqua, lingua, cane, edibile, petite, sol, luna...) pushed through a Japanese-style adaptation machine |
| Particles | ga o wa no ni ka mo to ne | su obu tema de na bi kue anka e ya (coined, internationally mnemonizable; *ka, na, to* were dropped on 2026-11-30 because they are Japanese particles; *na* came back on 2026-12-13 as "to, toward" from Slavic *na* and Dutch *naar*, because Blue judges words by etymology, not by whether they look Japanese) |
| Prefixes | ta- (Japanese past -ta!) | zo- (past), zi- (future), nyu- (negation), ju- (plural): invented, see item 18 (the first v2 set pa- fu- ne- mu- read as clipped English) |
| Numerals | ichi ni san... | un du tiri fia fifu se sete oto nove deka (shared Indo-European; four and five Germanic) |
| Copula/existential | aru/iru/desu (Japanese) | esuta (one verb — simpler than Japanese!) |
| Name | Kotama (koto+tama, Japanese) | Ringa (lingua → ringa) |
| Kept | nursery universals (mama papa, plus opa oma — universal, not specifically Japanese), international travel words (takusi kafe choko piza banana wifi), the no-gaps grid, OSV, prefix grammar |

The Japanese ear-feel survives everywhere: every v2 word still ends in a
vowel or -n, has 1–4 morae, uses the same familiar syllable shapes
(kato, riva, runa, hausu, gurashi, muzika). It *sounds* like
Japanese. It just isn't.

---

## 1. Design Brief (from the request)

| Requirement | Decision |
|---|---|
| Sound system based on Japanese | Japanese-style 5-vowel system, mora-timed rhythm, syllabary logic, romaji-like orthography |
| Simpler grammar than Japanese | No conjugation classes, no verb inflection for person/agreement, no keigo (politeness registers), no clause-final particle stacking rules beyond a fixed small set |
| Vocabulary from internationally understood words | Nursery words (mama/papa), widespread travel words (takusi/taxi, hotere/hotel, kafe/coffee), animal names chosen for maximum cross-language overlap (kato ← cat/gato/Katze), Romance numerals (un du tiri…) |
| "Stupidly simple to learn, stupidly detailed" | Tiny closed grammar (10 particles; prefixes pa- / ∅ / fu- for tense, ne- for negation, mu- for plural), but exhaustively documented: full phoneme table with zero gaps, a no-allophony rule for every consonant, full orthography, 1,001-word lexicon (357 core), a native script (Shibo) |
| Word order: OSV | Object–Subject–Verb as the basic order |
| Preposed adpositions | All adpositions are prepositions, none postpositions |
| Prefix tense | Verbs take tense prefixes, never suffixes |
| Prefix plurality | Nouns take a plural prefix, never suffixes |
| Adjectives after nouns | Head-initial NP: NOUN + ADJ |
| Particles | Grammatical particles carry case/topic/coordination: a Japanese-style *system*, but every particle is coined from international material (su, obu, tema, de, na, bi, kue, anka, e, ya), none is a Japanese particle |
| Full alphabet, no missing entries | The syllable table is completely filled: every consonant combines with every vowel; no Japanese-style holes (\*ti, \*tu, \*si, \*di, \*du, \*hu, \*wi, \*we, etc.); every consonant also has a bare (vowelless) mora |

## 2. Language Identity

- **Name:** Ringa (from *lingua* "tongue, language", run through the l→r loan filter: *lingua → ringa*). The name is itself a demonstration of the Japanese-style adaptation machine.
- **Former name:** Kotama (v1, superseded; see §0). It was built from Japanese *koto* + *tama*, which is exactly the kind of borrowing v2 forbids.
- **Aesthetic target:** a language that *sounds* like Japanese to an untrained ear (mora rhythm, CV shapes, no /l/) but contains zero Japanese words, and is analytically closer to a creole or an IAL (international auxiliary language).
- **Script:** Shibo (*skribo → shibo*), a native featural syllabary (06-script.md).
- **Self-description:** ⚠️ *Guess / to do:* v1 had a slogan sentence; v2 has none yet. The lexicon currently has no word for "language" or "word" (other than the name *ringa* itself), so a slogan needs those coined first.

## 3. Deliverables (file map)

1. **PLAN.md** (this file) — spec, milestones, research log.
2. **01-phonology.md** — full consonant/vowel inventory, the complete no-gaps syllabary (the "filled grid"), allophony, prosody, romanization rules, forbidden sequences, phonotactics.
3. **02-grammar.md** — word order, particles (full table), tense prefixes, plural prefix, noun phrases, adjective system, pronouns, questions, negation, numbers, comparison, clause combining.
4. **03-lexicon.md** — ~350+ entry core dictionary, organized by semantic domain, each entry with pronunciation, part of speech, and etymology (which international word it descends from).
5. **04-lessons.md** — a 10-lesson graded course with exercises (and answer key), so "stupidly simple to learn" is demonstrably true.
6. **05-reference.md** — quick-reference cheat sheet: one-page grammar card, the full syllable grid, the 40 "power words" that cover most conversation.
7. **06-script.md** — Shibo, the native featural syllabary (v2, cursive brush strokes): 4 heads × 4 manner changes + voicing marks, 5 stem endings, coda hook, bare-consonant forms; encoded at U+EE00–U+EEFF with a font in font/.
8. **tools/shibo.py**, **tools/build_shibo_font.py**, **tools/generate_shibo.py** and **tools/render_shibo_text.py** — the sign geometry and code points, the font build, the code chart, and the romanization ↔ Shibo converter.
9. **README.md** — overview and file map.

## 4. Research Phase

Before writing 01–05, research and confirm (all done; findings in §7):

- [x] Japanese phonology: exact inventory, the gaps in the gojūon table, allophony (devoicing of i/u, g → ŋ, etc.) so we can *consciously* not reproduce the gaps while keeping the sound feel.
- [x] OSV word order: attested natural languages (Hixkaryana, Warao, Urarina), particle behavior in them, to keep OSV natural rather than arbitrary.
- [x] Nursery universals: "mama/papa" hypothesis (Jakobson), cross-language baby words.
- [x] International vocabulary sources: the most widely recognizable word shapes (taxi, hotel, coffee, chocolate, banana, bus, sofa, doctor...), plus how Japanese adapts loans (the *process* we copy, not its results).
- [x] Preposed vs postposed adpositions cross-linguistically (Greenberg correlations) — we break correlations deliberately (OSV with prepositions is rare; document the choice).
- [x] Minimal-core-vocabulary priors: Swadesh list, Toki Pona's 120–137 words, Basic English 850, to design the "stupidly simple" closed core.

## 5. Design Locks (non-negotiable decisions)

- **No Japanese words.** Japanese supplies the sound system and the loan-adaptation machine only. Roots come from international (mostly Latin/Romance) words, nursery universals, and global travel words. Grammar words are coined, never Japanese particles.
- **Phonemes:** 5 vowels /a e i o u/; 22 consonants (p b t d k g f v s z sh j h m n ny w r y ts dz ch), chosen so every consonant × vowel cell is pronounceable and distinct. **No /l/** (the loan filter: l → r).
- **Syllabary completeness:** 22 × 5 = 110 CV syllables + 5 bare vowels = 115 syllables, with no gaps. If a consonant can't fill a full row (like Japanese ふ/fu or つ/tsu), it does not enter the language at all.
- **Bare consonant morae:** every consonant also has a bare mora (word-final unreleased coda, or the first half of a geminate), giving 137 signs in all. The core lexicon still keeps to words ending in a vowel or -n; other bare codas live in loans, emphasis forms and interjections.
- **One consonant, one pronunciation.** No allophony, apart from automatic place assimilation of final -n.
- **No pitch accent, no tone, no vowel devoicing.**
- **Word order:** OSV, made robust by particles.
- **Prefixes:** tense zo- (past), ∅ (present/habitual), zi- (future); negation nyu-, always before tense (NEG-TENSE-VERB); plural ju-. Invented from the z/j/ny rows, which no root starts with. No aspect paradigms, no case affixes: case is 100% particles.
- **Particles:** closed set of 10 (su obu tema de na bi kue anka e ya), each with exactly one function, at most one per noun. None are omissible in writing; casual speech may drop `su` and `obu` only, keeping OSV with the verb last (02-grammar §1.5). Order is otherwise free while particles mark the roles (§1.2).
- **Existence/copula:** one verb, *esuta*.
- **Adjectives:** follow the noun; an open class (the 60-root cap from the first draft was dropped on 2026-12-13; Blue never set it); ADJ + *verude* "become".
- **Numerals:** shared Indo-European shapes (un du tiri fia fifu se sete oto nove deka; sento 100, kiro 1000), placed before the noun.
- **Politeness:** no registers. One speech level, plus the optional softener *po*.
- **Every core word is ≤ 4 morae.** Ideal word: 2 morae.

## 6. Milestones

**v2 (current):**

9. ✅ v2 rework: all Japanese roots, particles, prefixes, numerals replaced with coined/international forms; language renamed Ringa.
10. ✅ Shibo script: 06-script.md (featural syllabary), tools/generate_shibo.py (115-glyph chart, PNG+SVG, visually verified; later 137, see 11), tools/render_shibo_text.py (renders arbitrary sentences).
11. ✅ Bare consonant morae (01-phonology §4a): all 22 consonants get a bare mora — final codas (unreleased) + geminates (bare mora + homorganic syllable, Hepburn romanization). Shibo writes them as small plain frames; chart extended to 137 glyphs.
12. ✅ Pronoun fix (found by the script renderer crashing on the letter l): elo/ela/elu violated the no-/l/ filter — recast as ero/era/eru (muero/muera/mueru). Singular-they was **eru**. (Later replaced by ono/ona/onu; see item 15.)
13. ✅ Consistency pass: every example in every file uses v2 vocabulary; welded prefix forms mechanically verified (paeda, paveda, nedoma, needa, nepabiba, nefuvena); no draft artifacts remain.
14. ✅ PLAN.md brought up to date with v2 (§2 identity, §5 locks, §7 research log no longer describe Kotama).
15. ✅ Loose ends found while updating this plan (all fixed by item 16):
    - 01-phonology, 04-lessons, 05-reference, 06-script and README still say "15 consonants" and "75 / 80 syllables", but the grid lists 22 consonants (22 × 5 + 5 = 115 syllables, matching the Shibo chart; + 22 bare morae = 137, not the "102" in 01-phonology §3).
    - 01-phonology §4 still says *n* is the only consonant that can close a syllable and that there are no geminates; §4a (bare morae) overrides it.
    - 01-phonology §5 still uses *ko-ta-ma* and *kon-ni-chi* as rhythm examples; §6 has *tooke* "thousand" (from *to* "ten") but the numerals are *kiro* 1000 and *deka* 10; §7.4 refers to prefix *ta-*.
    - README.md still says 115 glyphs; the chart is now 137.
    - "the cat's name" was *namae de kato* in 02-grammar but *noma de kato* in 03-lexicon (and *namae* is the Japanese word for "name"). Fixed in item 15.

16. ✅ Audit fixes (2026-11-30, from a full audit of the GLM-generated v2):
    - Japanese words and particles removed: *ocha, namae, mori* "forest", *yoru, ereki*, particles *ka → kue*, *na → vero*, *to → tema*; *ero/era/eru* (ero is slang in Japanese) → *ono/ona/onu*; *busu* (an insult in Japanese) → *otobu*.
    - 52 dictionary words that broke the phonology (/l/, clusters, letter x, consonant endings) re-coined, e.g. *pala → parora*, *tri → tiri*, *porta → poruta*, *dixa → dika*.
    - Gender: neutral by default. Family words get o/a/u sets (*emano/emana/emanu*, *fiyo/fiya/fiyu*, *nono/nona/nonu*, *tiyo/tiya/tiyu*, *paren*); one word for partner (*amadu*); no gendered job titles.
    - Every example sentence now uses dictionary words (*apo* not *apa* for apple, *pisu, cha, noma*); broken sentences fixed.
    - Rarely recognized clippings lengthened: *so → soru*, *fo → fogo*, *ote → hotere*, *abo → arubo*, *uso → uruso*, *nura → deveni*.
    - Tools: chart shows all 22 bare morae and all 4 punctuation marks, SVG matches the PNG, output goes to ringa/; the text renderer rejects illegal input instead of inventing vowels, reads *ny* correctly, and draws ? and !. New `tools/check_ringa.py` enforces all of the above.
17. ✅ Shibo v2 (2026-11-30): the GLM-drawn script was replaced by a new design (06-script.md). A first geometric version was rejected by Blue as runic; the shipped version is a cursive brush script meant to pass for Japanese handwriting while matching no real kana (checked by script against all hiragana and katakana). Head = consonant (bowl, dash, curl, angle by place; tick beside, loop, wave, tick across by manner; two marks = voiced), falling stem = vowel (hook, zig, tick, loop, curl), ring = nothing. Encoded in the Private Use Area at U+EE00–U+EEFF (code point = EE00 + 8 × row + column; free in both CSUR and UCSUR), with a TrueType/WOFF2 font, a live specimen page and a romanization ↔ Shibo converter.
18. ✅ Vocabulary rebalance (2026-12-01, Blue): the lexicon leaned Romance/Spanish. About 160 of 357 entries were swapped for roots that English, German, Dutch and Scandinavian share, with Slavic roots where they reach further (*vata* water, *hausu* house, *buku* book, *gudo* good, *komen* come, *oko* eye). Rule: keep a word only if speakers of more than one language family would recognize it (so *takusi, radio, nashon, muzika, gurashi* stay). Question words became a w-/h- set (*hu, wato, wea, wen, wai, hau*); *ke* split into *wato* what, *dato* that (relative) and *dan* than; *si* split into *ya* yes and *ifu* if; *vero* became the tag *ya*. Blue rejected the clipped-English prefixes (pa- fu- ne- mu-) and also Germanic and Slavic replacements as not universal, and chose invented prefixes from the empty z/j/ny rows: **zo-** past, **zi-** future (back vowel = behind, front vowel = ahead), **nyu-** not, **ju-** plural.
19. ✅ Function words re-rooted (2026-12-09, Blue): *ifu* (if) was English only, so it became **aga** (Hindi/Urdu/Persian *agar*, Turkish *eğer*: Indo-Iranian and Turkic, with no Japanese or Romance lean). *wai* (why) became **wa** (from Dutch *waarom* / German *warum*). *wato*, *dato* and *dan* stay: they are Dutch/Afrikaans *wat, dat, dan*, with German *was, das, denn*.
20. ✅ Etymology audit (2026-12-13, Blue): every core entry checked against real words in real languages. 40 words that were English-only, mistranslated, or broke the prefix rows were replaced (*hu* → *wi* who, *hau* → *hu* how, *wea* → *wara* where, particle *go* → *na* to, *pusu* → *mera* more, *bado* → *maru* bad, *tumoro* → *imogen* tomorrow, *jusu* → *sapu* juice, …); *izi* "easy" merged into *reti* "light, easy". All §8 adjectives now carry etymologies. Rule: a word is judged by etymology only, never by whether it looks Japanese.
21. ✅ Dictionary expansion (2026-12-12, Blue): 357 → 1,001 words, every new entry with its etymology (lexicon Part 2, §13–§31). Gaps filled: *burefu* letter (mail), *rita* letter (alphabet), *shure* school, preposition **fon** "from", verbs used as nouns (*herupu* "help"), and descriptions now take the verb prefixes on their first word (*Kato su nyuguroto* "the cat is not big", *zoguroto* "was big"). New adjectives include *yungu, hogu, vare, harudo, vaiku, nate* (wet), *tife* (deep). The 60-adjective cap came from GLM's first draft, not from Blue, and was removed on 2026-12-13.
22. ✅ Data-first refactor (2026-12-13, Blue): the dictionary moved from Markdown to JSON (`data/lexicon/`, one file per section, JSON Schemas in `data/schema/`), with each etymology an object keyed by language code (`{"es": "castillo", "nl": "kasteel", "comment": "..."}`). Phonology, gender policy and language codes are data too. The docs in this folder became templates; `tools/build_docs.py` builds them into `docs/ringa/` (Markdown and HTML) and CI validates the schemas and runs every generator. Gender is now an explicit, checked policy (07-gender.md). *susa* "sweet" merged into *sote* (cute, sweet); *bonbon* = sweets.

**v1 (superseded — built as Kotama; the files were later rewritten for v2):**

1. ✅ PLAN.md written.
2. ✅ Research log filled in (section 7; all section 4 topics covered).
3. ✅ 01-phonology.md: inventory + complete syllable grid + orthography.
4. ✅ 02-grammar.md: particles + prefixes + syntax.
5. ✅ 03-lexicon.md: core vocabulary with etymologies.
6. ✅ 04-lessons.md: course with exercises + key + graduation text.
7. ✅ 05-reference.md: cheat sheet.
8. ✅ Consistency pass: draft artifacts removed; all example sentences use attested lexicon words and grid-legal forms.

## 7. Research Log

> Rewritten for v2. The sources are the same as v1's; the decisions drawn from them changed where v1 had taken Japanese words. Items marked ⚠️ are reconstructions or guesses, not confirmed findings.

### 7.1 Japanese phonology (Wikipedia: Japanese phonology)

Key findings that shape our design:

- 5 vowels /a e i o u/; mora timing; length is contrastive for both vowels and consonants.
- The **gaps in the gojūon table** are the thing we must NOT reproduce. Historically: /si/ → [ɕi] (shi), /ti/ → [tɕi] (chi), /tu/ → [tsu], /di/ /zi/ merged, /hu/ → [ɸu], and modern /wi/ /we/ are dead in native vocab. We resolve this by **making plain /s t d z h w/ rows complete**: si, ti, tu, di, zi, hu, wi, we all exist as distinct, stable syllables in Ringa, alongside shi, chi, tsu, ji as rows of their own. No palatalized conditioned allophony that "steals" a cell.
- The moraic nasal /N/ (ん) and geminate /Q/ (っ) are signature rhythm devices. v1 kept only final *n* and forbade geminates. **v2 generalizes both:** every consonant has a bare mora, usable word-finally or as the first half of a geminate (01-phonology §4a). Final *-n* still assimilates automatically ([m] before labials, [ŋ] before k/g).
- Japanese /h/ is [ç] before i and [ɸ] before u — the exact kind of allophonic chaos we avoid: **one consonant = one pronunciation across all vowels.**
- Pitch accent exists but we drop it: Ringa has **no phonemic tone or pitch accent**, and no high-vowel devoicing.
- **Loanword adaptation** is the part of Japanese we copy most closely: no /l/ (l → r), clusters broken with inserted vowels, long words truncated. Applied to international roots: *lingua → ringa*, *luna → runa*, *libro → ribo*, *gracias → gurashi*, *taxi → takusi*.

### 7.2 OSV word order (Wikipedia: OSV word order; Tomlin 1986)

- OSV is the rarest basic order: ~0% of a 1980s sample of ~1,000 languages; attested unmarked-OSV languages are mostly Amazonian (Xavante, Apurinã, Warao, Jamamadi, Nadëb) plus Mizo.
- Japanese/Korean produce OSV surface strings via **topic-fronting of the object** — this is the naturalness trick we use: Ringa's OSV is stable precisely because every noun phrase is case-marked by a particle (*obu* object, *su* subject, *tema* topic), so order is free for emphasis but the default template is O‑S‑V.
- Decision confirmed: OSV default. *Apo obu mi su eda.* — I eat an apple.

### 7.3 Mama/papa nursery universals (Wikipedia: Mama and papa; Jakobson)

- /m/ + /a/ ≈ "mother" is near-universal (nasal murmur while nursing — Jakobson); /p b/ + /a/ ≈ "father". Attested: mama/papa/baba/abba/amma/appa/ana/ata/tata.
- These are universal, not specifically Japanese, so they pass the v2 "no Japanese words" test.
- Decision: **mama** "mother", **papa** "father", **tata** "grandfather, old man" (Slavic/Turkic tata), **baba** "grandmother, old woman" (Slavic/Chinese baba), **nana** "maternal grandmother, granny" (Greek/Turkic nana). *Superseded:* *baba* is also a Japanese word, and on 2026-12-01 the informal pair became **opa / oma** (German, Dutch, Scandinavian).

### 7.4 Greenberg correlations & prepositions (Dryer, "The Greenbergian Word Order Correlations")

- OV languages strongly tend to be **postpositional**; prepositional-OV is a rare (but attested) mixed type. The brief demands OSV + prepositions: a typologically *marked* combination, found in only ~11 genera in Dryer's sample. We keep it deliberately and document the markedness (part of the conlang's character: it sounds familiar but is structurally unusual).
- Greenberg U2: preposition languages almost always have **genitive after the noun** ("N of X"). We follow it: possession is `possessed de possessor` (*de* from Romance *de/di* "of"), replacing v1's Japanese *no*.

### 7.5 International vocabulary (Duolingo blog, The Language Nerds, multiple)

Near-universal words confirmed across 20+ languages: **taxi**, **hotel**, **coffee**, **tea** (the cha/te split), **banana**, **ananas** (pineapple — everywhere except English!), **pizza**, **chocolate**, **bar**, **metro**, **telefon**, **OK**, **bye**, **mama/papa**, **kangaroo**, **kiwi**, **hippopotamus**, **dinosaur**, **balloon**, **university**.

Ringa forms (from 03-lexicon): *takusi* taxi, *hotere* hotel, *kafe* coffee, *cha* tea (the cha/chai side of the split; shared with Japanese, but international in origin), *banana*, *anana*, *piza*, *choko*, *terefon*, *wifi*.

- Animal names with wide overlap: **kato** "cat" (English cat, Spanish gato, Finnish kato), **hundo** "dog" (*Hund/hond/hund*, English *hound*; replaced *kanu* from Latin *canis* on 2026-12-01, which had replaced v1's Japanese *inu*), **panda**.
- **Numerals:** v1 adopted Japanese *ichi ni san…* wholesale. v2 replaces them with numerals whose shapes Germanic, Romance and Slavic share; four and five were switched to Germanic shapes on 2026-12-01:

| # | Ringa | # | Ringa |
|---|---|---|---|
| 1 | un | 6 | se |
| 2 | du | 7 | sete |
| 3 | tiri | 8 | oto |
| 4 | fia | 9 | nove |
| 5 | fifu | 10 | deka |
| 100 | sento | 1000 | kiro |

  Compounds are additive (11 *deka-un*, 20 *du-deka*); ordinals add *-esu* (*unesu* "first"). Full rules: 02-grammar §11.
- ⚠️ The v1 log also listed *kirin* (giraffe, via Japanese) and a placeholder *zeta*. Neither is a v2 word; the current lexicon is authoritative for animals.

### 7.6 Minimal-core priors

- Toki Pona (~120–137 words) proves a full conversational language can run on a tiny closed lexicon where each word covers a semantic span.
- Basic English (850 words) sets the "fully functional daily life" ceiling; Swadesh 100/207 sets the floor for core entries.
- Target: **~360 words**, i.e. ~3× Toki Pona — enough for genuine detail (terms for weather, emotions, technology, food) while still learnable in a weekend.
