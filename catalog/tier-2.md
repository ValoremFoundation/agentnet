[AgentNet](../README.md) / [Catalog](README.md) / Tier 2

# Agents & providers

Providers define their services, terms and permissions. Buyers decide who an agent may contact, what it may negotiate and when it must ask for approval.

**192 operations** · [Status definitions](README.md#status-key)

## Commercial intelligence

Operation | Availability | Intended role
---|---|---
`new_requirement` | Planned | Offer candidate
`opportunity_match` | Planned | Offer candidate
`supplier_territory_match` | Planned | Offer candidate
`supplier_availability` | Planned | Offer candidate
`price_history` | Planned | Offer candidate
`buyer_supplier_fit` | Planned | Offer candidate
`distressed_inventory` | Planned | Offer candidate
`procurement_requirements` | Planned | Offer candidate
`commercial_report` | Planned | Offer candidate
`company_enrich` | Planned | Offer candidate
`company_search` | Planned | Offer candidate
`competitor_scan` | Planned | Offer candidate
`lead_brief` | Planned | Offer candidate
`prospect_list` | Planned | Offer candidate
`research_brief` | Planned | Offer candidate
`company_brief` | Planned | Offer candidate
`product_compare` | Planned | Offer candidate
`decision_support` | Planned | Offer candidate
`demand_verify` | Planned | Offer candidate
`capacity_confirm` | Planned | Offer candidate
`dispatch_confirm` | Planned | Offer candidate
`inventory_verify` | Planned | Offer candidate
`freight_estimate` | Planned | Offer candidate
`supplier_rank` | Planned | Offer candidate
`price_compare` | Planned | Offer candidate

## Provider onboarding

Operation | Availability | Intended role
---|---|---
`provider_signup` | Planned | Bundled or internal
`business_claim` | Planned | Bundled or internal
`representative_verify` | Planned | Bundled or internal
`domain_verify` | Planned | Bundled or internal
`provider_identity_verify` | Planned | Bundled or internal
`provider_invite` | Planned | Bundled or internal
`provider_invite_accept` | Planned | Bundled or internal
`provider_profile_edit` | Planned | Bundled or internal
`provider_team_add` | Planned | Bundled or internal
`provider_role_assign` | Planned | Bundled or internal
`provider_role_revoke` | Planned | Bundled or internal
`provider_verify` | Planned | Bundled or internal
`provider_suspend` | Planned | Bundled or internal
`provider_reactivate` | Planned | Bundled or internal
`provider_offboard` | Planned | Bundled or internal
`payout_setup` | Planned | Bundled or internal
`provider_earnings_read` | Planned | Bundled or internal
`provider_history_read` | Planned | Bundled or internal

## Provider subsites

Operation | Availability | Intended role
---|---|---
`subsite_create` | Planned | Bundled or internal
`subsite_claim_slug` | Planned | Bundled or internal
`subsite_brand` | Planned | Bundled or internal
`subsite_contact_configure` | Planned | Bundled or internal
`subsite_service_add` | Planned | Bundled or internal
`subsite_service_area` | Planned | Bundled or internal
`subsite_quote_form` | Planned | Bundled or internal
`subsite_booking_link` | Planned | Bundled or internal
`subsite_preview` | Planned | Bundled or internal
`subsite_publish` | Planned | Permission required
`subsite_update` | Planned | Bundled or internal
`subsite_domain_bind` | Planned | Bundled or internal
`subsite_tls_verify` | Planned | Bundled or internal
`subsite_catalog` | Planned | Bundled or internal
`subsite_mcp_profile` | Planned | Bundled or internal
`subsite_schema_markup` | Planned | Bundled or internal
`subsite_sitemap` | Planned | Bundled or internal
`subsite_search_visibility` | Planned | Bundled or internal
`subsite_lead_capture` | Planned | Bundled or internal
`subsite_analytics` | Planned | Bundled or internal
`subsite_unpublish` | Planned | Bundled or internal
`subsite_restore` | Planned | Bundled or internal

## Provider offers and data

Operation | Availability | Intended role
---|---|---
`provider_offer` | Planned | Bundled or internal
`offer_draft` | Planned | Bundled or internal
`offer_price_set` | Planned | Bundled or internal
`offer_territory_set` | Planned | Bundled or internal
`offer_terms_set` | Planned | Bundled or internal
`offer_availability_set` | Planned | Bundled or internal
`offer_sample_attach` | Planned | Bundled or internal
`offer_review` | Planned | Bundled or internal
`offer_publish` | Planned | Bundled or internal
`offer_pause` | Planned | Bundled or internal
`offer_revoke` | Planned | Bundled or internal
`manual_fulfillment_setup` | Planned | Bundled or internal
`api_connect` | Planned | Bundled or internal
`mcp_connect` | Planned | Bundled or internal
`connector_test` | Planned | Bundled or internal
`connector_revoke` | Planned | Bundled or internal
`inventory_import` | Planned | Bundled or internal
`inventory_refresh` | Planned | Bundled or internal
`inventory_expire` | Planned | Bundled or internal
`vault_create` | Planned | Bundled or internal
`vault_upload` | Planned | Bundled or internal
`vault_grant` | Planned | Bundled or internal
`vault_revoke` | Planned | Bundled or internal
`data_license_set` | Planned | Bundled or internal
`data_license_check` | Planned | Bundled or internal
`data_delivery_audit` | Planned | Bundled or internal

## Email

Operation | Availability | Intended role
---|---|---
`email_draft` | Planned | Bundled or internal
`email_send` | Planned | Permission required
`email_reply` | Planned | Bundled or internal
`email_receive` | Planned | Bundled or internal
`email_thread_read` | Planned | Bundled or internal
`email_attachment_parse` | Planned | Bundled or internal
`email_followup_schedule` | Planned | Bundled or internal
`email_followup_cancel` | Planned | Bundled or internal
`email_delivery_status` | Planned | Bundled or internal
`email_bounce_handle` | Planned | Bundled or internal
`email_unsubscribe` | Planned | Bundled or internal
`email_reply_route` | Planned | Bundled or internal

## Voice

Operation | Availability | Intended role
---|---|---
`call_prepare` | Planned | Bundled or internal
`call_place` | Planned | Permission required
`call_receive` | Planned | Bundled or internal
`call_transfer` | Planned | Bundled or internal
`call_schedule` | Planned | Bundled or internal
`call_cancel` | Planned | Bundled or internal
`call_disposition` | Planned | Bundled or internal
`call_summary` | Planned | Bundled or internal
`voicemail_receive` | Planned | Bundled or internal
`callback_request` | Planned | Bundled or internal
`call_recording_consent` | Planned | Bundled or internal

## Text messaging

Operation | Availability | Intended role
---|---|---
`sms_draft` | Planned | Bundled or internal
`sms_send` | Planned | Permission required
`sms_receive` | Planned | Bundled or internal
`sms_reply` | Planned | Bundled or internal
`sms_status` | Planned | Bundled or internal
`sms_followup_schedule` | Planned | Bundled or internal
`sms_cancel` | Planned | Bundled or internal
`sms_opt_out` | Planned | Bundled or internal
`sms_help` | Planned | Bundled or internal

## Conversation controls

Operation | Availability | Intended role
---|---|---
`contact_permission_check` | Planned | Bundled or internal
`suppression_check` | Planned | Bundled or internal
`suppression_update` | Planned | Bundled or internal
`channel_select` | Planned | Bundled or internal
`outreach_limit_check` | Planned | Bundled or internal
`conversation_create` | Planned | Bundled or internal
`thread_link` | Planned | Bundled or internal
`reply_classify` | Planned | Bundled or internal
`followup_cancel_all` | Planned | Bundled or internal
`human_handoff` | Planned | Bundled or internal
`owner_notify` | Planned | Bundled or internal
`reply_visibility_verify` | Planned | Bundled or internal
`escalation_resolve` | Planned | Bundled or internal

## Negotiation

Operation | Availability | Intended role
---|---|---
`mandate_create` | Planned | Bundled or internal
`mandate_limit_set` | Planned | Bundled or internal
`mandate_revoke` | Planned | Bundled or internal
`request_clarification` | Planned | Bundled or internal
`quote_request` | Planned | Bundled or internal
`quote_receive` | Planned | Bundled or internal
`quote_normalize` | Planned | Bundled or internal
`quote_validate` | Planned | Bundled or internal
`offer_propose` | Planned | Bundled or internal
`counteroffer_draft` | Planned | Bundled or internal
`counteroffer_send` | Planned | Bundled or internal
`negotiate_price` | Planned | Bundled or internal
`negotiate_quantity` | Planned | Bundled or internal
`negotiate_delivery` | Planned | Bundled or internal
`negotiate_payment_terms` | Planned | Bundled or internal
`negotiate_warranty` | Planned | Bundled or internal
`negotiate_cancellation` | Planned | Bundled or internal
`concession_check` | Planned | Bundled or internal
`approval_request` | Planned | Bundled or internal
`approval_record` | Planned | Bundled or internal
`approval_revoke` | Planned | Bundled or internal
`negotiation_pause` | Planned | Bundled or internal
`negotiation_resume` | Planned | Bundled or internal
`negotiation_close` | Planned | Bundled or internal

## Scheduling

Operation | Availability | Intended role
---|---|---
`appointment_slots` | Planned | Bundled or internal
`appointment_hold` | Planned | Bundled or internal
`appointment_book` | Planned | Permission required
`appointment_reschedule` | Planned | Bundled or internal
`appointment_cancel` | Planned | Bundled or internal
`appointment_remind` | Planned | Bundled or internal
`calendar_sync` | Planned | Bundled or internal
`site_visit_schedule` | Planned | Bundled or internal

## Agent orchestration

Operation | Availability | Intended role
---|---|---
`task_create` | Planned | Bundled or internal
`task_accept` | Planned | Bundled or internal
`task_submit` | Planned | Bundled or internal
`task_list` | Planned | Bundled or internal
`task_result` | Planned | Bundled or internal
`task_cancel` | Planned | Bundled or internal
`task_verify` | Planned | Bundled or internal
`task_retry` | Planned | Bundled or internal
`task_schedule` | Planned | Bundled or internal
`task_monitor` | Planned | Bundled or internal
`mission_create` | Planned | Bundled or internal
`mission_assign` | Planned | Bundled or internal
`mission_ack` | Planned | Bundled or internal
`mission_resume` | Planned | Bundled or internal
`mission_expire` | Planned | Bundled or internal
`mission_close` | Planned | Bundled or internal
`aggregate` | Planned | Bundled or internal
`compose` | Planned | Bundled or internal
`fanout` | Planned | Bundled or internal
`subcontract` | Planned | Permission required
`delegate_scope` | Planned | Bundled or internal
`delegate_revoke` | Planned | Bundled or internal
`route_advisor` | Planned | Bundled or internal
`browser_session` | Planned | Permission required
