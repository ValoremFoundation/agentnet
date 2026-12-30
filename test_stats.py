"""Exercise synthetic transitions in memory. No production claims or requests."""
from refresh import read, summarize

rows = read('catalog/operations.json')['operations']
products = read('catalog/products.json')
money = dict(as_of='2026-12-29',coverage='unknown')
r = next(r for r in rows if r['id']=='document_extract')
r.update(status='Live paid',live=True,payable=True,sha256='a'*64)
r['evidence']=dict(result='production',end_to_end=True,public_readback=True,
                   date='2026-12-29',report='https://example.org/test',sha256='a'*64,
                   settled=True,delivered=True,receipt=True,reconciled=True)
def run():
    return summarize(rows,products,money)
assert run()[1]['Live paid']>=1 and 'Unknown' in run()[0]
for bad in [dict(result='canonical'),dict(sha256='b'*64),dict(receipt=False),dict(public_readback=False)]:
    saved=r['evidence']
    r['evidence']={**saved,**bad}
    try:
        run()
    except ValueError:
        pass
    else:
        raise AssertionError('Unsafe promotion')
    r['evidence']=saved
money.update(coverage='reconciled',external_fulfilled=1,verified_revenue_usd_micros=10000,reference='https://example.org/test')
assert '$0.01' in run()[0]
r.update(status='Suspended',live=False,payable=False)
assert run()[1]['Suspended']>=1
print('PASS | promotion, unknown totals, four rejected claims, one cent and suspension')
