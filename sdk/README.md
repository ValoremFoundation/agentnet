# AgentNet local discovery SDKs

Use a reviewed repository checkout, Python 3.12 and Node 22. No package install, API key or wallet. Keep the SDK directory alongside the local MCP example and catalog. From the repository root run `python -m sdk.example` or `node sdk/example.mjs`. On Windows use `py -3.12` for Python. The clients launch the repository's Python stdio server and never contact a remote service.

## Find a service

```python
from sdk import search, describe, document_review
page = search('invoice', limit=5)
for item in page['items']:
    print(item['id'], item['status'])
print(describe('document_extract')['preview']['fields'])
print(document_review()['due_now_atomic'])  # "0"
```

```js
import {search, describe, documentReview} from './sdk/client.mjs';
const page = await search('invoice', {limit:5});
console.table(page.items);
console.log((await describe('document_extract')).preview.fields);
console.log((await documentReview()).due_now_atomic); // "0"
```

For the full catalog use * as the query, with a limit of 1–20. Pass the returned next_offset as offset until it is null. Use only public terms. Do not include private content in a query. Treat errors, unknown IDs and unexpected terms as a stop. Null prices are unknown. The proposed 10000 USDC atomic units at six decimals are distinct from report fees in USD cents.

Run `node sdk/test.mjs` to compare the two examples and walk the catalog. A successful review never authorizes execution. These clients contain no paid retry or transaction method.
