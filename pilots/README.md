[← AgentNet](../README.md)

# Connect a local agent

The Python server speaks MCP over stdio. It runs locally and only reads the pilot terms. No credentials, network access or third-party dependencies are needed.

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
