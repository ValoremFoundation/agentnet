"""Run an offline checkout review over MCP stdio. Never sends a document or signs a payment."""
from pathlib import Path
import json
import subprocess
import sys

def review():
    messages = [
        {"id":1, "method":"initialize", "params":{"protocolVersion":"2025-06-18",
         "capabilities":{}, "clientInfo":{"name":"first-cent-review","version":"1"}}},
        {"method":"notifications/initialized"},
        {"id":2, "method":"tools/call", "params":{"name":"agentnet.checkout",
         "arguments":{"offer":"document_extract"}}}
    ]
    payload = "".join(json.dumps(dict(jsonrpc="2.0", **m))+"\n" for m in messages)
    proc = subprocess.run([sys.executable, str(Path(__file__).resolve().parent/'pilots/server.py')],
                          input=payload, capture_output=True, text=True, timeout=10, check=True)
    replies = [json.loads(line) for line in proc.stdout.splitlines()]
    if [r.get('id') for r in replies] != [1,2] or replies[0]['result']['protocolVersion']!='2025-06-18':
        raise ValueError('Unexpected MCP response')
    result = json.loads(replies[1]['result']['content'][0]['text'])
    if (result['id']!='document_extract' or result['mode']!='review_only'
        or result['planned_price']!={'asset':'USDC','amount_atomic':'10000','decimals':6,'basis':'per_document'}
        or result['due_now_atomic']!='0' or result['payment_requirements'] is not None
        or any(result[k] is not False for k in ('checkout_enabled','submitted','paid','accepts_documents_over_mcp'))):
        raise ValueError('Unexpected terms. Stop and inspect the release before proceeding.')
    return result

if __name__=='__main__':
    print(json.dumps(review(),indent=2))
