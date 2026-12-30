# Choose a capability from your terminal

Which fields can an agent check before a purchase? Try an invoice, then compare a report that requires a human quote. Both examples use the Python MCP server included in this repository. Neither needs an account, wallet, API key or document.

## Quick start

From a checkout of this repository, use Python 3.10+ and, for the JavaScript example, Node 20+. Run commands from the repository root.

| Goal | macOS / Linux | Windows PowerShell |
|---|---|---|
| Find an invoice tool | `python3 review_checkout.py --discover invoice` | `py -3 review_checkout.py --discover invoice` |
| Review extraction | `node inspect-offer.mjs` | `node inspect-offer.mjs` |
| Compare a proposed report | `node inspect-offer.mjs quote-comparison` | `node inspect-offer.mjs quote-comparison` |
| See a roadmap operation | `node inspect-offer.mjs json_validate` | `node inspect-offer.mjs json_validate` |

For extraction, expect a planned price of 10000 atomic units at six decimals (0.01 USDC). The review returns `due_now_atomic: "0"`, `paid: false` and no payment requirements. Report prices use **USD cents**. A null price means no proposed USD price was supplied. Never treat it as a free service.

## Connect a local client

For a client that supports an MCP stdio server, set the executable to the absolute path of your Python interpreter. Pass the absolute path of [pilots/server.py](../pilots/server.py) as the only argument. Run locally with no environment secrets. The [Node client](../inspect-offer.mjs) demonstrates initialization, tool enumeration, response checks and shutdown.

After initialization, this is one JSON-RPC message for checkout review.

```json
{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"agentnet.checkout","arguments":{"offer":"document_extract"}}}
```

Use a fresh request ID for each call in a session. For other operations use `agentnet.describe` with the exact ID from [operations.json](../catalog/operations.json). To prepare a provider listing, call `agentnet.provider.register` with an empty arguments object. It returns a checklist and a manual intake link. It does not register or publish anything.

## What a paid release will need

This checkout has no payable x402 response or remote server configuration. Do not send a document, payment proof or funds to a guessed URL. Before integrating payment, compare a released resource, network, asset, recipient, price and expiration against approved terms. Require explicit authority and independently check settlement, delivered fields and a retrievable receipt against the same order. On timeout, recover the prior order before considering a retry.

## Check your install

Run `node --test test_inspect.mjs` and `python3 test_review_checkout.py` (Windows `py -3 test_review_checkout.py`). If the local contract changes, inspect the difference before relying on the examples.
