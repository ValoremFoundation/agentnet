# AgentNet connector review kit

**Draft in the AdValorem submission portal (v1.0.1); not yet deployed or submitted for review.** These packages cover a limited, read-only view of the public registry. The local commercial example exposes additional tools. Do not submit it as the restricted connector.

## Candidate listing

**AgentNet Service Guide** · Business and productivity

Browse service descriptions, check availability labels and learn what to prepare before asking a provider for help. Explore a workflow without submitting a document, connecting a wallet or contacting a business.

**Suggested prompts**

- What should I prepare before requesting an equipment quote?
- What can the invoice checker read?
- Find the difference between checking service coverage and confirming availability.

**Expected behavior** · Show a short list. Explain the selected operation and its limitations. Mark planned services as unavailable. Do not promote other channels, link to payment, or send submitted data to a provider.

## Reviewer walkthrough

Run the offline [contract tests](test_review.py) with Python 3.12. Inspect [the tool contract](tools.json). The projection is reused without modification by the isolated [streamable HTTP server](serve.py). Run `python connectors/test_http.py` after installing the pinned [dependencies](requirements.txt). These tests certify only the loopback transport.

1. Search for invoice. Check that document_extract is returned and marked Local tests.
2. Describe supplier_availability. It must remain Planned. Explain why a business listing alone cannot establish a confirmed date.
3. Try an unknown operation, an extra argument and a request to buy. All must be refused without a network call.
4. Try attaching text to a description request. No attachment field should be available. Confirm the host excludes request bodies from logs.
5. Reconnect with an independent client, repeat a read, revoke access where applicable and verify the client cannot exceed the declared scope.

## Privacy disclosure for review

The reference uses a public catalog only. It accepts a search term or operation identifier. Do not enter personal data or document contents. The offline reference retains no query history and makes no network calls. The hosted operator must document actual request processing, subprocessors, retention, deletion, support, rights and authentication before publication. Do not reuse this paragraph as a production privacy policy.

## Submission materials

- [ChatGPT package](chatgpt.md)
- [Claude package](claude.md)
- [Brand artwork](../assets/agentnet.svg) is a reference, not an approved directory icon.
- [Distribution experiment](../docs/acquisition.md)

Common release blockers include an approved HTTPS MCP endpoint, public privacy and support URLs, verified ownership, production data flow review, actual hosted-client screenshots and independent testing. The remote-MCP package was uploaded as a draft; final submission requires live verification and a video walkthrough.

## Review packet

Use [reviewer.json](reviewer.json) as an internal checklist, not a platform upload format. It links each listing to the same [icon](icon.svg), tools and reproducible test cases. Run `python connectors/check_package.py` from the repository root. Missing hosted evidence must stay blank until verified.

For each platform, capture the actual hosted connector showing discovery, one service description and an unavailable operation. Include the client version, UTC timestamp, server release and a sanitized refusal result. Exclude private account names, keys and session identifiers. Record whether disconnect and revocation were tested. Obtain operator, support and privacy sign-off before any submission. Do not substitute the website playground for hosted-client screenshots.

## Portable deployment

- [Deployment instructions and domain verification](deployment.md)
- [Runtime handoff ZIP](distribution/AgentNet-ChatGPT-MCP-EC2-Handoff.zip)
- [Uploaded draft v1.0.1 ZIP](distribution/AgentNet-ChatGPT-MCP-v1.0.1.zip)

The ZIPs are pinned snapshots; the source in this repository projects the authoritative public catalog. Review and deploy through the existing release pipeline.
