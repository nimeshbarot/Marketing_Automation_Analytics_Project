# Journey rules and operating assumptions

| Journey | Entry condition | Channel | Consent check |
|---|---|---|---|
| Welcome Series | Signup within configured welcome window | Email | `email_consent` |
| Cart Recovery | Abandoned cart with no purchase within 24 hours | Customer preferred channel | Matching email/SMS/push consent |
| Post-Purchase Care | Completed order within configured recent-purchase window | Email | `email_consent` |
| Winback 90D | Last completed order at least 90 days ago | Email | `email_consent` |
| VIP Reorder | VIP segment (frequency and spend threshold) | Push | `push_consent` |

## Action statuses

- `SIMULATED_QUEUED`: rule matched and required channel permission is present. This is only a hypothetical queue record; no platform export or message send occurs.
- `BLOCKED_NO_CONSENT`: rule matched but the required channel permission is absent.

## Metrics

- Delivery rate = delivered / sends
- Open rate = opens / delivered
- Click-through rate = clicks / delivered
- Click-to-open rate = clicks / opens
- Conversion rate = conversions / delivered
- Attributed revenue = sum of synthetic attributed revenue

## Assumptions

- One campaign event represents one synthetic send attempt.
- Clicks require opens and conversions require clicks in this simplified event model.
- Revenue attribution is assigned to synthetic conversion events.
- Channel permission flags are simplified examples, not proof of legal consent.
- Cart recovery outcomes are synthetic labels and do not establish causal campaign impact.
