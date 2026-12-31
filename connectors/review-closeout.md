# AgentNet Service Guide — submission closeout (v1.0.1)

## Verified before this change

- Publisher shown in the existing draft: Valorem Foundation, Inc. (AdValorem).
- Live endpoint: https://agentnet.advalorem.io/chatgpt/mcp, Streamable HTTP, no authentication.
- 2026-12-31 operator deployment output: pinned ZIP SHA256 `dab4aef36e59fa39c4d3d2ecde74ce437ae2d6b10b133651e9afb6e733a44a7f`; all content hashes passed; local projection, loopback tests and live HTTPS SDK tests passed. Service active. OpenAI portal shows configured and domain verified, both tools discovered, unpublished pending review.
- The two automated findings require further review of new definitions; they do not describe a specific schema or annotation defect. Keep the existing v1.0.1 ZIP and tools unchanged.
- Public site commercial purchase remains separate. No live purchase or revenue is demonstrated in this submission.

## Video

The recorder runs a bounded HTTPS protocol session against the actual deployed connector, asserts five positive and three negative outcomes, and renders the returned values and request arguments as readable video frames. It produces an MP4 and a timestamped JSON trace. It does not pretend to show ChatGPT's UI, actual document extraction or commercial payments. All inputs are synthetic. If any call fails, it produces no successful recording. Verify playback and privacy before public hosting. The owner reports uploading the video URL separately; the exact URL and anonymous playback still require portal verification. OpenAI asks for a walkthrough of the plugin's test cases; additionally test the same prompts with the actual ChatGPT integration before submitting. A protocol recording cannot establish model behavior.

## Public policies

The proposed pages in `connectors/review-pages/` describe only the Service Guide, not all AgentNet services. They use the operator and support contact from the uploaded manifest. Publication requires confirming that this mailbox is monitored, actual infrastructure data retention and policy applicability. The owner confirmed info@advalorem.io is monitored. The supplied EC2 configuration shows daily Nginx rotation with 14 retained rotations and a system journal configured with MaxRetentionSec=7day and size limits. The privacy notice describes these settings rather than claiming an absolute deletion deadline. Do not infer the actual age of every retained or backed-up record. No personal documents, customer data, live keys or payment instructions belong in the recording or policy pages.

## Owner deployment

Use the tested publisher with --policies-only --confirm-log-configuration --confirm-publisher-and-support when the recording has already been uploaded elsewhere. Serve the three final HTML files at the exact existing manifest URLs (/chatgpt/privacy, /chatgpt/support, /chatgpt/terms). Add only exact-match static Nginx locations in the AgentNet HTTPS virtual host; preserve the verified challenge, existing MCP, commercial API, signers and all other hosts. Test configuration, back up and gracefully reload using the established procedure. Independently check exact HTTPS content and actual video URL without login. Do not modify existing catalog or tool schema. No new payment or external communication.

## Portal closeout

1. On the existing AgentNet Service Guide v1.0.1 draft, leave the configured MCP server and its two tools intact.
2. Test the five positive prompts and three negative prompts from the manifest on ChatGPT; verify that unavailable services remain unavailable and that there are no upsells or paid execution.
3. Paste the accessible recording URL in Metadata & Skills → Add review information → Supporting content → Video walkthrough URL. No reviewer account is required by this public lookup connector.
4. Confirm country settings, identity and policy URLs. Save details and submit for review after confirming the required attestations. Verify the portal status. Do not publish a pending submission as approved.

Official references: https://developers.openai.com/plugins/deploy/submission and https://developers.openai.com/plugins/plugin-guidelines.
