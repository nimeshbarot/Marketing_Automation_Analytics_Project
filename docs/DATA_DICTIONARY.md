# Data dictionary

All records are fictional. Email addresses use `example.test`, a reserved testing domain.

## `customers.csv`
- `customer_id`: unique synthetic customer key.
- `first_name`, `last_name`: fictional display names.
- `email`: unique synthetic email identifier.
- `country`: two-letter market code.
- `signup_date`: date of registration.
- `email_consent`, `sms_consent`, `push_consent`: simplified channel-specific permission flags.
- `preferred_channel`: preferred channel (`email`, `sms`, `push`).
- `acquisition_source`: synthetic acquisition channel.
- `consent_updated_at`: synthetic date field; not legal consent evidence.

## `orders.csv`
- `order_id`: unique order key.
- `customer_id`: customer foreign key.
- `order_date`, `product_id`, `category`, `quantity`.
- `order_value_eur`: total synthetic order value.
- `order_status`: completed, returned or cancelled.

## `cart_events.csv`
- `cart_id`: unique cart event key.
- `customer_id`: customer foreign key.
- `cart_date`, `cart_value_eur`, `item_count`.
- `is_abandoned`, `purchased_within_24h`, `recovered_after_reminder`: synthetic event/outcome flags.

## `campaign_events.csv`
- `event_id`: unique campaign event key.
- `customer_id`: customer foreign key.
- `campaign_name`, `channel`, `send_date`.
- `consent_at_send`: true for generated simulated sends; matching channel permission is validated.
- `delivered`, `opened`, `clicked`, `converted`: synthetic funnel outcomes.
- `attributed_revenue_eur`: synthetic conversion revenue.
- `ab_variant`: synthetic variant assignment A or B.

## Generated processed files
- `customer_segments.csv`: order recency, frequency, spend, lifecycle and channel eligibility.
- `journey_actions.csv`: candidate journey actions, permission result and simulation status.
- `campaign_kpis.csv`, `daily_campaign_kpis.csv`: campaign aggregates and rates.
- `audience_summary.csv`: segment/country audience counts and opt-in counts.
- `ab_test_results.csv`: descriptive variant conversion comparison.
