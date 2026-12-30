"""Verify a reviewed local website checkout against the actual stdio server."""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def read(path):
    return path.read_text(encoding='utf-8').strip()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def verify(site):
    ops=json.loads(read(ROOT/'catalog/operations.json'))['operations']
    products=json.loads(read(ROOT/'catalog/products.json'))
    ids={op['id'] for op in ops}
    require(len(ids)==len(ops)==298 and len(products)==len(set(products))==23 and set(products)<=ids,'registry mismatch')
    rows=json.loads(read(site/'explore/catalog.js').removeprefix('const catalog=').removesuffix(';'))
    require(rows==[[op[k] for k in ('id','family','status')] for op in ops],'site catalog drift')
    market=site/'market'
    if (market/'examples.txt').exists():
        examples=dict(line.split('|',1) for line in read(market/'examples.txt').splitlines())
        require(set(examples)==ids and len(set(examples.values()))==298,'example coverage')
        require(json.loads(read(market/'commerce.json'))==json.loads(read(ROOT/'catalog/commerce.json')),'commerce snapshot drift')
        inspector=read(market/'operation.html')
        require(set(re.findall(r'data-operation="([^"]+)"',inspector))==ids,'inspector coverage')
        for key in products:
            require(key in read(market/(key+'.html')),key+' brief missing')
        forms=list(market.glob('check-*.html'))
        require(len(forms)==20 and all('noindex' in read(f) for f in forms),'review translation releases')
    elif '--release' in sys.argv:
        raise ValueError('Companion marketplace release missing')
    directory=read(market/'index.html')
    links=re.findall(r'href="operation.html\?id=([^"]+)"', directory)
    require(len(links)==298 and set(links)==ids,'missing or duplicate operation links')
    offers=json.loads(read(site/'pilots/offers.json'))
    price={r['id']:r['usd_cents'] for r in offers['offers']}
    require(price=={'rfq-brief':900,'supplier-shortlist':2900,'quote-comparison':4900},'pilot prices changed')
    require(offers['status']=='request_only' and offers['x402']['enabled'] is False,'review pilot terms')
    snapshot=json.loads(read(site/'first-cent/snapshot.json'))
    require(snapshot['planned_price']==dict(amount_atomic='10000',asset='USDC',decimals=6,basis='per_document')
            and snapshot['due_now_atomic']=='0' and snapshot['checkout_enabled'] is False and snapshot['paid'] is False
            and snapshot['submitted'] is False and snapshot['payment_requirements'] is None,'review payment terms')
    messages=[dict(id=1,method='initialize',params=dict(protocolVersion='2025-06-18',capabilities={},clientInfo=dict(name='catalog-check',version='1'))),dict(method='notifications/initialized')]
    calls=[('agentnet.checkout','document_extract')]+[(tool,op['id']) for op in ops for tool in ('agentnet.describe','agentnet.price')]
    for i,(tool,key) in enumerate(calls,2):
        messages.append(dict(id=i,method='tools/call',params=dict(name=tool,arguments=dict(offer=key))))
    data=''.join(json.dumps(dict(jsonrpc='2.0',**m))+'\n' for m in messages)
    proc=subprocess.run([sys.executable,'-B','-X','utf8',str(ROOT/'pilots/server.py')],input=data,capture_output=True,encoding='utf8',timeout=30,check=True)
    rows=[json.loads(s) for s in proc.stdout.splitlines()]
    require([m.get('id') for m in rows]==list(range(1,len(calls)+2)),'unexpected MCP response sequence')
    def payload(row):
        r=row['result']
        require(not r.get('isError'),'tool rejected')
        return json.loads(r['content'][0]['text'])
    require(json.dumps(payload(rows[1]),sort_keys=True)==json.dumps(snapshot,sort_keys=True),'checkout drift')
    for i,op in enumerate(ops):
        key=op['id']
        detail,terms=map(payload,rows[2+2*i:4+2*i])
        require(detail['operation']==op and op['live'] is False and op['payable'] is False,key+' release review required')
        for response in (detail,terms):
            require(response['id']==key and response['status']==op['status'] and response['checkout_available_here'] is False
                    and response['proposed_usd_cents']==price.get(key),key+' metadata drift')
        if op['status']!='Planned':
            page=read(market/(key+'.html'))
            require(op['status'] in page and key in page and 'agentnet.describe' in page,key+' missing service details')
    print('PASS 298 directory links, 23 product IDs, 596 MCP descriptions/prices and one unpaid review')

if __name__=='__main__':
    verify(Path(sys.argv[1]).resolve())
