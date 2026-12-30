// Node 20+ and Python 3. Local MCP stdio only. No document or wallet input.
import { spawn } from 'node:child_process';
import { createInterface } from 'node:readline';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';

const path = fileURLToPath(new URL('./pilots/server.py',import.meta.url));
const windows = process.platform === 'win32';
const server = spawn(windows?'py':'python3',windows?['-3',path]:[path],{stdio:['pipe','pipe','inherit']});
const lines = createInterface({input:server.stdout})[Symbol.asyncIterator]();
const timer = setTimeout(()=>server.kill(),15000);
let id=0;
function send(message){
  server.stdin.write(JSON.stringify({jsonrpc:'2.0',...message})+'\n');
}
async function rpc(method,params){
  send({id:++id,method,params});
  const line=await lines.next();
  assert(!line.done,'No response from the local Python server');
  const reply=JSON.parse(line.value);
  assert(reply.id===id && reply.jsonrpc==='2.0' && !reply.error,'Check the operation ID or server version');
  return reply.result;
}
async function inspect(){
  const offer=process.argv[2]??'document_extract';
  assert(/^[a-z0-9_-]{1,100}$/.test(offer),'Use an operation ID');
  const protocolVersion='2025-06-18';
  const init=await rpc('initialize',{protocolVersion,capabilities:{},clientInfo:{name:'local-inspector',version:'1'}});
  assert.equal(init.protocolVersion,protocolVersion);
  send({method:'notifications/initialized'});
  const list=await rpc('tools/list',{});
  async function read(name){
    const tools=list.tools.filter(t=>t.name===name);
    assert.equal(tools.length,1);
    assert.equal(tools[0].annotations.readOnlyHint,true);
    const result=await rpc('tools/call',{name,arguments:{offer}});
    assert(!result.isError && result.content.length===1 && result.content[0].type==='text');
    const data=JSON.parse(result.content[0].text);
    assert.equal(data.id,offer);
    return data;
  }
  const detail=await read('agentnet.describe');
  const price=await read('agentnet.price');
  assert.equal(detail.operation.id,offer);
  assert.equal(detail.operation.live,false);
  assert.equal(detail.operation.payable,false);
  assert.equal(detail.status,price.status);
  assert.equal(detail.proposed_usd_cents,price.proposed_usd_cents);
  for(const item of [detail,price])assert.equal(item.checkout_available_here,false);
  const view={offer,status:detail.status,proposed_usd_cents:price.proposed_usd_cents,mode:'local_only'};
  if(offer==='document_extract'){
    const checkout=await read('agentnet.checkout');
    for(const item of [detail,price,checkout]){
      assert.deepEqual(item.planned_price,{asset:'USDC',amount_atomic:'10000',decimals:6,basis:'per_document'});
      assert.equal(item.payment_requirements,null);
    }
    assert.equal(checkout.mode,'review_only');
    assert.equal(checkout.due_now_atomic,'0');
    for(const key of ['paid','submitted','checkout_enabled','accepts_documents_over_mcp'])assert.equal(checkout[key],false);
    view.review=checkout;
  }
  console.log(JSON.stringify(view,null,2));
}
try {await inspect()}
catch(e){console.error(e.message);process.exitCode=1}
finally {clearTimeout(timer);server.stdin.end();server.kill()}
