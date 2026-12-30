import { test } from 'node:test';
import assert from 'node:assert/strict';
import { spawnSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
const client=fileURLToPath(new URL('inspect-offer.mjs',import.meta.url));
for(const [offer,cents] of [['document_extract',null],['rfq-brief',900],['supplier-shortlist',2900],['quote-comparison',4900],['json_validate',null]]){
  test(offer,()=>{
    const r=spawnSync(process.execPath,[client,offer],{encoding:'utf8',timeout:20000});
    assert.equal(r.status,0,r.stderr);
    const view=JSON.parse(r.stdout);
    assert.equal(view.offer,offer);
    assert.equal(view.proposed_usd_cents,cents);
    if(offer==='document_extract')assert.equal(view.review.paid,false);
    else assert(!view.review);
  });
}
test('unknown IDs cannot fall back to checkout',()=>{
  const r=spawnSync(process.execPath,[client,'unknown_987'],{encoding:'utf8',timeout:20000});
  assert.equal(r.status,1);
  assert.equal(r.stdout,'');
});
