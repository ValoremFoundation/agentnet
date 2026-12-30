[AgentNet](../README.md) / [Catalog](README.md) / Tier 3

# Transactions & recovery

A quote, a booking and a payment each need distinct evidence. These operations cover the order, delivery, receipt and recovery when something goes wrong.

**36 operations** · [Status definitions](README.md#status-key)

## Commercial outcomes

Operation | Availability | Intended role
---|---|---
`rfq-brief` | Request only | Offer candidate
`supplier-shortlist` | Request only | Offer candidate
`quote-comparison` | Request only | Offer candidate
`transaction_facilitation` | Planned | Offer candidate
`quote_accept` | Planned | Bundled or internal
`quote_decline` | Planned | Bundled or internal
`booking_confirm` | Planned | Bundled or internal
`purchase_order_issue` | Planned | Bundled or internal
`purchase_order_ack` | Planned | Bundled or internal
`service_dispatch` | Planned | Bundled or internal
`delivery_track` | Planned | Bundled or internal
`fulfillment_submit` | Planned | Bundled or internal
`delivery_confirm` | Planned | Bundled or internal
`acceptance_record` | Planned | Bundled or internal
`reorder` | Planned | Bundled or internal
`service_cancel` | Planned | Bundled or internal
`dispute_open` | Planned | Bundled or internal
`dispute_resolve` | Planned | Bundled or internal
`provider_resale` | Planned | Bundled or internal

## Settlement and recovery

Operation | Availability | Intended role
---|---|---
`payment_requirements` | Planned | Bundled or internal
`payment_authorize` | Planned | Bundled or internal
`payment_verify` | Planned | Bundled or internal
`payment_settle` | Planned | Bundled or internal
`payment_status` | Planned | Bundled or internal
`payment_reconcile` | Planned | Bundled or internal
`receipt_issue` | Planned | Bundled or internal
`receipt_retrieve` | Planned | Bundled or internal
`fulfillment_retry` | Planned | Bundled or internal
`delivery_retry` | Planned | Bundled or internal
`refund_request` | Planned | Bundled or internal
`refund_approve` | Planned | Bundled or internal
`refund_execute` | Planned | Bundled or internal
`refund_status` | Planned | Bundled or internal
`fee_reconcile` | Planned | Bundled or internal
`payout_reconcile` | Planned | Bundled or internal
`revenue_report` | Planned | Bundled or internal
