[← Network statistics](../README.md#network-statistics)

# How we count

The README is a snapshot of reviewed public records on main. It cannot see private test machines or a bank balance. The dates refer to evidence, not page views. Missing reports never establish that no sales occurred.

- [Operations](../catalog/operations.json) count each identifier once, including internal steps. [Products](../catalog/products.json) are a subset. Live operations are counted separately from sales.
- Local tests include reported isolated checks. Current end-to-end reports require a public, redacted report for the matching implementation and dependencies. Unit tests, simulations and stale reports are excluded.
- [Commerce](../catalog/commerce.json) starts at the reported baseline. Update with cumulative distinct externally funded, settled and fulfilled purchases and recognized platform revenue net of refunds, in millionths of USD. Exclude test transactions, internal transfers and supplier proceeds. This is not profit. Use coverage `unknown` for unavailable data, or `reconciled` with an ISO date and a public aggregate HTTPS reference. Never post customer records.

## Publish an update

Use a reviewed change to main. Update the existing operation in place. Allowed statuses are Planned, Request only, Local tests, Live free, Live paid, Suspended and Retired. Only live states set `live` to true. Only Live paid sets `payable` to true.

For end-to-end results, add a lowercase full `sha256` of the versioned implementation and dependency manifest to the row. Add an `evidence` object containing the identical `sha256`, `result` (canonical or production), `end_to_end` (true), `date` (YYYY-MM-DD) and `report` (public HTTPS URL). Live entries require production evidence with `public_readback` true. Paid entries also require `settled`, `delivered`, `receipt` and `reconciled` true. On change, withdraw stale evidence and downgrade status until reverified. Report review belongs to the publisher. The renderer checks structure, not remote assertions.

Run `python3 refresh.py` then `python3 check.py`. Commit the inputs and regenerated pages together. If only inputs land, the refresh workflow regenerates the pages on main. No production credentials or payment instructions belong here.
