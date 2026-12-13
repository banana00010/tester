#!/usr/bin/env python3
"""Rewrite every file in data/ in the house JSON style (one dictionary entry per line).

Usage: python3 tools/format_data.py           rewrite the files
       python3 tools/format_data.py --check   exit 1 if any file is not formatted (CI)
"""
import os, sys
import ringa_data as rd


def main():
    check = '--check' in sys.argv
    bad = []
    for dirpath, _, files in os.walk(rd.DATA):
        for name in sorted(files):
            if not name.endswith('.json'):
                continue
            rel = os.path.relpath(os.path.join(dirpath, name), rd.DATA)
            path = os.path.join(rd.DATA, rel)
            old = open(path, encoding='utf-8').read()
            new = rd.dump(rd.load(rel)) + '\n'
            if old != new:
                bad.append(rel)
                if not check:
                    open(path, 'w', encoding='utf-8').write(new)
    if check and bad:
        print('not formatted (run python3 tools/format_data.py):', *bad, sep='\n  ')
        return 1
    print(('unformatted: ' if check else 'formatted: ') + str(len(bad)) + ' file(s)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
