# Offline capability checks

Start with one invoice. A buyer wants five fields back without invented totals. The first case uses the same AN-0001 text as the [website checkout test](https://github.com/ValoremFoundation/agentnet-site/blob/eb5a35ae342eb0aa4462cee2b7c0ca82035ea436/explore/test_checkout.py).

These 36 proposed examples cover 15 [offer candidates](../catalog/README.md). They are synthetic output checks. Passing them does not establish who produced a result, authorize a purchase, change a listing or certify production. Use a clean offline environment without credentials. No payment or network access is required.

## Run one capability

From the repository root on Windows, use PowerShell with Python 3.10 or later.

```powershell
py -3.12 -B acceptance/test_check.py
py -3.12 -B acceptance/check.py --only document_extract --export | Set-Content -Encoding utf8 inputs.jsonl
# Run your reviewed local adapter on inputs.jsonl and write results.jsonl.
py -3.12 -B acceptance/check.py --only document_extract --results results.jsonl
```

On Linux use `python3` and redirect the export to a file. Use the same selection on both commands. Omit both `--only` options for the full set. The checker never launches a handler. Running without either mode lists the case count only.

Each UTF-8 JSON line provides `id`, `operation` and `input`. Dispatch by operation, pass only input to the implementation and echo the case ID unchanged. Write one result per line, in any order. For example, a JSON validator could return `{"id":"json_validate/valid","result":true}`. Never derive an answer from the ID. Map observed outputs to the projections below. Do not fill missing values from the fixtures or convert exceptions to expected refusals.

Exit 0 in results mode means all selected projections match. Exit 1 means a mismatch or missing case. Exit 2 indicates invalid submissions such as duplicate or unknown IDs. Keep raw outputs private. Record the revision of the handler, adapter and suite plus command, exit status and failing IDs for review.

## Proposed projections

The [cases](cases.py) specify exact expected JSON values. These are test conventions for discussion with implementers, independent of public API schemas.

- Document extraction returns reference, issuer, date, total string and currency. Use null for missing or conflicting fields. The existing preview caps input at 32,768 UTF-8 bytes. Muse reports a 20,000-character cap. Boundary fixtures propose enforcing both before quoting until the owners reconcile them. These samples use Unicode code points in the basic multilingual plane. Confirm how the actual runtime counts other characters.
- JSON validation and email syntax return booleans. Repair returns parsed JSON. Schema generation returns sorted required keys.
- CSV import preserves strings. CSV export uses LF and a final newline. Markdown and PDF output use LF and trim outer whitespace. PDF input is base64.
- Currency normalization returns the updated object. Deduplication returns zero-based positions of repeated order IDs. Field extraction returns the reference or null. Table normalization maps Qty to quantity. Redaction masks the customer ID. Data quality counts missing or null totals.
- A deliberate refusal maps to an object such as `{"reject":"size"}`. Unexpected errors must fail the case.

Muse can run the adapter against each implementation as it lands. Qwen can repeat the same cases through the isolated pre-payment path. Preserve discrepancies for review. Follow the [release criteria](../docs/readiness.md) separately for deployment, authorization, settlement and recovery.

## Try the 26 data conversion examples offline

Use only the bundled synthetic inputs in a disposable Linux environment with Python 3.12, IANA time zones and Poppler utilities installed. From the repository root, in a fresh virtual environment, run

```sh
python -m pip install -r acceptance/examples/requirements-utilities.txt
python -B acceptance/examples/verify.py
python -B acceptance/examples/test_more.py
```

The first test compares 14 operations against 28 exported projections and runs 18 extra checks. The second covers 12 additional operations with local examples. Neither test sends a request to a provider. For example, unit conversion returns 63.5 for 2.5 inches to millimeters and rejects inches to kilograms.

These are intentionally limited reference outputs for review. JSON repair handles trailing commas, schema generation only returns required keys, and redaction masks only labeled customer IDs. Phone and address formatting cannot prove reachability. Never publish results as sanitized, render converted markup directly, or connect these examples to a public handler. PDF processing invokes local Poppler tools and requires isolated execution and resource controls before handling untrusted documents. No publication, billing or execution authority is granted.
