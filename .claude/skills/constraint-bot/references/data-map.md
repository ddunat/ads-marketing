# Data map

Look account IDs up with Windsor `get_connectors`. Always pass `accounts` explicitly: the AU and HR
accounts have near-identical names.

| Step | Australia | Croatia |
|---|---|---|
| Money in and out | Xero, AU organisation | **Not connected.** Ask David for figures |
| Paid ads | Windsor `google_ads` and `facebook` (AU) | Windsor `facebook` (HR, in EUR) |
| Leads and wins | Windsor `gohighlevel` (AU) | Windsor `gohighlevel` (HR) |
| Follow-up | `gohighlevel` conversation fields | same |
| Booked work | Xero invoices as a proxy | Google Calendar, the dcinspect.eu calendar |

## Pulls

**Opportunities:** `opportunity_id, opportunity_name, opportunity_status, opportunity_pipeline_id,
opportunity_pipeline_stage_id, opportunity_monetary_value, opportunity_source,
opportunity_created_at, opportunity_last_status_change_at, opportunity_contact_id,
opportunity_contact_email, opportunity_contact_phone`

**Conversations**, in windows of 30 days or less: `account_id, conversation_contact_id,
conversation_last_message_date, conversation_last_message_type,
conversation_last_manual_message_date, conversation_last_outbound_message_action`

**Ads:** `year_month, campaign, spend, clicks, conversions` (Google) or `actions_lead` (Meta).

**Do-not-contact:** `contact_phone, contact_dnd, contact_tags`. Remove these before any call list.

**Xero:** profit and loss with the prior period as comparison, plus month by month; cash position;
aged receivables. For the job count, read `total_item_count` on the invoice list.

## Traps found while building this (December 2026)

- **"Last message was an email" does not mean nobody called.** Automated emails land after a call
  and hide it. Use `conversation_last_manual_message_date`.
- **That field gives the last human message, not the first.** It measures persistence, not speed to
  first contact. Calls made from a personal phone never appear.
- **Winners get more messages because they booked.** Late contact on won leads is partly
  confirming appointments, so treat it as a clue and prove it with a trial.
- **HR stages go stale.** Booked jobs sit in the "new" stage. Match phones and emails to the calendar.
- **Bulk imports look like booms.** HR had one in November 2026, AU one in December 2026.
- **AU lost dates before the quarter were bulk-closed**, so do not compare time-to-lost across quarters.
- **AU "Google Search" may include paid clicks.** Do not work out paid return from CRM source alone.
- **AU marketing in Xero may include Croatian ad spend.** Reconcile it to the ad platforms each run.
- **Wins with no paid source are often logged only once won**, so their near-100% win rate is false.
- Windsor's `appointment_*` fields returned no rows for either account.
- Saved Windsor results over 1 MB come as a download link that lasts 60 minutes.
