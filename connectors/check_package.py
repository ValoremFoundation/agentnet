"""Offline editorial checklist. This does not submit a connector."""
from pathlib import Path
import json
from review import project
root=Path(__file__).resolve().parent
package=json.loads((root/'reviewer.json').read_text())
assert package['stage']=='internal_draft'
assert set(package['channels'])=={'ChatGPT','Claude'}
for f in [package['icon'],package['tools'],*package['channels'].values()]:
    assert (root/f).is_file()
for case in package['review_cases']:
    try:
        result=project('agentnet.'+case['tool'],case['args'])
    except ValueError:
        assert case.get('reject') is True
        continue
    assert not case.get('reject')
    if 'includes' in case:
        assert case['includes'] in [item['id'] for item in result]
    for field in ('fields','status'):
        if field in case:assert result[field]==case[field]
print('Local listing cases passed. Draft only. Missing hosted evidence:',
      ', '.join(key for key,value in package.items() if not value))
