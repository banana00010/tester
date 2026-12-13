"""Shared loader for the Ringa data in data/ (the single source of truth).

Every tool reads the language through this module, never by parsing Markdown:

    import ringa_data as rd
    lex = rd.lexicon()            # sections, entries, lookups
    for e in lex.entries:         # one dict per dictionary entry (cross-references resolved)
        print(e['word'], e['pos'], e['meaning'], rd.etym_md(e['etymology']))

Files (each one names its JSON Schema in "$schema"; tools/validate_data.py checks them):
    data/lexicon/index.json       title, intro, parts and footer of the dictionary
    data/lexicon/NN-*.json        one file per dictionary section, in order
    data/languages.json           language codes used in etymologies
    data/phonology.json           vowels, consonants and the syllable grid
    data/gender.json              the gender policy: sets, allowed kinds, words to audit

dump() writes JSON in the repo's house style (one dictionary entry per line),
so diffs stay small and readable. Run `python3 tools/format_data.py` after editing by hand.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')

POS_NAMES = {'n': 'noun', 'v': 'verb', 'adj': 'adjective', 'adv': 'adverb', 'int': 'question word',
             'interj': 'interjection', 'num': 'number', 'pron': 'pronoun', 'prep': 'preposition',
             'conj': 'connector', 'part': 'particle', 'det': 'determiner', 'pfx': 'prefix', 'suf': 'suffix'}


def load(rel):
    with open(os.path.join(DATA, rel), encoding='utf-8') as fh:
        return json.load(fh)


# ------------------------------------------------------------------ house-style JSON
def _inline(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(', ', ': '))


def dump(obj, indent=0):
    """JSON with dictionary entries (any dict holding "word" or "see") on one line each."""
    pad = '  ' * indent
    if isinstance(obj, dict):
        if 'word' in obj or 'see' in obj:
            return _inline(obj)
        if all(not isinstance(v, (dict, list)) for v in obj.values()) and len(_inline(obj)) <= 100:
            return _inline(obj)
        if not obj:
            return '{}'
        items = [f'{pad}  {json.dumps(k, ensure_ascii=False)}: {dump(v, indent + 1)}' for k, v in obj.items()]
        return '{\n' + ',\n'.join(items) + '\n' + pad + '}'
    if isinstance(obj, list):
        if not obj:
            return '[]'
        if all(not isinstance(x, (dict, list)) for x in obj):
            return _inline(obj)
        items = [f'{pad}  {dump(x, indent + 1)}' for x in obj]
        return '[\n' + ',\n'.join(items) + '\n' + pad + ']'
    return json.dumps(obj, ensure_ascii=False)


def save(rel, obj):
    with open(os.path.join(DATA, rel), 'w', encoding='utf-8') as fh:
        fh.write(dump(obj) + '\n')


# ------------------------------------------------------------------ languages and etymology
_LANGS = None


def languages():
    global _LANGS
    if _LANGS is None:
        _LANGS = load('languages.json')['languages']
    return _LANGS


def lang_label(code):
    """Short label used in the docs: En, De, ... or the full name when there is no short one."""
    L = languages()[code]
    return L.get('abbr') or L['name']


def _italic_value(v):
    """'eda "food", est\' "eat"' -> '*eda* "food", *est\'* "eat"' (forms italic, glosses plain)."""
    if '*' in v:
        return v              # already carries its own markdown
    out = []
    for part in re.split(r',\s+(?![^()"]*[)"])', v):
        m = re.match(r'^(.*?)(\s+(?:\(.*|".*|\[.*))?$', part)
        form, rest = m.group(1), m.group(2) or ''
        out.append(f'*{form}*{rest}' if form else part)
    return ', '.join(out)


def etym_md(ety):
    """Etymology object -> one Markdown line. Neighbouring languages with the same
    form are merged (Sv/Da/No *sol*), and the comment comes last."""
    if not ety:
        return ''
    chunks, prev = [], None
    for code, val in ety.items():
        if code == 'comment':
            continue
        if prev and prev[1] == val:
            prev[0].append(code)
        else:
            prev = [[code], val]
            chunks.append(prev)
    text = ', '.join('/'.join(lang_label(c) for c in codes) + ' ' + _italic_value(val) for codes, val in chunks)
    if 'comment' in ety:
        text += ('; ' if text else '') + ety['comment']
    return text


def etym_text(ety):
    """Etymology as plain text (no Markdown), for search indexes."""
    return re.sub(r'[*`]', '', etym_md(ety))


def pos_str(pos):
    return '/'.join(pos) if isinstance(pos, list) else pos


def pos_list(pos):
    return pos if isinstance(pos, list) else [pos]


# ------------------------------------------------------------------ the lexicon
class Lexicon:
    """The whole dictionary.

    sections  list of section dicts (as in the files) with "file"
    entries   canonical entries in dictionary order, each with "section" (number)
              and "sectionTitle" added; cross-references ("see") are not repeated
    by_word   word -> [entries] (homonyms give more than one)
    """

    def __init__(self):
        self.index = load('lexicon/index.json')
        self.sections = []
        for name in sorted(os.listdir(os.path.join(DATA, 'lexicon'))):
            if re.match(r'^\d\d-.*\.json$', name):
                sec = load('lexicon/' + name)
                sec['file'] = name
                self.sections.append(sec)
        self.entries, self.by_word = [], {}
        for sec in self.sections:
            for e in self.section_entries(sec, refs=False):
                e = dict(e, section=sec['number'], sectionTitle=sec['title'])
                self.entries.append(e)
                self.by_word.setdefault(e['word'], []).append(e)

    @staticmethod
    def section_entries(sec, refs=True):
        for b in sec['blocks']:
            for e in b.get('entries', []):
                if 'see' in e and not refs:
                    continue
                yield e

    def resolve(self, ref):
        """A {"see": word} cross-reference -> the canonical entry (with any override of meaning)."""
        hits = self.by_word.get(ref['see'])
        if not hits:
            raise KeyError(f'cross-reference to unknown word {ref["see"]!r}')
        e = hits[0] if 'homonym' not in ref else next(h for h in hits if h.get('homonym') == ref['homonym'])
        return dict(e, **{k: v for k, v in ref.items() if k not in ('see', 'homonym')}, ref=True)

    @property
    def words(self):
        """Distinct dictionary words (prefixes and suffixes keep their hyphen)."""
        return sorted(self.by_word)

    def count(self):
        """Distinct words, not counting the prefixes and suffixes (zo-, -esu, ...)."""
        return sum(1 for w in self.by_word if '-' not in w)


def section_label(sec):
    """How a section is named as a word category on the Suggest page and in the issue form."""
    return f'{sec["title"]} (§{sec["number"]})'


def categories():
    """Sections a new word can go into (those that list words), as {label: section}."""
    return {section_label(s): s for s in lexicon().sections if any('entries' in b for b in s['blocks'])}


_LEX = None


def lexicon():
    global _LEX
    if _LEX is None:
        _LEX = Lexicon()
    return _LEX


# ------------------------------------------------------------------ phonology
def phonology():
    return load('phonology.json')


def consonants():
    """Consonant letters in grid order (p b t d ... ch)."""
    return [c['letter'] for c in phonology()['consonants']]


def vowels():
    return ''.join(v['letter'] for v in phonology()['vowels'])
