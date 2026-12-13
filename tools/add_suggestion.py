#!/usr/bin/env python3
"""Add the word from a "Suggest a word" issue to the dictionary.

Usage: python3 tools/add_suggestion.py ISSUE_BODY_FILE [--out DIR]
       python3 tools/add_suggestion.py --template [--check]

Reads the body of an issue made from .github/ISSUE_TEMPLATE/suggest-word.yml, takes the
ready-made JSON line under "Dictionary entry" (or, when that is empty, builds one from
the word, meaning, part of speech and etymology fields), checks it, and appends it in
house style to the dictionary section chosen under "Category" (the Suggest a word page
also writes its choice into "Checks from the website" as "- category: ...", which is
used when the dropdown is empty). Run tools/build_all.py afterwards for the full checks.

--template rewrites the Category options of the issue form from the sections in
data/lexicon/; with --check it only reports whether they are out of date (CI).

The .github/workflows/word-suggestion.yml workflow runs this on every suggestion issue.
The issue body is untrusted text: it is only ever parsed as data here, never run.

With --out DIR it also writes, for the workflow:
  DIR/word, DIR/meaning   the word and its meaning (one line each, for the PR title)
  DIR/file, DIR/category  the section file the word went into and its category label
  DIR/error.md            only when the issue could not be used: what to fix
Exit status: 0 the word was added, 1 the issue could not be used.
"""
import argparse, json, os, re, sys

import ringa_data as rd

TEMPLATE = os.path.join(rd.ROOT, '.github', 'ISSUE_TEMPLATE', 'suggest-word.yml')
ALLOWED = ('word', 'pos', 'meaning', 'etymology', 'note')
NO_RESPONSE = '_No response_'


class Unusable(Exception):
    pass


def sections(body):
    """'### Heading' blocks of an issue-form body -> {heading: text}."""
    out, cur = {}, None
    for line in body.replace('\r\n', '\n').split('\n'):
        m = re.match(r'^###\s+(.+?)\s*$', line)
        if m:
            cur = m.group(1)
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: '\n'.join(v).strip() for k, v in out.items() if '\n'.join(v).strip() not in ('', NO_RESPONSE)}


def unfence(text):
    m = re.search(r'```[a-z]*\n(.*?)\n?```', text, re.S)
    return (m.group(1) if m else text).strip()


def entry_from_fields(f):
    """Build the entry from the separate form fields (people who filled the form by hand)."""
    missing = [k for k in ('Ringa word', 'English meaning', 'Part of speech', 'Etymology') if k not in f]
    if missing:
        raise Unusable('The issue has no "Dictionary entry" JSON line, and these fields are empty: ' + ', '.join(missing) + '.')
    ety, comments = {}, []
    for line in unfence(f['Etymology']).split('\n'):
        line = line.strip().lstrip('-*').strip()
        if not line:
            continue
        m = re.match(r'^([a-z]{2,3})\s*:\s*(.+)$', line)
        if m and m.group(1) != 'comment':
            ety.setdefault(m.group(1), m.group(2).strip())
        else:
            comments.append(re.sub(r'^comment\s*:\s*', '', line))
    if comments:
        ety['comment'] = ' '.join(comments)
    return {'word': f['Ringa word'], 'pos': f['Part of speech'], 'meaning': f['English meaning'], 'etymology': ety}


def category(f):
    """The section chosen in the issue -> (label, section dict)."""
    cats = rd.categories()
    wanted = f.get('Category', '').strip()
    if not wanted:
        m = re.search(r'^\s*-\s*category:\s*(.+?)\s*$', f.get('Checks from the website', ''), re.M)
        wanted = m.group(1) if m else ''
    if not wanted:
        raise Unusable('No **Category** was chosen. Pick the dictionary section the word belongs in.')
    if wanted in cats:
        return wanted, cats[wanted]
    m = re.search(r'§\s*(\d+)', wanted)
    for label, sec in cats.items():
        if (m and sec['number'] == int(m.group(1))) or sec['title'].lower() == wanted.lower():
            return label, sec
    raise Unusable(f'"{wanted}" is not a dictionary section. Pick one of the Category options.')


def parse(body):
    f = sections(body)
    cat = category(f)
    if 'Dictionary entry' in f:
        raw = unfence(f['Dictionary entry'])
        try:
            entry = json.loads(raw)
        except json.JSONDecodeError as e:
            raise Unusable(f'The "Dictionary entry" is not valid JSON ({e.msg}, line {e.lineno} column {e.colno}).')
        if not isinstance(entry, dict):
            raise Unusable('The "Dictionary entry" must be one JSON object: {"word": ..., "pos": ..., "meaning": ..., "etymology": {...}}.')
    else:
        entry = entry_from_fields(f)
    return normalize(entry), cat


