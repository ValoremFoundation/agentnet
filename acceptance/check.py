"""Offline comparison only. Never import a submitted adapter or open a URL."""
import argparse
import json
from pathlib import Path
from cases import CASES


def encode(obj):
    return json.dumps(obj, allow_nan=False, sort_keys=True)


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('duplicate key')
    return obj


def compare(expected, rows):
    seen = set()
    failed = []
    for row in rows:
        if not isinstance(row, dict) or set(row) != {'id', 'result'}:
            raise ValueError('invalid row')
        key = row['id']
        if not isinstance(key, str) or key not in expected or key in seen:
            raise ValueError('unknown or duplicate case')
        seen.add(key)
        if encode(row['result']) != encode(expected[key]):
            failed.append(key)
    return sorted(expected.keys() - seen), sorted(failed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--only', choices=list(CASES))
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--export', action='store_true')
    mode.add_argument('--results', type=Path)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    catalog = json.loads((root / 'catalog/operations.json').read_text(encoding='utf-8'))
    candidates = {r['id'] for r in catalog['operations'] if r['role'] == 'Offer candidate'}
    if len(CASES) != 15 or not CASES.keys() <= candidates:
        raise ValueError('check candidate mapping')
    expected = {}
    for op, cases in CASES.items():
        if args.only and args.only != op:
            continue
        for name, value, result in cases:
            key = f'{op}/{name}'
            if key in expected:
                raise ValueError('duplicate case')
            expected[key] = result
            if args.export:
                print(encode(dict(id=key, operation=op, input=value)))
    if args.export:
        return 0
    if args.results is None:
        print(f'{len(expected)} synthetic cases selected. No handlers tested.')
        return 0
    try:
        with args.results.open(encoding='utf-8-sig') as source:
            rows = (json.loads(line, object_pairs_hook=unique) for line in source)
            missing, failed = compare(expected, rows)
    except (ValueError, OSError, RecursionError):
        print('Invalid results file or case IDs. Check input locally.')
        return 2
    for key in missing:
        print('MISSING', key)
    for key in failed:
        print('MISMATCH', key)
    print(f'{len(expected)-len(missing)-len(failed)}/{len(expected)} matched. Offline outputs only.')
    return int(bool(missing or failed))


if __name__ == '__main__':
    raise SystemExit(main())
