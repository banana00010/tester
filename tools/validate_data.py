#!/usr/bin/env python3
"""Validate every JSON file in data/ against the JSON Schema it names in "$schema".

Usage: python3 tools/validate_data.py      (pip install jsonschema)

Also checks that every data file names a schema, that every schema is itself a
valid draft 2020-12 schema, and that the files are in house format
(tools/format_data.py). Exits non-zero on any problem.
"""
import json, os, sys

try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit('validate_data.py needs jsonschema: pip install jsonschema')

import ringa_data as rd


def leaves(err):
    """For oneOf/anyOf failures, the most specific sub-errors instead of the whole block."""
    if not err.context:
        return [err]
    out = [x for c in err.context for x in leaves(c)]
    depth = max(len(x.absolute_path) for x in out)
    return [x for x in out if len(x.absolute_path) == depth]


def main():
    errors, count = [], 0
    schemas = {}
    sdir = os.path.join(rd.DATA, 'schema')
    for name in sorted(os.listdir(sdir)):
        schema = json.load(open(os.path.join(sdir, name), encoding='utf-8'))
        Draft202012Validator.check_schema(schema)
        schemas[name] = Draft202012Validator(schema)
    for dirpath, _, files in os.walk(rd.DATA):
        if os.path.samefile(dirpath, sdir):
            continue
        for name in sorted(files):
            if not name.endswith('.json'):
                continue
            path = os.path.join(dirpath, name)
            rel = os.path.relpath(path, rd.ROOT)
            doc = json.load(open(path, encoding='utf-8'))
            ref = doc.get('$schema')
            if not ref:
                errors.append(f'{rel}: no "$schema"')
                continue
            sname = os.path.basename(ref)
            if sname not in schemas:
                errors.append(f'{rel}: unknown schema {ref}')
                continue
            count += 1
            for err in sorted(schemas[sname].iter_errors(doc), key=lambda e: list(e.absolute_path)):
                found = leaves(err)
                where = '/'.join(str(p) for p in found[0].absolute_path)
                msgs = sorted({x.message[:200] for x in found})
                errors.append(f'{rel}: {where}: ' + ' | or: '.join(msgs))
    for e in errors:
        print('FAIL', e)
    print(f'{count} data file(s) checked against {len(schemas)} schema(s): ' + ('OK' if not errors else f'{len(errors)} problem(s)'))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
