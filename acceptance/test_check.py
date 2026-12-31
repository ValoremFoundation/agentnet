"""Tests of the comparison harness, not of production capabilities."""
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from check import compare, unique
from cases import CASES


class Harness(unittest.TestCase):
    def test_size_units(self):
        docs = {name: text for name, text, _ in CASES['document_extract']}
        for name, chars, size in [('char-limit', 20000, 20000), ('char-over', 20001, 20001),
                                  ('byte-limit', 16000, 32768), ('byte-over', 16001, 32769)]:
            self.assertEqual((len(docs[name]), len(docs[name].encode())), (chars, size))

    def test_wrong_type_and_missing(self):
        self.assertEqual(compare({'a': True, 'b': None}, [{'id': 'a', 'result': 1}]), (['b'], ['a']))

    def test_malformed(self):
        row = {'id': 'a', 'result': 0}
        for bad in [[row, row], [dict(row, id='b')], [{}], [dict(row, extra='unexpected')]]:
            with self.assertRaises(ValueError):
                compare({'a': 0}, bad)
        with self.assertRaises(ValueError):
            json.loads('{"result":true,"result":false}', object_pairs_hook=unique)

    def test_roundtrip(self):
        check = [sys.executable, '-B', str(Path(__file__).with_name('check.py'))]
        exported = subprocess.check_output(check + ['--export'], text=True).splitlines()
        inputs = [json.loads(row) for row in exported]
        self.assertEqual(len(inputs), 36)
        self.assertTrue(all(set(row) == {'id', 'input', 'operation'} for row in inputs))
        self.assertEqual({row['id']: row['input'] for row in inputs},
                         {f'{op}/{name}': value for op, cases in CASES.items() for name, value, _ in cases})
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'results.jsonl'
            rows = [dict(id=f'{op}/{name}', result=result)
                    for op, cases in CASES.items() for name, _, result in cases]
            for batch, code in [(rows[::-1], 0), (rows[:-1], 1), ([], 1), (rows * 2, 2)]:
                path.write_text(''.join(json.dumps(r) + '\n' for r in batch), encoding='utf-8')
                self.assertEqual(subprocess.run(check + ['--results', str(path)],
                                                capture_output=True).returncode, code)

    def test_scoped_validation(self):
        check = [sys.executable, '-B', str(Path(__file__).with_name('check.py')), '--only', 'json_validate']
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'results.jsonl'
            with path.open('w', encoding='utf-8') as dest:
                for line in subprocess.check_output(check + ['--export'], text=True).splitlines():
                    row = json.loads(line)
                    try:
                        json.loads(row['input'])
                        valid = True
                    except json.JSONDecodeError:
                        valid = False
                    print(json.dumps(dict(id=row['id'], result=valid)), file=dest)
            subprocess.run(check + ['--results', str(path)], check=True, capture_output=True)


if __name__ == '__main__':
    unittest.main()
