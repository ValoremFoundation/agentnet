"""Verify the offline handlers against the selected AgentNet checkout."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from utilities import run

if not __debug__:
    raise RuntimeError('Run without optimization')
base = Path(__file__).resolve().parent
repo = base.parents[1]
checker = [sys.executable, '-B', str(repo/'acceptance/check.py')]
catalog = json.loads((repo/'catalog/operations.json').read_text(encoding='utf-8'))['operations']
utilities = {r['id'] for r in catalog if r['family']=='Data conversion'}
targets = sorted(utilities & {json.loads(line)['operation'] for line in
                              subprocess.check_output(checker+['--export']).splitlines()})
assert len(utilities)==26
assert len(targets)==14
with TemporaryDirectory() as tmp:
    path = Path(tmp)/'result.jsonl'
    for op in targets:
        cmd = checker + ['--only',op]
        inputs = subprocess.check_output(cmd+['--export'],cwd=tmp)
        output = subprocess.check_output([sys.executable,'-B',str(base/'utilities.py')],input=inputs,cwd=tmp)
        path.write_bytes(output)
        result = subprocess.check_output(cmd+['--results',str(path)],cwd=tmp, text=True)
        assert result.startswith('2/2'), op
        print(op,result.strip())
tests = [
    ('json_validate','{"n":1,"n":2}',False),
    ('json_validate','NaN',False),
    ('json_repair','[1,2,]',[1,2]),
    ('json_repair','[,]',{'reject':'ambiguous'}),
    ('csv_to_json','A,B\n1',{'reject':'columns'}),
    ('csv_to_json','key\n"line\nbreak"',[{'key':'line\nbreak'}]),
    ('json_to_csv',[{'x':'=1+1'}],{'reject':'invalid_row'}),
    ('html_to_markdown','<aside>x</aside><p>Fish &amp; chips</p>','Fish & chips'),
    ('data_normalize',{'currency':' euros '},{'reject':'currency'}),
    ('record_deduplicate',['a','a','a'],[1,2]),
    ('field_extract','Ref: 1\nRef: 2',None),
    ('table_normalize',[{' Qty ':0}],[{'quantity':0}]),
    ('document_redact','CUSTOMER ID: 88\nSKU: 47','CUSTOMER ID: [REDACTED]\nSKU: 47'),
    ('pdf_text_extract','???',{'reject':'invalid_pdf'}),
    ('json_schema_generate',[],{'reject':'empty'}),
    ('data_quality_score',[{'total':0},{}],1),
    ('email_syntax_validate','a..b@example.org',False),
    ('email_syntax_validate','team@-bad.example',False),
]
for op, value, expected in tests:
    assert json.dumps(run(op,value),sort_keys=True)==json.dumps(expected,sort_keys=True),op
print(len(tests),'additional checks passed')
