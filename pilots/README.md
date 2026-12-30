[← AgentNet](../README.md)

# Connect a local agent

The Python server speaks MCP over stdio. It runs locally and reads the operation catalog and pilot terms. No credentials, network access or third-party dependencies are needed.

1. Download the repository or clone it. Open a terminal at the repository root.
2. Run `python3 pilots/check.py` and then `python3 demo.py`. On Windows use `py -3.12` instead of `python3`.
3. In a client with MCP stdio support, replace both paths below with absolute paths on your machine. Use forward slashes in Windows paths.

```json
{
  "mcpServers": {
    "agentnet-pilots": {
      "command": "/absolute/path/to/python3",
      "args": ["/absolute/path/to/agentnet/pilots/server.py"]
    }
  }
}
```

Use protocol version `2025-06-18`. Call `list_pilots` with `{}` to read [terms](offers.json), then call `prepare_request` with these example arguments.

```json
{
  "offer": "supplier-shortlist",
  "need": "Find three mobile crane operators. Include dated evidence of territory and equipment.",
  "location": "Laredo, Texas",
  "deadline": "Tuesday, noon Central time"
}
```

Expect a draft, a proposed fee of 2900 USD cents, a manual intake link, and both `submitted` and `paid` set to false. Review the draft before copying it to [buyer intake](https://agentnet.advalorem.io/?create=buyer). No provider is contacted by this demo. No hosted MCP endpoint or payment method is configured here.

Adapted from [Valorem Foundation’s pilot server](https://github.com/ValoremFoundation/agentnet-site/tree/main/pilots). This copy omits historical provider mappings.

## Start small

Run the same local server as above. Only the following six new names are callable, alongside the two original tools. All return local results. No credentials, live provider submissions, bookings or payments.

| Tool | Example arguments | Result |
| --- | --- | --- |
| agentnet.checkout | `{"offer":"document_extract"}` | Single-call review. Proposed price, zero due, no upload or payment. Browser path is relative to the companion site build. |
| agentnet.discover | `{}` | Three request pilots. Search with `{"query":"voice"}` or page the full roadmap with `{"query":"*","limit":10,"offset":0}` and follow next_offset. |
| agentnet.describe | `{"offer":"rfq-brief"}` | Operation, scope, status and next tool |
| agentnet.price | `{"offer":"rfq-brief"}` | Proposed USD cents, null if unavailable |
| agentnet.preview | Same fields as prepare_request | Private draft and manual intake URL |
| agentnet.provider.register | `{}` | Checklist and intake link. Registration requires a person. |

The proposed execute, compose, communicate, negotiate, delegate, purchase, status, result, receipt and provider.publish tools stay out of tools/list until their individual permissions, implementation and recovery paths pass independent acceptance. The local server cannot transact. This interface does not imply a hosted connector or directory listing.

## Document checker

Try `agentnet.discover` with `{"query":"invoice"}`, then `agentnet.describe` or `agentnet.price` with `{"offer":"document_extract"}`. The [review contract](../catalog/document-review.json) describes the free browser check and the proposed 0.01 USDC per document for structured extraction. This is a price preview only. There is no payment challenge or purchase tool here. Keep the document out of MCP arguments. The browser checker looks for labels and simple formats and cannot certify authenticity or financial accuracy.
