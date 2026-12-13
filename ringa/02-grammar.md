# 02 — Ringa Grammar (v2)

> Everything is a particle or a prefix. Nothing conjugates. Nothing declines. One speech level. 10 particles, 4 prefixes, 1 default word order. Grammar words come from widely known international words; the four prefixes are invented on purpose so they lean on no language at all. None is Japanese.

---

## 0. The whole grammar on one line

> **(ju-NOUN) OBJ obu SBJ su [nyu-zo-/nyu-zi-]VERB.**
> Plural prefix on nouns; Object first, Subject second, Verb last by default (any order works while the particles are there); particles `su` (subject), `obu` (object), `tema` (topic), `de` (of); tense and negation are verb prefixes; adjectives follow nouns; prepositions precede their noun.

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

### 1.2 Flexible order: the particles carry the roles

Because `obu`, `su`, `tema` label every noun, **the order of the marked nouns and the verb is free**. OSV is the neutral default, the order textbooks, the dictionary and the translator use. Every other order is just as grammatical; moving a phrase forward gives it a little weight, the way English can say *"This apple, I ate"*:

| Sentence | Order | Nuance |
|---|---|---|
| Apo obu mi su eda. | O-S-V | neutral default |
| Mi su apo obu eda. | S-O-V | just as normal; leans a little on *mi* ("me, I eat an apple") |
| Mi su eda apo obu. | S-V-O | fine; the object comes as an afterthought or for weight ("I eat… an apple") |
| Eda mi su apo obu. | V-S-O | storytelling, dramatic ("Eat, I did, the apple") |

How the hearer finds the verb: **the verb is the one word with no particle after it.** A verb used as a noun (§3.2) always takes a particle, so it can never be mistaken for the verb. No extra "verb marker" is needed.

Two limits keep the freedom safe:

- A noun phrase stays in one piece: the adjective, `de` phrase and particle travel with their noun (*kato suvato su*, never *kato su suvato*).
- A preposition stays right before its noun (*in-hausu*, §7), `na` and `bi` stay right after theirs (*foruka bi*), and question words sit where their answer would (§10).

Rule of thumb for learners: **just say OSV and you can never be wrong.** In casual speech without particles (§1.5), order matters again, and OSV is the only order to use.

### 1.3 Intransitives

No object → the template shrinks to S-V:

