# Inspect a one-cent document offer

Run `python3 review_checkout.py` from the repository root. On Windows run `py -3.12 review_checkout.py`. The standard library client starts our local server, negotiates MCP over stdio, and makes one read-only tool call. A nonzero exit means you should inspect the response before relying on this example.

## Find the offer by name

From the repository root, run one command with a public search term. The example does not need a wallet, a document or an API key.

**macOS and Linux**

```sh
python3 review_checkout.py --discover invoice
```

**Windows PowerShell**

```powershell
py -3.12 review_checkout.py --discover factura
```

Try `invoice`, `factura`, `fatura`, `facture`, `Rechnung` or `发票`. Each example should lead to the same English JSON review. A broader query such as `document` also matches other services.

The client reads `tools/list` and uses the offer IDs allowed by the checkout tool. It pages through `agentnet.discover` until it finds an eligible ID, then compares `agentnet.describe`, `agentnet.price` and `agentnet.checkout`. An unknown term or inconsistent terms stop the example with a nonzero exit. Run `python3 test_review_checkout.py` to exercise the discovery checks.

| Response field | Expected value | Meaning |
| --- | --- | --- |
| `id` | `document_extract` | Selected by ID even when other results rank higher |
| `planned_price.amount_atomic` | `"10000"` | Proposed 0.01 USDC per document |
| `due_now_atomic` | `"0"` | Nothing is due for review |
| `checkout_enabled` | `false` | Stop before payment |
| `accepts_documents_over_mcp` | `false` | Keep documents out of tool arguments |

If you already know the offer ID, omit `--discover` for the single-call path below. Both paths print the same checkout JSON.

## One request after initialization

```json
{"jsonrpc":"2.0","id":2,"method":"tools/call","params":{"name":"agentnet.checkout","arguments":{"offer":"document_extract"}}}
```

Read the JSON inside result.content[0].text. A proposed price of 10000 units at six decimal places means 0.01 USDC per document. The demo returns zero due now, no payment requirements and no authorization to charge. Its browser path is relative to the companion website. Do not send a document or wallet data to this tool.

## Check how your client handles conflicting terms

A reply can contain two values for the same field, such as `"paid": true` followed by `"paid": false`. A parser that keeps the last value hides the conflict. The example stops on repeated keys in both the JSON-RPC reply and the JSON inside the tool's text block. This includes nested prices and keys written with Unicode escapes.

Run the offline regression from the repository root.

```sh
python3 -m unittest -v test_review_checkout.ReviewTest.test_ambiguous_replies
```

On Windows use `py -3.12` in place of `python3`. An `OK` result means the client rejected all five ambiguous replies. If the CLI reports `Duplicate field in MCP reply`, discard the response and check the producer before retrying. Never treat the last value as proof of payment or permission to pay.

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
