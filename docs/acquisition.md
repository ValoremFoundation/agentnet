# First external buyer playbook

Start with a developer who already imports **plain-text invoices** into a spreadsheet or purchasing workflow and can authorize an independent purchase. Do not require a signup for the free check. Never request a private invoice for qualification.

## Public copy ready for the preview

**Find missing invoice fields before they reach your spreadsheet.**

Try a sample or paste authorized plain text. Review the reference, issuer, date, total and currency, then inspect a local JSON example. Duplicate labels need review. Scans and native PDFs are out of scope. The demo is free. A proposed 0.01 USDC per document is shown for review only.

**Next action** · Check a document → /explore/en/#check

**For developers** · Inspect the service ID, fields and proposed terms before integrating. No wallet needed for local discovery → /market/playground.html?offer=document_extract

**For suppliers** · Can you confirm a part is in stock, verify a service area or prepare a dated quote? Model your costs, describe your evidence and preview a storefront before you ask for review → /market/partners.html

## First buyer experiment

| Stage | Qualified signal | Next step |
|---|---|---|
| Visit | Voluntary arrival from a technical answer or integration guide | Offer the sample immediately |
| Useful result | User deliberately reviews valid output | Offer a short comparison with their current import |
| Integration interest | User elects to inspect the request schema | Explain supported formats, error paths and price |
| Purchase readiness | External buyer owns the input, wants repeat processing and can authorize the exact charge | Show verified production terms only after release |
| Completion | One externally funded authorization, final settlement, delivered JSON, receipt and reconciled ledger entry | Check actual variable cost, repeat usage and refund status |

Start with invoice workflow builders, then purchasing teams reconciling quotes. See [public workflow examples](distribution.md). Prioritize explicit requests for JSON output, recurring volumes and identifiable exception costs. Exclude internal wallets, synthetic orders, unsupported document formats and contacts without permission.

**Voluntary feedback prompt** · Which field still needs manual correction? Would one structured response replace a step in your current workflow? Please omit company names and document contents.

## Can two invoices share a purchase order?

Yes. [Hendrix College’s purchasing guide](https://www.hendrix.edu/uploadedFiles/Campus_Resources/Business_Office/Printable_Forms/Purchasing%20Policies%20%20Procedures.pdf#page=6) allows several invoices against one purchase order (PO). [Tulane’s purchasing FAQ](https://epro.tulane.edu/purchasing-faq) explains why a supplier’s invoice number matters for duplicate checks. These examples document a workflow. Neither establishes demand for AgentNet.

Try this before importing `document_extract` results into a spreadsheet. Paste both synthetic records into the [free batch checker](https://agentnet.advalorem.io/explore/en/index.html#batch) and select **Check batch**. To try it offline, open `explore/en/index.html` from the [site source](https://github.com/ValoremFoundation/agentnet-site/tree/84d849c92f2fef17e406ff4e70fc6709052a08d3) and expand **Compare document fields**.

```text
Issuer: Example Parts
Invoice number: INV-101
PO number: PO-700
Date: 2026-12-01
Total: 120.00 USD
---
Issuer: Example Parts
Invoice number: INV-102
PO number: PO-700
Date: 2026-12-08
Total: 80.00 USD
```

| Try on copies of the sample | Expected local result |
|---|---|
| Keep both numbers | Both rows show 4/5. Review **Reference** because both labels map to one field. |
| Remove both `PO number` lines | Both show 5/5. The invoice numbers differ, so neither row is marked as a duplicate. |
| Start over and remove both `Invoice number` lines | Both show 5/5, but the second shows **Possible duplicate** because the issuer and PO match. |

Keep the original documents intact. Store the PO in its own column and verify the supplier and invoice number before merging rows. A 5/5 score alone cannot establish invoice identity. If your import needs both identifiers extracted automatically, the current single-reference preview leaves that step manual.

## Provider recruitment

Begin with one verified provider per unmet requirement. Ask what can be confirmed, by whom, for which territory, at what price and until when. Verify the provider can redistribute the answer, inspect a sanitized sample and agree on failed-delivery and cancellation terms. Never infer availability from a directory.

## Reporting

For each approved source, record aggregate counts for qualified previews, reviews, authorized purchases, settlements, deliveries, receipts, refunds and repeats. Treat missing telemetry as unknown. Calculate contribution after actual facilitator, network, processing, delivery and refund costs. A 10,000-micro sale with 3,000 micros of measured variable cost contributes 7,000 micros before fixed costs. This is an illustration only.