- **Kato su doma.** — The cat sleeps.
- **Regen su fare.** — Rain falls (It's raining).

### 1.4 Existence: one verb, esta

No copula, no aru/iru-style split (Japanese needs two existence verbs; Ringa needs one):

- **Esuta** = exists / is (located): **In-hausu, kato su esuta.** — In the house, there's a cat.
- **Identity by juxtaposition:** **Dito su kato.** — This is a cat.
- **Quality by adjective:** **Kato su guroto.** — The cat is big. (Negate or put it in the past with the verb prefixes on the adjective: *Kato su nyuguroto.* "The cat is not big." See §5.1.)

### 1.5 Casual speech: dropping su and obu

Among friends, speakers often leave out **`su` and `obu`**, the same way English drops words in *"Want coffee?"* or *"Saw him yesterday."* This is a **register**, not a politeness level: Ringa still has one speech level, no polite verb forms, and the same words for everyone. Casual Ringa is simply looser, like spoken English compared to written English. In writing, in anything formal, and whenever you're unsure, keep the particles.

| Full | Casual | Meaning |
|---|---|---|
| Apo obu mi su eda. | Apo mi eda. | I eat an apple. |
| Vata obu kato su dirinka. | Vata kato dirinka. | The cat drinks water. |
| Kato su doma. | Kato doma. | The cat sleeps. |
| Kafe obu tu su dirinka kue? | Kafe tu dirinka kue? | Do you drink coffee? |

**When dropping is safe.** Once the particles go, word order does their job, so:

1. **Use OSV and put the verb last.** Two bare nouns before the verb are always *object, then subject*: *Fisu kato zoeda* = "The cat ate the fish", never "The fish ate the cat". Never move a bare noun after the verb.
2. **Keep at least one particle when you change the order.** *Mi su apo eda* (one particle kept) is fine: *mi* is the subject, so the bare *apo* must be the object. *Mi apo eda* would mean "The apple eats me".
3. **One bare noun before the verb is the subject** (*Kato doma*). *Apo eda* would be "The apple eats", so a lone object keeps `obu`: *Apo obu eda* "Eat the apple". Next to a `tema` noun, a bare noun simply takes the other role: *Mi tema, kafe dirinka.* "Me, I drink coffee." *Apo tema, mi eda.* "That apple, I'll eat it."
4. **Keep `su` in descriptions.** *Kato su guroto* "The cat is big", but *kato guroto* is just "big cat".
5. **Keep a particle on a verb used as a noun** (*herupu obu*), so it isn't read as the verb.
6. **Only `su` and `obu` drop.** `tema`, `de`, `na`, `bi`, `kue`, `anka`, `e`, `ya` carry meaning that order can't recover, so they always stay. (In speech, a rising tone may stand in for `kue`; see 01 Phonology.)

If a bare sentence could be read two ways in context, put the particle back.

---

## 2. Particles (the entire closed set)

{{count:particles}} particles. Each has exactly one job. Every one is mnemonizable from an international word — none is a Japanese particle.

{{table:particles}}

### 2.1 Particle position and stacking ban

- A particle comes **immediately after** its noun (after any adjective: §6).
- A noun carries **at most one** particle. Never `tema su`, `obu tema`, `na bi`.

### 2.2 to vs su vs obu — the only subtle part, made simple

- `su` = grammatical subject. `obu` = grammatical object. Both are used in full sentences; casual speech may drop them under the rules of §1.5.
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

Purpose chain: bare verb + **na** + motion verb: **Kafe obu dirinka na va.** — I go in order to drink coffee.

---

### 3.2 Verbs as nouns

Any verb can be used as a noun for its act or its result, with no change at all. It takes particles like any noun:

- **Herupu obu mi su furaga.** — I ask for help. (*herupu* "help" as a noun)
- **Ruhe obu mi su nodi.** — I need a rest.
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

No root begins with a syllable from the *z, j* or *ny* rows, so a prefix can never be mistaken for the start of a word: *nyunodi* is always *nyu-nodi* "not need".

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
| **Dito su nyumera dure dan dato.** | This is not more expensive than that. |

The prefixes do this only in the description slot, at the end of the sentence. Before a noun, an adjective never takes a prefix: *kato guroto* is always "big cat". So *nyuguroto* at the end of a sentence can only mean "is not big". To say "a cat that is not big", use a relative clause (§13): **nyuguroto dato kato**.

*Verude* "become" still covers change: *guroto ziverude* "will become big" (a change), next to *ziguroto* "will be big" (a state).

## 6. Adjectives — after the noun

**NOUN + ADJ**, always.

- *kato suvato* — black cat (cat black)
- *hausu guroto* — a big house
- *vata heisu* — hot water

### 6.1 Rules

1. Adjectives never inflect. Invariable.
2. Adjectives are an open class: the core ones are in lexicon §8, more are in Part 2 (§25), and new ones can be added. ADJ + **verude** = become ADJ: *guroto verude* — become big.
3. Multiple adjectives: opinion → size → color → material (mnemonic **OSSCM**): *kato sote suvato* — cute black cat.
4. Particles attach after the **last element of the NP**, i.e. after the adjective: **Fisu obu kato suvato su zoeda.** — The black cat ate the fish. (NP = *kato suvato*; the particle trails the adjective; the verb is *zo- + eda → zoeda*.)

## 7. Prepositions (preposed adpositions)

Ringa has **prepositions**: they come *before* the noun phrase — a deliberate typological rebellion (OV languages are usually postpositional; we break the Greenberg correlation on purpose, per the design brief).

{{table:prepositions}}

{{count:prepositions}} internationally transparent prepositions, counting the locative *in-* (*fon* "from" was added on 2026-12-12), all **before** the noun, never after. A PP slots into the template **before the object**:

```
[PP] – OBJECT – SUBJECT – VERB
```

- **In-kafe tema, cha obu mi su dirinka.** — At the cafe, I drink tea.

## 8. Pronouns

{{table:pronouns}}

### 8.1 The gender vowel system: o / a / u

Third-person pronouns and most family words with gendered forms share one stem and change only the last vowel. This is a habit, not a rule: *papa*, *opa*, *man*, *fura*, *yungen* and *meida* do not follow it, and new words need not.

- **u** = neutral: *onu*, pl. *juonu*; *paren* parent, *burudu* sibling, *kindu* child, *gurandu* grandparent
- **o** = male: *ono*, pl. *juono*; *burudo* brother, *kindo* son, *gurando* grandfather
- **a** = female: *ona*, pl. *juona*; *buruda* sister, *kinda* daughter, *guranda* grandmother

**The neutral form is the default.** Use **-o** or **-a** only when gender is the point. *Onu* is Ringa's singular "they": a person whose gender is unknown, irrelevant, or none of the speaker's business. It costs the grammar nothing, since verbs never conjugate for person or number. Unlike English "they", the number is clear: bare *onu* = one person, *juonu* = several.

- **Onu su veda.** — They (one person) see.
- **Juonu su veda.** — They (several people) see.
- **Mi obu onu su zoveda.** — They saw me. (object *mi* first, subject *onu* second, as always)

Words that are not about family have only one form and no gender: *patonu* (partner, spouse), *mesutoro* (teacher), *dokuta* (doctor), *furen* (friend). There is no female form of any job title.

The full gender policy, with every gender set and every deliberately neutral word, is in [07-gender.md](07-gender.md).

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
  - **wi** — who (from Nl *wie*, De *wer*): *Wi su veda kue?* — Who sees?
  - **wara** — where (from Nl *waar*, Sv *var*): *Wara na va kue?* — Going where?
  - **wato** — what, which (from *what/wat*): *Wato obu eda kue?* — Eating what?
  - **wen** — when (from *when/wann*): *Wen zikomen kue?* — When will (you) come?
  - **wa** — why (from *waarom/warum*): *Wa nyuzikomen kue?* — Why won't (you) come?
  - **hu** — how (from Nl *hoe*, Sv *hur*): *Hu maka kue?* — How is it done / what do we do?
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

- More / than: **mera ... dan** (Sv *mera*, Nl *meer*, De *mehr* ... Nl/De *dan*): *Dito su mera dure dan dato.* — This is more expensive than that. (*dito* = this, *dato* = that, *dure* = expensive)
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
| relative clause | **[clause] dato NOUN**, clause before noun | *mi su veda dato peso* — the person whom I see |

The relative clause is the one structure where material precedes a noun besides quantifiers — it's a *clause*, and **dato** (the same word as "that", exactly as English *that* and Dutch *dat* do double duty) marks its attachment. The gap inside the clause is left empty, and the clause itself keeps OSV:

- **Gesuta fisu obu zoeda dato kato su pura.** — The cat that ate the fish yesterday is crying. (*gesuta* = yesterday, *pura* = cry)

## 14. Topic-comment pragmatics

Ringa is topic-prominent. The most natural speech pattern is:

> **TOPIC tema (REST, still OSV).**

- *Mi tema, kafe obu dirinka.* — As for me, (I) drink coffee.
- *Sutado tema, takusi su dure.* — As for the city, taxis are expensive. (object *takusi* fronted as topic; role clear from position)

## 15. Grammar summary checklist (the total memorization load)

- 10 particles: **su obu tema de na bi kue anka e ya**
- 3 tense prefixes: **zo-** (past), **∅** (present), **zi-** (future)
- 1 negation prefix: **nyu-** (also on a description: *Kato su nyuguroto*, §5.1)
- 1 plural prefix: **ju-**
- 1 politeness word: **po**
- 1 default order: **O-S-V** (free while particles mark the roles; casual speech without `su`/`obu` keeps OSV, §1.5)
- 1 adjective rule: **NOUN + ADJ**
- 1 preposition rule: **PREP + NOUN**
- ~16 question/relative/connective words: **wi wara wato wen wa hu dato dan aba kauza aga mera masima samu purima**

**Everything else is vocabulary.** Total grammar to master: about 30 items. Not one of them is Japanese.
