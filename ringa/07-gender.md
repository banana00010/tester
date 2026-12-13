# 07 — Gender in Ringa: what is gendered and what is not

This page is the rule book. The data behind it is `data/gender.json`, every word carries its gender in `data/lexicon/`, and `tools/check_ringa.py` refuses any change that breaks a rule below. The tables on this page are generated from the dictionary, so they are always current.

## 1. The rule in one line

**Every word is gender-neutral, unless it belongs to a gender set, and gender sets exist only for family words, the third-person pronouns, and the plain words for man and woman.** Each gender set has a neutral member, and the neutral member is the default.

## 2. Everyday speech is neutral

The neutral word is the normal word. Casual Ringa says *peso* (person), *kindu* (child), *paren* (parent), *burudu* (sibling) and *onu* (they). The gendered words exist only for when gender has to be made clear. Using *man* or *fura* where *peso* would do sounds as odd as saying "that male person" in English.

## 3. What may have gendered forms

Only three kinds of words:

1. **Family (kinship) words**: *burudo* brother, *buruda* sister, beside the neutral *burudu* sibling.
2. **Third-person pronouns**: *onu* they (one person, the default), *ono* he, *ona* she, and the plurals *juonu*, *juono*, *juona*.
3. **The plain words for a person**: *peso* person (the default), *man* man, *fura* woman; *kindu* child (the default), *yungen* boy, *meida* girl.

Every set has **exactly one neutral member** (the default) and at least one male and one female member. Many family words happen to end in -o (male), -a (female) and -u (neutral), but the endings are a habit, not a rule: *papa* and *opa* are male, *paren* and *peso* are neutral, and a new word may have any ending.

{{table:gender-sets}}

## 4. What is never gendered

- **Partners and spouses:** one word, *patonu*, for boyfriend, girlfriend, husband, wife and partner alike (like Norwegian *kjæreste*).
- **Jobs, roles and titles:** one word each, for anyone (*mesutoro* teacher, *dokuta* doctor, *kuningu* monarch, *keisa* emperor or empress). There is no female suffix, and none may be added.
- **Words for sexual orientation and gender identity:** *gei* covers gay men and lesbian women alike; *toransu*, *nonbi* and the rest are neutral adjectives.
- **Every other word.** A final -o or -a outside a gender set means nothing: *mesutoro*, *kamerado*, *hetero* are not "male".

Words for people whose English meaning is gendered, but which are one neutral word in Ringa, are marked `"gender": "n"` in the data, so the checker knows the choice was made on purpose:

{{table:gender-neutral}}

## 5. Animals

The everyday word for an animal is neutral: *vaka* is any cow or cattle, *henu* any chicken. A sexed animal word is kept only when there is a technical reason for it, such as farming or breeding: *toro* bull and *okusu* ox (a castrated draft bull). Do not add words like "rooster" or "mare" unless such a use needs them.

## 6. How the checker enforces it

`python3 tools/check_ringa.py` fails if:

- a word is marked male or female but is not in a set from `data/gender.json`, or the set's kind is not one of the three above;
- a set has no neutral member, two neutral members, or lacks a male or a female member;
- a meaning uses a gendered English word (*king, wife, waitress, hero, he* ...; the list is `auditWords` in `data/gender.json`) and the entry does not say how it handles gender, with a set or with `"gender": "n"`.
