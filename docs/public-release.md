# Public release and acceptance guide

This is the integration handoff for the [site review](https://github.com/ValoremFoundation/agentnet-site/pull/9) and [agent review](https://github.com/ValoremFoundation/agentnet/pull/5). Capture both reviewed commit IDs with the release. A merged page proves neither deployment nor payment.

## Reproduce the public preview

Place reviewed checkouts side by side as agentnet and agentnet-site. Start in agentnet with Python 3.12 and Node 22. Use a clean local environment without payment credentials. On Windows use py -3.12 for python.

~~~sh
python check.py
python test_stats.py
python test_review_checkout.py
node test_inspect.mjs
python check_public.py ../agentnet-site
cd ../agentnet-site
python first-cent/generate.py
python build_site.py
python check_discovery.py
python check_links.py
python first-cent/check_pair.py ../agentnet
python first-cent/check_routes.py
node explore/test_market.mjs
node market/test_logic.cjs
git diff --exit-code
~~~

With Playwright and Chromium installed, run the browser tests from the site root.

~~~sh
python market/test_browser.py
python explore/test_ui.py
python explore/test_checker.py
python explore/test_checkout.py
python explore/test_sourcing.py
python explore/test_market.py
python first-cent/test_launch.py
~~~

The [cross-repository test](../check_public.py) reads the public site files and calls the local stdio server. It deliberately stops on changes to the preview contract. Introduce a separate reviewed release expectation before changing any live flags. Keep the unpaid replay reproducible.

## Integration map

| Public surface | Runtime work | Independent acceptance |
|---|---|---|
| /market/ and /explore/en/#catalog | Serve generated HTML, CSS and scripts with correct MIME types. Preserve case, relative paths, query strings and deep links through redirects. Resolve the preferred host consistently in canonical tags, sitemap and redirects. | Request both hostnames. Confirm distinct content, no generic app shell, working links and all six explorer locales. Check /market/operation.html?id=document_extract. |
| /first-cent/ and /explore/en/#check | Keep the local check free and private. Define the accepted text format, size limit, eligibility and extraction schema separately for the paid service. | Test missing, duplicate and malicious text, unsupported files, oversize input and no document upload during review. |
| /explore/en/index.html#checkout and agentnet.checkout | One action opens **review**. Keep review read-only. A separate explicit purchase must bind the approved resource, input, tenant, price and expiry. | Verify zero due in preview, no implicit approval, correct price, accessible cancellation and safe double clicks. |
| /market/workspace.html | Local history, draft messages, listing export and demo receipt inspection only. Add authenticated history, recovery, provider identity, rights, consent and expiration through separate runtime services. | Reject cross-tenant access. Never import a demo as a paid record, auto-publish a listing or dispatch a draft. |
| /market/supplier_search.html and the three report pages | Validate rights, freshness, relevance, geographic fit and availability evidence. Keep request-only reports separate from atomic USDC prices. | Empty, irrelevant or stale results must cost zero. A listing does not prove capacity. |
| /market/languages.html and /first-cent/#guide | Six localized explorer entry points, fourteen introduction drafts and forty English answers. Review translations, currency and fallback destinations before indexing new locales. | Inspect right-to-left layout, local links, metadata, missing translations and version parity. |

## First purchase release gate

1. **Runtime owner** supplies a versioned public contract with the production origin, remote MCP transport and authorization, OpenAPI, product ID, preview and purchase schemas, limits, error codes, payment requirements and receipt retrieval. Proposed POST paths are /v1/document-extract and /v1/supplier-search. Verify them before publishing client calls. Keep document extraction independent of supplier inventory.
2. **Public client owner** maps the approved contract to the review and result screens. Preserve local-only demos. Display price, network, asset, recipient, expiration, fees and requested action before consent. Block unsupported networks and changed terms. Never put wallet keys or payment proofs in links, telemetry or browser history.
3. **Runtime owner** validates authorization, verifies and settles via the supported facilitator, links the order to a useful result and persists delivery and a retrievable receipt. Document the exact raw and decoded representations expected at each boundary. Ambiguous settlement requires a status lookup before retry. Never issue a second debit for recovery.
4. **Independent QA** uses fresh isolated clients and test funds first. Compare browser, JavaScript, Python and remote MCP. Check invalid amount, asset, network, recipient, expiry, changed document, replay, simultaneous requests, tenant isolation, restart after settlement, failed delivery, receipt recovery, refund and repeat with new authorization. Record version, environment, expected and observed effects separately.
5. **Release owner** verifies the exact deployment, rollback, public routes and remote discovery from outside. Release only individually certified services. Preserve account and receipt recovery if new purchases are suspended. Never use a checkout switch to erase order history.
6. **Commercial owner** reconciles a genuine third-party order against authorization, final settlement, successful extraction, delivery, receipt and the ledger. Exclude demos, self-funding, internal transfers and tests. Report gross, refunds, recognized revenue and measured variable costs separately. At 10,000 atomic USDC units, the 70% contribution target permits at most 3,000 units of attributable cost. Unknown cost means unknown contribution.

Update [public statistics](statistics.md) using reviewed aggregate evidence only. Keep private proofs in restricted storage. Preserve distinct counts for the 298 roadmap operations, 23 priority products and legacy inventory. Do not add them together.

## Paired release verification

After the companion market update, run `python check_public.py ../agentnet-site --release`. This requires the complete example set, 23 service pages, matching aggregate record and 20 noindex form previews. The read-only workflow runs on registry pull requests, main changes, manual dispatch and a daily drift check. It never publishes, pays or changes either checkout. On drift, compare the two recorded SHAs before synchronizing reviewed source inputs. Rebuild generated HTML and review the diff. Never copy payment instructions from user input.

New integration surfaces include /market/orders.html for simulated order recovery, /market/playground.html for local discovery, /market/partners.html for draft mandates and contribution estimates, and /market/network.html for aggregate reporting. Keep production calls disabled until the runtime contract and independent acceptance are available. Keep the demos explicitly accessible after launch.
