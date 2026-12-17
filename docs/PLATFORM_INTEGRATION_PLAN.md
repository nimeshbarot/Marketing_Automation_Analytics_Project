# CRM / ESP integration plan

The portfolio prototype intentionally does not send messages. A future implementation could connect to an approved sandbox account after security and legal review.

## Proposed flow
1. Ingest customer profiles, consent evidence and event changes from an authorized CRM.
2. Validate schema and load staging tables.
3. Recalculate audience segments on a defined schedule or event trigger.
4. Evaluate lifecycle journeys with channel-specific permission, suppression, unsubscribe and frequency-cap checks.
5. Validate audience size, personalization fallbacks, destination links, UTM parameters and email rendering.
6. Require operator approval before exporting an audience to an ESP sandbox.
7. Import delivery, bounce, click, unsubscribe and conversion events through provider webhooks.
8. Refresh reporting and alert on failures or anomalies.

## Operational controls
- Preserve consent source, timestamp, purpose, scope and jurisdiction.
- Maintain global and channel-level suppression lists.
- Apply frequency caps and timezone-aware send windows.
- Keep campaign versions, approvals and audit logs.
- Test unsubscribe processing and personalization fallbacks.
- Monitor bounce, complaint, delivery and conversion anomalies.
