# ChatGPT review draft

**Name** · AgentNet Service Guide

**Short description** · Find business service descriptions and check which tasks are planned or locally testable.

**Reviewer example** · Ask “Which invoice fields can I check?” The result should explain reference, date, issuer, total and currency. It must not invite a payment, accept the invoice or route users to a purchase link.

**Access** · Only two read-only tools in [tools.json](tools.json). No identity, orders, credentials, payment information, external browsing or contact requests. Never expose the commercial tool list through this connector. Do not claim it can perform services.

**Before submission** · Follow the [current platform guidelines](https://developers.openai.com/plugins/plugin-guidelines). Confirm eligibility, product naming, operator verification, privacy policy, support contact, current client requirements and actual remote behavior. Capture the real search, description and unavailable states. Reject the release if the host adds an outbound commerce link or private data to results.

## Remote MCP release handoff

The v1.0.1 ZIP is staged in the AdValorem submission portal. Use the [deployment handoff](deployment.md), [MCP package](distribution/AgentNet-ChatGPT-MCP-v1.0.1.zip) and [portable runtime](distribution/AgentNet-ChatGPT-MCP-EC2-Handoff.zip). The proposed HTTPS endpoint is `https://agentnet.advalorem.io/chatgpt/mcp`; deployment and domain verification are not yet certified. Record the actual recording URL after independent hosted-client testing; never submit simulated evidence.
