"""Build the public snapshot from reviewed repository inputs. No network or credentials."""
from collections import Counter
from pathlib import Path
from datetime import date
import json
import re
import sys

ROOT = Path(__file__).resolve().parent
PAGES = ['README.md', 'catalog/README.md'] + [f'catalog/tier-{i}.md' for i in (1, 2, 3)]
STATES = {
    'Live free': 'Public execution verified without a fee.',
    'Live paid': 'Externally payable with verified delivery and receipt.',
    'Request only': 'Submit a pilot request for review.',
    'Local tests': 'Reported isolated tests. No public execution implied.',
    'Planned': 'In scope, awaiting public release evidence.',
    'Suspended': 'Withdrawn from use.',
    'Retired': 'No longer offered.'
}

def require(condition, reason):
    if not condition:
        raise ValueError(reason)

def read(name):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))

def summarize(rows, products, money):
    by_id = {r['id']:r for r in rows}
    require(len(rows) == len(by_id) == 298, 'Expected 298 distinct operations')
    require(Counter(r['tier'] for r in rows) == {1:70, 2:192, 3:36}, 'Tier mismatch')
    require(len(products)==len(set(products)) and set(products)<=by_id.keys(), 'Invalid product list')
    verified = 0
    for r in rows:
        k, status = r['id'], r['status']
        require(status in STATES and re.fullmatch('[a-z0-9_-]+', k), 'Unknown state or ID')
        live = status in ('Live free', 'Live paid')
        require(r['live'] is live and r['payable'] is (status=='Live paid'), k+' inconsistent flags')
        proof = r.get('evidence')
        if live or proof is not None:
            require(isinstance(proof,dict) and proof.get('result') in
                    ('canonical','production'), k+' needs evidence')
            require(re.fullmatch('[a-f0-9]{64}',r.get('sha256','')) and
                    r['sha256']==proof.get('sha256'), k+' stale fingerprint')
            require(re.fullmatch('https://[^\\s]+',proof.get('report','')), k+' missing public report')
            date.fromisoformat(proof['date'])
            require(proof.get('end_to_end') is True, k+' incomplete tests')
            if live:
                require(proof['result']=='production' and proof.get('public_readback') is True,k+' missing readback')
                if r['payable']:
                    require(all(proof.get(f) is True for f in ['settled','delivered','receipt','reconciled']),k+' payment incomplete')
            if status=='Local tests' or live:
                verified += 1
    c=Counter(r['status'] for r in rows)
    require(money['coverage'] in ['reported_baseline','reconciled','unknown'],'Invalid coverage')
    when=date.fromisoformat(money['as_of']).isoformat()
    sales,usd='Unknown','Unknown'
    if money['coverage']!='unknown':
        n,m=money['external_fulfilled'],money['verified_revenue_usd_micros']
        require(type(n) is int and n>=0 and type(m) is int and m>=0,'Invalid totals')
        if money['coverage']=='reported_baseline':
            require((n,m)==(0,0) and when=='2026-12-29','Baseline cannot claim sales')
        else:
            require(re.fullmatch('https://[^\\s]+',money['reference']),'Missing aggregate report')
        sales=f'{n:,}'
        usd=f'${m//1000000:,}.{m%1000000:06d}'.rstrip('0')
        usd=usd.ljust(usd.index('.')+3,'0')
    latest=max([when]+[r['evidence']['date'] for r in rows if r.get('evidence')])
    table=f"""## Network statistics

| Operations | Product definitions | Request only | Local tests | Live free | Live paid |
| ---: | ---: | ---: | ---: | ---: | ---: |
| **{len(rows)}** | **{len(products)}** | {c['Request only']} | {c['Local tests']} | {c['Live free']} | **{c['Live paid']}** |

**{verified}** operations with current end-to-end reports · **{c['Planned']}** planned · **{c['Suspended']+c['Retired']}** suspended or retired

**Verified external activity through {when}** · {sales} fulfilled purchases · **{usd}** platform revenue

Latest evidence dated {latest} · [How we count](docs/statistics.md) · [Capability status](catalog/README.md) · [Commerce snapshot](catalog/commerce.json)"""
    return table,c

def replace(text,a,b,body):
    require(text.count(a)==text.count(b)==1 and text.index(a)<text.index(b),'Missing section')
    return text.split(a)[0]+a+'\n\n'+body+'\n\n'+b+text.split(b)[1]

def refresh(check=False):
    rows=read('catalog/operations.json')['operations']
    table,c=summarize(rows,read('catalog/products.json'),read('catalog/commerce.json'))
    pages={k:(ROOT/k).read_text(encoding='utf-8') for k in PAGES}
    pages['README.md']=replace(pages['README.md'],'<!-- stats:start -->','<!-- stats:end -->',table)
    body='| Status | Count | What you can do |\n| --- | ---: | --- |\n'
    body+='\n'.join(f'| {s} | {c[s]} | {desc} |' for s,desc in STATES.items())
    pages[PAGES[1]]=replace(pages[PAGES[1]],'## Status key','## 01',body)
    for r in rows:
        page=PAGES[1+r['tier']]
        prefix='`'+r['id']+'` | '
        require(pages[page].count(prefix)==1,'Missing tier row '+r['id'])
        require(not any(ch in r['role'] for ch in '|\r\n<>'),'Invalid role')
        pages[page]=re.sub('^'+re.escape(prefix)+'.*$',lambda _:prefix+r['status']+' | '+r['role'],pages[page],flags=re.M)
    for k,v in pages.items():
        if (ROOT/k).read_text(encoding='utf-8')!=v:
            require(not check,'Stale page '+k)
            (ROOT/k).write_text(v,encoding='utf-8')
            print('Updated',k)

if __name__=='__main__':
    refresh('--check' in sys.argv)
