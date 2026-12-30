# Inspect a one-cent document offer

Run `python3 review_checkout.py` from the repository root. On Windows run `py -3.12 review_checkout.py`. The standard library client starts our local server, negotiates MCP over stdio, and makes one read-only tool call. A nonzero exit means you should inspect the response before relying on this example.

## One request after initialization

```json
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"agentnet.checkout","arguments":{"offer":"document_extract"}}}
```

Read the JSON inside result.content[0].text. A proposed price of 10000 units at six decimal places means 0.01 USDC per document. The demo returns zero due now, no payment requirements and no authorization to charge. Its browser path is relative to the companion website. Do not send a document or wallet data to this tool.

## Find a different operation

| Goal | Tool | Arguments |
|---|---|---|
| Find invoice tools | agentnet.discover | `{"query":"invoice"}` |
| Inspect the result | agentnet.describe | `{"offer":"document_extract"}` |
| Compare terms | agentnet.price | `{"offer":"document_extract"}` |
| Read the current pilot scope | list_pilots | `{}` |
| Prepare a sourcing request | agentnet.preview | `{"offer":"rfq-brief","need":"Crane with operator","location":"Laredo","deadline":"Friday noon CT"}` |
| Find provider intake | agentnet.provider.register | `{}` |

For the full inventory use query * and limit 10. Pass next_offset as offset until it is null. Only call tools returned by tools/list. A roadmap ID alone cannot execute a service. See [connection setup](../pilots/README.md).

## Before a paid release

Treat a missing challenge, unexpected price or stale offer as a stop. A future commercial integration needs a verified deployment, supported network and recipient, explicit authority and a way to recover the original order. Keep the same order for retries and reconcile delivery and receipt before recording a sale. No public purchase URL is asserted by this example.
