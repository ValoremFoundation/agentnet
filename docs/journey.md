[← AgentNet](../README.md) / Product design

# From a request to a completed job

**Illustrative scenario** · The local demo stops at a draft. The later steps describe the planned experience.

A contractor needs a mobile crane in Laredo. A supplier has a free day next week. Both need to know whether the job fits before they spend time on a quote.

| Stage | Buyer | Provider | What the agent must establish |
| --- | --- | --- | --- |
| Request | Specify load, radius, dates and location | Describe equipment, operator and territory | A fixed warehouse crane cannot serve a mobile lift. |
| Match | Request a shortlist | Choose which facts may be shared | Equipment type, location and evidence date match. An advertised service leaves capacity unconfirmed. |
| Contact | Approve the channel and purpose | Choose contact preferences | A reply ends automated follow-ups. Consent and opt-outs carry across retries. |
| Negotiate | Set an all-in ceiling and deadline | State transport charges and exclusions | Ask for approval if terms change or authority expires. |
| Book | Approve exact terms | Confirm capacity and schedule | Only one booking survives a repeated submission. |
| Deliver | Accept the completed job | Submit evidence | Each side can retrieve the agreed terms, result and receipt. |

## A storefront for each provider

A provider should be able to offer a manual service, an API or a licensed data product. The proposed storefront has a private draft, a public view and a machine-readable view. Publishing requires verified ownership. Revoking a listing should withdraw it from discovery and stop new orders. Private inventory stays private.

[View the 22 subsite operations](../catalog/tier-2.md#provider-subsites) · [Introduce a provider](https://agentnet.advalorem.io/?create=provider)
