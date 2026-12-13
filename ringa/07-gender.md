# 07 — Gender in Ringa: what is gendered and what is not

This page is the rule book. The data behind it is `data/gender.json`, every word carries its gender in `data/lexicon/`, and `tools/check_ringa.py` refuses any change that breaks a rule below. The tables on this page are generated from the dictionary, so they are always current.

## 1. The rule in one line

**Every word is gender-neutral, unless it belongs to a gender set, and gender sets exist only for family words, the third-person pronouns, and the plain words for man and woman.** Each gender set has a neutral member, and the neutral member is the default.

## 2. What may have gendered forms

Only three kinds of words:

1. **Family (kinship) words.** One stem, three endings: **-o** male, **-a** female, **-u** neutral (*burudo* brother, *buruda* sister, *burudu* sibling). The -u form is the default: use -o or -a only when gender is the point.
2. **Third-person pronouns.** *onu* they (one person, the default), *ono* he, *ona* she, and the plurals *juonu*, *juono*, *juona*.
3. **The plain words for an adult person.** *peson* person (the default), *man* man, *fura* woman.

Every set:

- has **exactly one neutral member**, and at least one male and one female member;
- in family sets, uses the **-o / -a / -u** endings, except for the few words listed as irregular in §4.

{{table:gender-sets}}

## 3. What is never gendered

- **Partners and spouses:** one word, *patonu*, for boyfriend, girlfriend, husband, wife and partner alike (like Norwegian *kjæreste*).
- **Jobs, roles and titles:** one word each, for anyone (*mesutoro* teacher, *dokuta* doctor, *kuningu* monarch, *keisa* emperor or empress). There is no female suffix, and none may be added.
- **Words for sexual orientation and gender identity:** *gei* covers gay men and lesbian women alike; *toransu*, *nonbi* and the rest are neutral adjectives.
- **Every other word.** A final -o or -a outside a gender set means nothing: *mesutoro*, *kamerado*, *hetero* and *toro* are not "male", *fura* is female only because it is in the person set.

Words for people whose English meaning is gendered, but which are one neutral word in Ringa, are marked `"gender": "n"` in the data, so the checker knows the choice was made on purpose:

{{table:gender-neutral}}

## 4. Irregular members

These set members keep an international form instead of the -o/-a/-u ending. Each one is listed, with its reason, in `data/gender.json`:

- *mama*, *papa*, *opa*, *oma*: nursery words, kept as the world says them (*papa* and *opa* are male although they end in -a).
- *paren*, *man*, *peson*: the international forms of parent, man and person.
- *fura*: woman (De *Frau*), which happens to end in the female -a.

## 5. How the checker enforces it

`python3 tools/check_ringa.py` fails if:

- a word is marked male or female but is not in a set from `data/gender.json`, or the set's kind is not one of the three above;
- a set has no neutral member, two neutral members, or lacks a male or a female member;
- a family word does not end in the vowel of its gender and is not listed as irregular;
- a meaning uses a gendered English word (*king, wife, waitress, hero, he* ...; the list is `auditWords` in `data/gender.json`) and the entry does not say how it handles gender, with a set or with `"gender": "n"`.

## 6. Open questions

Animal words are outside this policy: they name animals, not grammar. The dictionary has *vaka* cow, *toro* bull, *okusu* ox and *henu* hen, and no neutral word for cattle.