def normalize(e):
    extra = sorted(set(e) - set(ALLOWED))
    if extra:
        raise Unusable('The entry has fields a suggestion cannot set: ' + ', '.join(extra) + f'. Allowed: {", ".join(ALLOWED)}.')
    for k in ('word', 'pos', 'meaning', 'etymology'):
        if not e.get(k):
            raise Unusable(f'The entry has no "{k}".')
    if not isinstance(e['word'], str) or not isinstance(e['meaning'], str):
        raise Unusable('"word" and "meaning" must be text.')
    out = {'word': e['word'].strip().lower(), 'pos': e['pos'], 'meaning': ' '.join(e['meaning'].split())}
    # "n (noun)" as the form field writes it -> "n"
    pos = [p.split()[0].strip().lower() if isinstance(p, str) and p.strip() else p for p in
           (e['pos'] if isinstance(e['pos'], list) else [e['pos']])]
    bad = [str(p) for p in pos if p not in rd.POS_NAMES]
    if bad:
        raise Unusable(f'Unknown part of speech {", ".join(bad)}. Use one of: {", ".join(rd.POS_NAMES)}.')
    out['pos'] = pos[0] if len(pos) == 1 else pos
    ety = e['etymology']
    if not isinstance(ety, dict) or not all(isinstance(v, str) for v in ety.values()):
        raise Unusable('"etymology" must be an object of language code -> source word, like {"en": "cat", "de": "Katze"}.')
    codes = rd.load('languages.json')['languages']
    unknown = [k for k in ety if k != 'comment' and k not in codes]
    if unknown:
        raise Unusable(f'Unknown language code(s) in the etymology: {", ".join(unknown)}. '
                       'Codes are listed in data/languages.json; put other languages in the "comment".')
    if not any(k != 'comment' for k in ety):
        raise Unusable('The etymology needs at least one source word with a language code.')
    out['etymology'] = {k: ' '.join(v.split()) for k, v in ety.items()}
    if e.get('note'):
        out['note'] = ' '.join(str(e['note']).split())
    if not re.fullmatch(r'-?[a-z]+-?', out['word']):
        raise Unusable(f'"{out["word"]}" is not a Ringa spelling: lowercase letters only (a hyphen only for a prefix or suffix).')
    hits = rd.lexicon().by_word.get(out['word'])
    if hits:
        h = hits[0]
        raise Unusable(f'**{out["word"]}** is already in the dictionary: "{h["meaning"]}" (§{h["section"]} {h["sectionTitle"]}). '
                       'To give it another sense, or to add an unrelated word spelled the same, the change has to be made by hand.')
    return out


def append(entry, sec):
    """Add the entry at the end of the section's last list of words."""
    rel = 'lexicon/' + sec['file']
    data = rd.load(rel)
    last = [b for b in data['blocks'] if 'entries' in b][-1]
    last['entries'].append(entry)
    with open(os.path.join(rd.DATA, rel), 'w', encoding='utf-8') as fh:
        fh.write(rd.dump(data) + '\n')
    return 'data/' + rel


def template(check):
    """Write (or check) the Category options of the issue form."""
    text = open(TEMPLATE, encoding='utf-8').read()
    m = re.search(r'(?m)^( *)# categories:.*\n(?:.*\n)*?^ *# end categories\n', text)
    if not m:
        sys.exit('no "# categories:" ... "# end categories" block in ' + TEMPLATE)
    pad = m.group(1)
    head = m.group(0).split('\n', 1)[0] + '\n'
    opts = ''.join(f'{pad}- {json.dumps(label, ensure_ascii=False)}\n' for label in rd.categories())
    new = text[:m.start()] + head + opts + f'{pad}# end categories\n' + text[m.end():]
    rel = os.path.relpath(TEMPLATE, rd.ROOT)
    if check:
        if new != text:
            print(f'{rel}: Category options are out of date (run python3 tools/add_suggestion.py --template)')
            return 1
        print(f'{rel}: Category options match the {len(rd.categories())} dictionary sections')
        return 0
    open(TEMPLATE, 'w', encoding='utf-8').write(new)
    print(f'{rel}: wrote {len(rd.categories())} Category options')
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('body', nargs='?', help='file holding the issue body')
    ap.add_argument('--out', help='directory for the workflow outputs')
    ap.add_argument('--template', action='store_true', help='rewrite the Category options of the issue form')
    ap.add_argument('--check', action='store_true', help='with --template: only check them')
    a = ap.parse_args()
    if a.template:
        return template(a.check)
    if not a.body:
        ap.error('give the issue body file, or --template')
    body = open(a.body, encoding='utf-8').read()
    if a.out:
        os.makedirs(a.out, exist_ok=True)
    try:
        entry, (label, sec) = parse(body)
    except Unusable as e:
        print('cannot use this suggestion:', e, file=sys.stderr)
        if a.out:
            with open(os.path.join(a.out, 'error.md'), 'w', encoding='utf-8') as fh:
                fh.write(str(e) + '\n')
        return 1
    path = append(entry, sec)
    print(f'added {entry["word"]} to {path} ({label})')
    if a.out:
        for k, v in (('word', entry['word']), ('meaning', entry['meaning'][:80]), ('file', path), ('category', label)):
            with open(os.path.join(a.out, k), 'w', encoding='utf-8') as fh:
                fh.write(v.replace('\n', ' ') + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
