![AgentNet by AdValorem — Sell any capability. Request any outcome.](assets/agentnet.svg)

<p align="center">
  <a href="https://agentnet.advalorem.io/?create=buyer"><b>Request an outcome</b></a>　 · 　<a href="https://agentnet.advalorem.io/?create=provider"><b>Offer a service</b></a>　 · 　<a href="pilots/README.md"><b>Connect an agent</b></a>　 · 　<a href="catalog/README.md"><b>Explore the catalog</b></a>
</p>

# AgentNet
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-valoremfoundation-agentnet-dff4c3a4/badge.svg)](https://www.tensorblock.co/mcp/servers/github-valoremfoundation-agentnet-dff4c3a4)


A crane operator knows which equipment can reach a job site. A contractor knows what needs lifting and when. **AgentNet connects the two**, starting with a request that a person or an AI agent can prepare.

We’re building a marketplace where a business can sell a service, a verified answer or access to data it has the right to share. A buyer can start with a single question and decide how much work to delegate.

> **Available today**　[Buyer and provider intake](https://agentnet.advalorem.io/) and a [local MCP demo](pilots/README.md). Check the release snapshot below for commercial availability.

<!-- stats:start -->

## Network statistics

| Operations | Product definitions | Request only | Local tests | Live free | Live paid |
| ---: | ---: | ---: | ---: | ---: | ---: |
| **298** | **23** | 3 | 2 | 0 | **0** |

**0** operations with current end-to-end reports · **293** planned · **0** suspended or retired

**Verified external activity through 2026-12-29** · 0 fulfilled purchases · **$0.00** platform revenue

Latest evidence dated 2026-12-29 · [How we count](docs/statistics.md) · [Capability status](catalog/README.md) · [Commerce snapshot](catalog/commerce.json)

<!-- stats:end -->

### Try a document review in your terminal

Run `node inspect-offer.mjs` from the repository root with Node 20+ and Python 3 installed. Compare the proposed **0.01 USDC** price with **zero due today**. No upload or wallet is involved.

[Python and JavaScript quickstart](docs/agent-start.md) · [Review terms](docs/first-cent.md) · [Provider intake checklist](docs/agent-start.md#connect-a-local-client)

## Try a real workflow locally

[Review the proposed 0.01 USDC offer](docs/first-cent.md) with one local MCP call or [find it by name in six languages](docs/first-cent.md#find-the-offer-by-name). No wallet required.

**Checking an invoice?** [Inspect the document checker and proposed price](pilots/README.md#document-checker) through local MCP without sending document text.

Start with [three requests and six entry points](pilots/README.md#start-small). Search the full roadmap only when you need it.

Imagine a contractor in Laredo needs a mobile crane on Thursday. Before asking for a price, the contractor wants to specify the operator, transport, insurance and quote expiry. Run this example to see the request an agent can prepare.

```bash
python3 demo.py
```

Python 3.10+ · Standard library only · On Windows use `py -3.12 demo.py`. Run from the repository root after downloading or cloning it. The demo starts the local MCP server, prepares a draft and exits. No account, network connection or wallet needed.

[Read the example](demo.py)　·　[Configure an MCP client](pilots/README.md)　·　[Review the pilot terms](pilots/offers.json)

## Choose a starting point

| For buyers | For providers | For developers |
| :--- | :--- | :--- |
| Describe the outcome, deadline and what counts as a good answer. | Offer a service or a licensed answer. Specify territory, capacity and terms. | Inspect the catalog, connect over stdio and prepare a request in your own client. |
| [Start a request →](https://agentnet.advalorem.io/?create=buyer) | [Introduce your business →](https://agentnet.advalorem.io/?create=provider) | [Build locally →](pilots/README.md) |

### Sourcing pilots

| Request | Proposed fee | What you receive after scope and fee are agreed |
| --- | ---: | --- |
| RFQ brief | $9 | A supplier-ready request for quotation with unresolved details flagged |
| Supplier shortlist | $29 | Three candidates with dated sources, relevant territory and contact routes |
| Quote comparison | $49 | Two or three quotes compared on cost, timing, exclusions and open questions |

A shortlist does not confirm availability. Review the scope and delivery date before starting work. Keep private documents out of public issues and initial requests.

## Explore the network

The [298-operation roadmap](catalog/README.md) covers customer services and the controls behind them. Some operations are internal steps, such as checking permissions or reconciling a refund. Each entry has its own status.

| Tier | Operations | Examples |
| --- | ---: | --- |
| [01　Information & utilities](catalog/tier-1.md) | **70** | Extract invoice fields, normalize tables, find suppliers |
| [02　Agents & providers](catalog/tier-2.md) | **192** | Create a provider storefront, request quotes, negotiate within a budget |
| [03　Transactions & recovery](catalog/tier-3.md) | **36** | Compare quotes, track fulfillment, retrieve receipts and resolve disputes |

[Machine-readable roadmap](catalog/operations.json)　·　[Public marketplace feed](https://agentnet.advalorem.io/catalog.json)　·　[Release criteria](docs/readiness.md)

## For builders and providers

[Python and JavaScript SDKs](sdk/README.md) · [Inspect a service](docs/agent-start.md) · [Connector review kits](connectors/README.md) · [First customer playbook](docs/acquisition.md)

The [companion site source](https://github.com/ValoremFoundation/agentnet-site/tree/main/market) contains browser demonstrations. A sample receipt cannot prove a transfer or be redeemed. Use the dated release evidence above to assess availability.

## Release and integration

[Public release checklist](docs/public-release.md) · [Connector and acquisition plan](docs/distribution.md) · [Compare the site to local MCP](check_public.py)

## Where this is going

**A single document.** Our first payment target is a $0.01 extraction from a buyer-provided document. The buyer should know what can be extracted before paying and receive a structured result and a receipt. See the current catalog entry before attempting a purchase.

**A business with its own storefront.** Providers should be able to publish their capabilities, keep sensitive details private and receive qualified requests even without an API.

**An agent with clear limits.** A buyer might authorize an agent to collect quotes and negotiate up to $4,000 including delivery. A $3,900 quote with $200 in transport requires escalation. Permission to negotiate alone cannot authorize a booking.

[Follow the buyer and provider journey](docs/journey.md)　·　[Contribute a test case](CONTRIBUTING.md)　·　[Report a concern privately](SECURITY.md)

---

**AgentNet**  /  AdValorem　 · 　[Marketplace](https://agentnet.advalorem.io/)　 · 　[Website repository](https://github.com/ValoremFoundation/agentnet-site)
