import json
from pathlib import Path
from review import project,rows
tools=json.loads(Path(__file__).with_name('tools.json').read_text())
assert [t['name'] for t in tools]==['agentnet.discover','agentnet.describe']
assert any(x['id']=='document_extract' for x in project('agentnet.discover',{'query':'invoice'}))
assert len(project('agentnet.discover',{'query':'supplier'}))==5
for row in rows:
    item=project('agentnet.describe',{'offer':row['id']})
    assert set(item)<={'id','family','status','fields'} and item['status']==row['status']
for op,args in [('checkout',{}),('describe',{'offer':'unknown'}),('describe',{'offer':'document_extract','file':'test'}),('discover',{'query':' '}),('discover',{'query':'x'*101})]:
    try:project('agentnet.'+op,args)
    except ValueError:continue
    raise AssertionError(op)
print('PASS connector projection, 298 descriptions, bounded discovery and five refusals')
