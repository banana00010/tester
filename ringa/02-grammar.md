# 02 — Ringa Grammar (v2)

> Everything is a particle or a prefix. Nothing conjugates. Nothing declines. One speech level. 10 particles, 4 prefixes, 1 word order. Grammar words come from widely known international words; the four prefixes are invented on purpose so they lean on no language at all. None is Japanese.

---

## 0. The whole grammar on one line

> **(ju-NOUN) OBJ obu SBJ su [nyu-zo-/nyu-zi-]VERB.**
> Plural prefix on nouns; Object first, Subject second, Verb last; particles `su` (subject), `obu` (object), `tema` (topic), `de` (of); tense and negation are verb prefixes; adjectives follow nouns; prepositions precede their noun.

---

## 1. Word order

### 1.1 The template

```
OBJECT – SUBJECT – VERB
```

The object comes **first**:

- **Apo obu mi su eda.**
  apple OBJ I SBJ eat
  "I eat an apple." (lit. *An apple, I eat.*)

- **Vata obu kato su dirinka.**
  water OBJ cat SBJ drink
  "The cat drinks water."

OSV is the rarest basic order in natural languages (~0% of Tomlin's 1980s sample; attested mainly in Amazonia: Apurinã, Warao, Xavante). Ringa makes it work the way topic-prominent languages do: **every noun is tagged with a particle**, so a hearer never loses track of who does what.

### 1.2 Why OSV + particles is bulletproof

Because `obu`, `su`, `tema` label every noun, **any word order is grammatical**; OSV is the neutral default. Reordering is for emphasis only:

| Sentence | Nuance |
|---|---|
| Apo obu mi su eda. | neutral |
| Mi su apo obu eda. | "It is *I* who eats the apple" (subject focus) |
| Eda — mi su — apo obu. | dramatic, story-telling (verb focus) |

Rule of thumb for learners: **just say OSV and you can never be wrong.**

### 1.3 Intransitives

No object → the template shrinks to S-V:

- **Kato su doma.** — The cat sleeps.
- **Regen su fare.** — Rain falls (It's raining).

### 1.4 Existence: one verb, esta

No copula, no aru/iru-style split (Japanese needs two existence verbs; Ringa needs one):

- **Esuta** = exists / is (located): **In-hausu, kato su esuta.** — In the house, there's a cat.
- **Identity by juxtaposition:** **Dito su kato.** — This is a cat.
- **Quality by adjective:** **Kato su guroto.** — The cat is big. (Negate or put it in the past with the verb prefixes on the adjective: *Kato su nyuguroto.* "The cat is not big." See §5.1.)

---

## 2. Particles (the entire closed set)

Ten particles. Each has exactly one job. Every one is mnemonizable from an international word — none is a Japanese particle.

| Particle | From | Function | Example |
|---|---|---|---|
| **su** | *subject* | marks the doer/subject | *Mi su veda.* — I see. |
| **obu** | *object* | marks the patient/object | *Apo obu eda.* — Eat an apple. |
| **tema** | *theme/tema* | marks old/known information; replaces `su`/`obu` | *Apo tema...* — As for the apple... |
| **de** | *de/di/of* | "of": **possessed de possessor** | *noma de kato* — the cat's name (name of cat) |
| **go** | *go* | to, toward (goal of motion), at (goal-like location) | *hausu go va* — go to the house |
| **bi** | *by* | at (place of action), by means of | *foruka bi eda* — eat with a fork |
| **kue** | *question*, Spanish *¿qué?* | makes any statement a yes/no question | *Tu su va kue?* — You're going? |
| **anka** | *ankaŭ/also* | "also, too" | *mi anka* — me too |
| **e** | *y/e (and)* | connects nouns, "with"; chains verbs | *papa e mama* — dad and mom |
| **ya** | German/Dutch tag *..., ja?* | "right? / isn't it?" | *Gusuta po ya?* — Tasty, right? (polite) |

### 2.1 Particle position and stacking ban

- A particle comes **immediately after** its noun (after any adjective: §6).
- A noun carries **at most one** particle. Never `tema su`, `obu tema`, `go bi`.

### 2.2 to vs su vs obu — the only subtle part, made simple

- `su` = grammatical subject. `obu` = grammatical object. Both required in full sentences.
- `tema` = topicalizes a noun, and **replaces** its role particle:

> **Rule: use `tema` instead of `su`/`obu` when the noun is already known from context. The sentence still parses because position (O before S) tells you its role.**

- *Apo obu mi su eda.* — I eat an apple. (new info)
- *Apo tema mi su eda.* — As for that apple, I'll eat it. (the one we discussed)
- *Mi tema, kafe obu dirinka.* — As for me, (I) drink coffee.

Position + `tema` = topic. One particle per noun. Done.

---

## 3. Verbs — tense as prefixes

Verbs **never conjugate**. No person, no number, no politeness morphology, no aspect paradigms. Tense is a **prefix** on the bare verb (every Ringa verb ends in a vowel, so the prefix always meets a clean syllable boundary):

| Prefix | From | Meaning | Example |
|---|---|---|---|
| **zo-** | invented: back vowel *o* = behind | past | *zoveda* — saw |
| **(none)** | | present / habitual / near future | *veda* — see(s) |
| **zi-** | invented: front vowel *i* = ahead | future / intention | *ziveda* — will see |

- **Apo obu mi su zoeda.** — I ate an apple. (zo- + eda → zoeda; both vowels stay: *zo·eda* [zo.e.da])
- **Regen su zifare.** — It will rain.
- **Kafe obu tu su dirinka.** — You drink coffee.

Rules:

1. One tense per verb, chosen freely — no agreement with anything.
2. The negation prefix (§5) comes **before** the tense prefix, so prefix order is always **NEG-TENSE-VERB**: *nyu-zo-eda* → **nyuzoeda** "did not eat"; *nyu-zi-komen* → **nyuzikomen** "will not come". Prefixes are written joined and always segmentable because they are fixed short forms.
3. Imperative: bare verb + exclamation, or softener *po*: **Eda!** — Eat! **Eda po.** — Please eat.
4. Verbs double as "to be X" for qualities: **kato su roto** (the cat is red) uses the adjective directly (§1.4). "Become" is its own verb **verude** (from *werden/worden*), placed after the adjective: **guroto verude** — become big.

### 3.1 Serial verbs

Chain verbs at the end of the clause, joined by *e* or by juxtaposition (the final verb is the main one):

- **Kafe obu mi su dirinka e va.** — I drink coffee and go.
- **Want + verb / can + verb / must + verb:** the helper verbs precede the main verb bare: **mi su vori dirinka** — I want to drink; **mi su kan komen** — I can come; **mi su muse komen** — I must come.

Purpose chain: bare verb + **go** + motion verb: **Kafe obu dirinka go va.** — I go in order to drink coffee.

---

### 3.2 Verbs as nouns

Any verb can be used as a noun for its act or its result, with no change at all. It takes particles like any noun:

- **Herupu obu mi su furaga.** — I ask for help. (*herupu* "help" as a noun)
- **Ruhe obu mi su nida.** — I need a rest.
- **Anto obu onu su zogibu.** — They gave an answer.

A verb-noun never takes *zo-* or *zi-*; those prefixes always mark a verb.

## 4. Nouns — plurality as a prefix

- Singular is unmarked: *kato* — cat / a cat / the cat.
- **Plural prefix `ju-`** (invented, like the other prefixes; *j* is the sound in *vision*): *jukato* — cats.
- Use `ju-` only when number matters. Vagueness is fine: *kato su esuta* = "there's a cat / there are cats".
- `ju-` never appears on names, mass nouns (*vata* water), or abstracts (*ribu* love).
- Pronouns pluralize the same way: *mi* → **jumi** (we).

## 5. Negation

Prefix **nyu-** (invented) on the verb, before tense (§3):

- *veda* → **nyuveda** — not see
- *zoveda* → **nyuzoveda** — did not see
- *ziveda* → **nyuziveda** — will not see

No root begins with a syllable from the *z, j* or *ny* rows, so a prefix can never be mistaken for the start of a word: *nyunida* is always *nyu-nida* "not need".

**Why these prefixes?** The old set (*pa- fu- ne- mu-*) read as clipped English words (*past, future, no, multi*). The new set comes from no language. All four sit in the *z, j, ny* rows of the syllable grid, which no root uses, and the tense pair is sound-symbolic: back-vowel *zo-* points behind (past), front-vowel *zi-* points ahead (future).

**Rejecting a noun** ("not X but Y"): front the rejected noun with **aba** ("but") and follow with the corrected sentence:

- **Kafe aba — cha obu mi su dirinka.** — "Not coffee — tea I drink."

For "that's wrong/not so", use the verb **difera** (differ): **Dito su difera.** — "That's different / not so."

### 5.1 Negating and tensing a description

A sentence with no verb ("X su Y") describes or identifies its subject: **Kato su guroto.** "The cat is big." **Dito su kato.** "This is a cat." Such a sentence takes the same prefixes as a verb, in the same order (NEG-TENSE), on the **first word of the description**:

| Ringa | Meaning |
|---|---|
| **Kato su nyuguroto.** | The cat is not big. |
| **Kato su zoguroto.** | The cat was big. |
| **Kato su ziguroto.** | The cat will be big. |
| **Kato su nyuzoguroto.** | The cat was not big. |
| **Dito su nyukato.** | This is not a cat. |
| **Dito su nyupusu dure dan dato.** | This is not more expensive than that. |

The prefixes do this only in the description slot, at the end of the sentence. Before a noun, an adjective never takes a prefix: *kato guroto* is always "big cat". So *nyuguroto* at the end of a sentence can only mean "is not big". To say "a cat that is not big", use a relative clause (§13): **nyuguroto dato kato**.

*Verude* "become" still covers change: *guroto ziverude* "will become big" (a change), next to *ziguroto* "will be big" (a state).

## 6. Adjectives — after the noun

**NOUN + ADJ**, always.

- *kato suvato* — black cat (cat black)
- *hausu guroto* — a big house
- *vata heisu* — hot water

### 6.1 Rules

1. Adjectives never inflect. Invariable.
2. There are exactly **60 adjective roots** (see lexicon §8), and the class is now full. Anything else is a describing verb (§6.2), or ADJ + **verude** = become ADJ: *guroto verude* — become big.
3. Multiple adjectives: opinion → size → color → material (mnemonic **OSSCM**): *kato kuti suvato* — cute black cat.
4. Particles attach after the **last element of the NP**, i.e. after the adjective: **Fisu obu kato suvato su zoeda.** — The black cat ate the fish. (NP = *kato suvato*; the particle trails the adjective; the verb is *zo- + eda → zoeda*.)

### 6.2 Describing verbs

Since the adjective class is full (60 roots), newer qualities are **describing verbs** that mean "be X": *nate* be wet, *toroke* be dry, *tife* be deep, *susa* be sweet, *kuroku* be clever (lexicon Part 2, §25). They sit at the end of the sentence like any verb and take the same prefixes:

- **Kato su nate.** — The cat is wet.
- **Kato su nyuzonate.** — The cat was not wet.

Before a noun, use a relative clause: **nate dato kato** — the wet cat (the cat that is wet).

## 7. Prepositions (preposed adpositions)

Ringa has **prepositions**: they come *before* the noun phrase — a deliberate typological rebellion (OV languages are usually postpositional; we break the Greenberg correlation on purpose, per the design brief).

| Preposition | From | Meaning | Example |
|---|---|---|---|
| **in-** | *in* | at/in (locative prefix on the noun) | *in-hausu* — at home; *in-tokio* — in Tokyo |
| **poru** | *por/for* | for (benefit) | *poru tu* — for you |
| **kontora** | *contra* | against | *kontora vindo* — against the wind |
| **minu** | *minus* | without | *minu mone* — without money |
| **bifo** | *before/vor/voor* | before (time) | *bifo nota* — before night |
| **posu** | *post* | after | *posu nota* — after night |
| **supura** | *super* | above | *supura tabu* — above the table |
| **subu** | *sub* | under | *subu tabu* — under the table |
| **toran** | *trans* | through | *toran sutado* — through the city |
| **intera** | *inter* | between | *intera jumonta* — between the mountains |
| **fon** | *von / van / från / from* | from (place, time, source) | *fon sutado* — from the city |

Eleven internationally transparent prepositions (*fon* "from" was added on 2026-12-12), all **before** the noun, never after. A PP slots into the template **before the object**:

```
[PP] – OBJECT – SUBJECT – VERB
```

- **In-kafe tema, cha obu mi su dirinka.** — At the cafe, I drink tea.

## 8. Pronouns

| Person | Ringa | From |
|---|---|---|
| I / me | **mi** | *mi/moi/me* |
| you (sg) | **tu** | *tu/tú/ti* |
| they (one person, neutral; the default) | **onu** | Slavic *on/ona/ono*, with Ringa's neutral -u (see §8.1) |
| he | **ono** | Slavic *on* |
| she | **ona** | Slavic *ona* |
| it | **eto** | Russian *eto* "it, this" |
| we | **jumi** | ju- + mi |
| you (pl) | **jutu** | ju- + tu |
| they (pl) | **juonu** (neutral, default) / **juono** (all male) / **juona** (all female) | ju- + onu/ono/ona |

### 8.1 The gender vowel system: o / a / u

Third-person pronouns, and every family word that has gendered forms, are built on one stem with a gender vowel:

- **u** = neutral: *onu*, pl. *juonu*; *paren* parent, *burudu* sibling, *kindu* child, *gurandu* grandparent
- **o** = male: *ono*, pl. *juono*; *burudo* brother, *kindo* son, *gurando* grandfather
- **a** = female: *ona*, pl. *juona*; *buruda* sister, *kinda* daughter, *guranda* grandmother

**The neutral form is the default.** Use **-o** or **-a** only when gender is the point. *Onu* is Ringa's singular "they": a person whose gender is unknown, irrelevant, or none of the speaker's business. It costs the grammar nothing, since verbs never conjugate for person or number. Unlike English "they", the number is clear: bare *onu* = one person, *juonu* = several.

- **Onu su veda.** — They (one person) see.
- **Juonu su veda.** — They (several people) see.
- **Mi obu onu su zoveda.** — They saw me. (object *mi* first, subject *onu* second, as always)

Words that are not about family have only one form and no gender: *patonu* (partner, spouse), *mesutoro* (teacher), *dokuta* (doctor), *furen* (friend). There is no female form of any job title.

*Eto* (it) stays strictly inanimate. Using it of a person is dehumanizing, as in English.

Pronouns take particles exactly like nouns: *mi su* (I, subject), *mi obu* (me, object), *mi tema* (as for me).

## 9. Politeness

Exactly one politeness softener, used like salt: final **po** (from *por favor* / *please*).

- Blunt but correct: **Dito su takusi.** — This is a taxi.
- Polite: **Dito su takusi po.** — This is a taxi (polite).

No verb ever changes for politeness. That's the whole system.

## 10. Questions

- **Yes/no:** add **kue** at the end: **Tu su komen kue?** — You're coming?
- **Wh-words** sit where their answer would sit (OSV):
  - **hu** — who (from *who/wie*): *Hu su veda kue?* — Who sees?
  - **wea** — where (from *where/waar*): *Wea go va kue?* — Going where?
  - **wato** — what, which (from *what/wat*): *Wato obu eda kue?* — Eating what?
  - **wen** — when (from *when/wann*): *Wen zikomen kue?* — When will (you) come?
  - **wa** — why (from *waarom/warum*): *Wa nyuzikomen kue?* — Why won't (you) come?
  - **hau** — how (from *how/hoe*): *Hau maka kue?* — How is it done / what do we do?
- **Answers:** **ya** yes, **nei** no, **mi su nyukena** I don't know.

## 11. Numbers

From the numerals that Germanic, Romance and Slavic share (*two/duo/dva, three/tres/tri, six/sechs/shest, seven/sieben/sem, eight/acht/otto, nine/neun/nove*), with four and five from the Germanic side:

| # | Ringa | # | Ringa |
|---|---|---|---|
| 1 | un | 6 | se |
| 2 | du | 7 | sete |
| 3 | tiri | 8 | oto |
| 4 | fia | 9 | nove |
| 5 | fifu | 10 | deka |

- 100 = **sento** (cento), 1000 = **kiro** (kilo/chili-).
- Compounds are additive: 11 *deka-un*, 20 *du-deka*, 21 *du-deka-un*.
- Counting things: NUMBER + NOUN: *tiri kato* — three cats. Fixed rule: **quantifier before the noun, quality (adjective) after it**: *tiri kato suvato* — three black cats.
- Ordinal: N + **-esu**: *unesu* — first, *duesu* — second; "best/first" also **purima**.

## 12. Comparison

- More / than: **pusu ... dan** (*plus* ... *than/dan*): *Dito su pusu dure dan dato.* — This is more expensive than that. (*dito* = this, *dato* = that, *dure* = expensive)
- Most: **masima** (máximo): *masima dure* — most expensive.
- Same as: **samu**: *Dito su samu dato.* — This is the same as that.

## 13. Clause combining

| Relation | Pattern | Example |
|---|---|---|
| "and" (nouns) | **e** | *mama e papa* |
| "and" (clauses) | juxtapose sentences | *Mi su eda. Mi su dirinka.* — I eat and I drink. |
| "or" (nouns) | **o** between nouns | *cha o kafe* — tea or coffee |
| "but" | **aba** | *Aba mi su nyuzikomen.* — But I won't come. |
| "because" | clause + **kauza** (causa) | *Regen su fare kauza* — because it rains |
| "if" | clause + **aga** (*agar/eğer*) | *Tu su komen aga...* — if you come... |
| "when" | clause + **wen** | *doma wen* — when sleeping |
| relative clause | **[clause] dato NOUN**, clause before noun | *mi su veda dato peson* — the person whom I see |

The relative clause is the one structure where material precedes a noun besides quantifiers — it's a *clause*, and **dato** (the same word as "that", exactly as English *that* and Dutch *dat* do double duty) marks its attachment. The gap inside the clause is left empty, and the clause itself keeps OSV:

- **Gesuta fisu obu zoeda dato kato su pura.** — The cat that ate the fish yesterday is crying. (*gesuta* = yesterday, *pura* = cry)

## 14. Topic-comment pragmatics

Ringa is topic-prominent. The most natural speech pattern is:

> **TOPIC tema (REST, still OSV).**

- *Mi tema, kafe obu dirinka.* — As for me, (I) drink coffee.
- *Sutado tema, takusi su dure.* — As for the city, taxis are expensive. (object *takusi* fronted as topic; role clear from position)

## 15. Grammar summary checklist (the total memorization load)

- 10 particles: **su obu tema de go bi kue anka e ya**
- 3 tense prefixes: **zo-** (past), **∅** (present), **zi-** (future)
- 1 negation prefix: **nyu-** (also on a description: *Kato su nyuguroto*, §5.1)
- 1 plural prefix: **ju-**
- 1 politeness word: **po**
- 1 order: **O-S-V**
- 1 adjective rule: **NOUN + ADJ**
- 1 preposition rule: **PREP + NOUN**
- ~16 question/relative/connective words: **hu wea wato wen wa hau dato dan aba kauza aga pusu masima samu purima**

**Everything else is vocabulary.** Total grammar to master: about 30 items. Not one of them is Japanese.
