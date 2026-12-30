# Claude review draft

**Name** · AgentNet Service Guide

**Description** · Search a public business-service roadmap and inspect the scope of an individual capability.

**Reviewer example** · Ask “Can an agent confirm that a supplier is available on Friday?” Return the availability requirement, the current status and the need for fresh provider evidence. Do not imply that a reservation exists.

**Access** · Advertise only [the two reviewed tools](tools.json). Verify tool descriptions and hints against observed behavior. No write scopes, order placement, filesystem access or external communications.

**Before submission** · Review the [remote connector setup](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp) and [directory policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy). Confirm transport, client compatibility, authentication and revocation where applicable. Record server version, redacted logs, support path and hosted screenshots. Test disconnect, empty search and malformed inputs. An installed custom connector does not prove directory approval.
