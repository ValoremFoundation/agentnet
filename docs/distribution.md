# Discovery and acquisition plan

## Connector listing draft

**AgentNet · Explore business services**

Find a service by task, inspect the information it needs and check whether it is planned, locally testable or available by request. Try asking “Which fields should I check before entering an invoice?” or “What should a supplier confirm before I request a quote?”

This draft covers read-only discovery. The [local MCP example](agent-start.md) runs over stdio. It does not establish a hosted connector, directory approval, customer account or payment channel.

## Distribution checklist

- Offer a small search and describe surface. Return a short page of relevant operations with stable IDs. Allow detailed schemas on demand. Never load all 298 entries into every conversation.
- Before submission, verify the hosted endpoint from an independent client. Document scopes, authentication, revocation, support, retention, deletion and privacy. Redact document bodies, authorization headers, wallet data and signed proofs. Provide synthetic reviewer examples.
- Recheck [OpenAI platform guidelines](https://developers.openai.com/plugins/plugin-guidelines), [Claude remote connections](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) and the [Anthropic directory policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy). Keep restricted connector surfaces free of checkout, commercial redirects and upsells. Review the separate direct service against the [x402 documentation](https://docs.x402.org/introduction).
- Publish no directory badge before acceptance. Record approved client, server version, review date and tested scopes. A failed connector must leave the local checker available.

## Three voluntary entry paths

| Audience and public workflow example | Page and offer | Testable next step |
|---|---|---|
| [Invoice automation builders](https://n8n.io/workflows/20743-extract-and-validate-invoice-data-with-openai-google-sheets-and-gmail/) | /market/accounts-payable.html | Check one sample invoice, review missing fields, inspect JSON and compare the total before posting. |
| [Teams processing batches](https://community.n8n.io/t/invoice-automation-in-n8n-extract-data-from-many-invoices-at-once-into-google-sheets-workflow-included/306896) | /explore/en/#batch | Compare exceptions across sample documents. Keep originals local. |
| [Spreadsheet workflow builders](https://community.make.com/t/parse-google-sheets-twice-combine-bundles-and-output-text/56129) | /market/developers.html | Inspect stable field names, repeat a free review and compare results before integrating. |

These sources suggest use cases. They establish no purchase intent, endorsement or permission to contact anyone. Start with voluntary discovery and a useful result before optional signup. No external submission or outreach is part of this kit.

## Measure without collecting documents

After consent and an approved analytics integration, compare unique visits, checks completed, useful results, review opens, voluntary signups and provider intake by language, source and page. Keep unknown attribution separate. Measure the fraction advancing at each step using the preceding step as denominator. A missing or zero denominator is unavailable. Do not infer payment from clicks. Join settlement, delivery, receipt, refund and contribution only in restricted order accounting. Publish aggregates only after reconciliation.
