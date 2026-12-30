[← AgentNet](../README.md) / Release criteria

# What qualifies as live?

The public index records design scope. Clients should use [current marketplace discovery](https://agentnet.advalorem.io/llms.txt) for availability. No payment configuration ships in this repository.

| Milestone | Evidence required before promotion |
| --- | --- |
| Public operation | A clean client can discover the deployed version and perform the documented action with the right permissions. |
| Paid offer | An eligible buyer sees exact terms before approval. An authorized payment settles once, delivers the promised result and produces a verifiable receipt. |
| Provider service | The provider authorizes the listing and terms. The service area, permission to distribute data and availability are independently checked. |
| Recovery | Timeouts, duplicate requests, interrupted delivery and refunds reconcile without duplicate effects. Cross-tenant access fails. |
| Release | Website, MCP, API and published terms agree. Record a dated, redacted test and a rollback path for the exact release. |

## First payment target

The proposed document extraction service would return structured fields from customer-authorized text. Missing values stay unknown. Unsupported input should be rejected before charging. A successful dry run cannot establish a live charge.

The initial target is 0.01 USDC on Base. USDC and STRK on Starknet are separate integration candidates. Each network and asset needs independent confirmation of recipient, precision, fees, settlement and recovery. Do not transfer funds using historical metadata.

## Incremental rollout

Validate each offer independently. A failed check should remove only affected claims and dependent operations. Update the machine index, human catalog, status counts and tests in the same change. Use synthetic examples in public evidence. Do not publish customer data, authorization headers or payment proofs.
