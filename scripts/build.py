#!/usr/bin/env python3
"""Update the table in README.md from the entries in problems/<name>/README.md.

python3 scripts/build.py          write the table
python3 scripts/build.py --check  fail if the table is out of date
"""
import re
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / 'README.md'
START, END = '<!-- table:start (written by scripts/build.py) -->', '<!-- table:end -->'
FIELDS = ('title', 'field', 'result', 'ai', 'algorithm', 'status', 'date')
STATUS = ('Proposed', 'Lean proof', 'Confirmed')


def read_entry(path, kinds):
    text = path.read_text(encoding='utf-8')
    head = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not head:
        sys.exit(f'{path}: the block between the --- lines is missing')
    entry = dict(re.findall(r'^(\w+): *(.+?) *$', head[1], re.M))
    missing = [f for f in FIELDS if f not in entry]
    if missing:
        sys.exit(f'{path}: missing {", ".join(missing)}')
    if entry['algorithm'] not in kinds:
        sys.exit(f'{path}: algorithm must be one of {", ".join(kinds)}')
    if entry['status'] not in STATUS:
        sys.exit(f'{path}: status must be one of {", ".join(STATUS)}')
    entry['day'] = date.fromisoformat(entry['date'])
    entry['link'] = path.parent.relative_to(ROOT).as_posix() + '/README.md'
    return entry


def table(entries):
    if not entries:
        return '**0 solved so far.** The first entry will appear here.'
    rows = [f'**{len(entries)} solved so far**, newest first.', '',
            '| Problem | Field | Result | AI | Kind of algorithm | Check | Date |', '|---|---|---|---|---|---|---|']
    for e in sorted(entries, key=lambda e: e['day'], reverse=True):
        rows.append(f"| [{e['title']}]({e['link']}) | {e['field']} | {e['result']} | {e['ai']} | {e['algorithm']} | {e['status']} | {e['day']:%b&nbsp;%Y} |")
    return '\n'.join(rows)


def main():
    old = README.read_text(encoding='utf-8')
    kinds = re.findall(r'^\| \*\*(.+?)\*\* \|', old, re.M)
    entries = [read_entry(p, kinds) for p in sorted((ROOT / 'problems').glob('*/README.md'))]
    before, rest = old.split(START)
    after = rest.split(END)[1]
    new = f'{before}{START}\n{table(entries)}\n{END}{after}'
    if '--check' in sys.argv:
        sys.exit(0 if new == old else 'README.md is out of date. Run python3 scripts/build.py')
    README.write_text(new, encoding='utf-8')
    print(f'{len(entries)} solved problems in the table')


if __name__ == '__main__':
    main()
