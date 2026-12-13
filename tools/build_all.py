#!/usr/bin/env python3
"""Check the data and build every generated file, in the same order as CI.

Usage: python3 tools/build_all.py        (pip install jsonschema markdown)

  1. tools/format_data.py --check   data/ is in house JSON style
  2. tools/validate_data.py         every data file matches its JSON Schema
  3. tools/check_ringa.py           phonology, etymology, gender and example checks
     tools/add_suggestion.py --template --check   issue form categories match the sections
  4. tools/build_docs.py            docs/ringa/*.md and *.html (the reference)
  5. tools/build_site.py            docs/data/lexicon.{json,js} and the fonts
  6. tools/build_translator.py      docs/translator.html
  7. node tools/test_translator.js  translator regression test (skipped without node)
Stops at the first failure. Then preview with: cd docs && python3 -m http.server
"""
import os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STEPS = [['format_data.py', '--check'], ['validate_data.py'], ['check_ringa.py'],
         ['add_suggestion.py', '--template', '--check'], ['build_docs.py'],
         ['build_site.py'], ['build_translator.py']]


def main():
    for step in STEPS:
        print(f'== {step[0]}', flush=True)
        if subprocess.call([sys.executable, os.path.join(HERE, step[0])] + step[1:], cwd=HERE):
            return 1
    if shutil.which('node'):
        print('== test_translator.js', flush=True)
        return subprocess.call(['node', os.path.join(HERE, 'test_translator.js')])
    print('(node not found: translator test skipped)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
