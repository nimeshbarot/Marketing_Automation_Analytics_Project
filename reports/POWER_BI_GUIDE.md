# Power BI dashboard build guide

## Import these CSV files
- `data/raw/campaign_events.csv`
- `data/processed/campaign_kpis.csv`
- `data/processed/daily_campaign_kpis.csv`
- `data/processed/customer_segments.csv`
- `data/processed/audience_summary.csv`
- `data/processed/ab_test_results.csv`
- `reports/quality_check_results.csv`
- `reports/campaign_qa_results.csv`

## Recommended model
Create relationships:
- `customers[customer_id]` 1:* `orders[customer_id]`
- `customers[customer_id]` 1:* `cart_events[customer_id]`
- `customers[customer_id]` 1:* `campaign_events[customer_id]`

Use `customer_segments.csv` as a customer-level reporting table. If importing both `customers` and `customer_segments`, relate them by `customer_id` and avoid ambiguous bidirectional relationships.

## Suggested report pages
1. **Executive overview:** sends, delivered, opens, clicks, conversions, attributed revenue and rates.
2. **Campaign performance:** campaign/channel comparison and daily trend.
3. **Audience insights:** customers by segment, country and channel permissions.
4. **Journey operations:** simulated queued versus blocked candidates by journey and channel.
5. **Experiment analysis:** A/B variant conversion rates and descriptive p-values.
6. **Quality assurance:** data QA and HTML campaign QA pass/fail.

## DAX measures (using `campaign_events`)
```DAX
Sends = COUNTROWS(campaign_events)

Delivered = CALCULATE(COUNTROWS(campaign_events), campaign_events[delivered] = TRUE())

Opens = CALCULATE(COUNTROWS(campaign_events), campaign_events[opened] = TRUE())

Clicks = CALCULATE(COUNTROWS(campaign_events), campaign_events[clicked] = TRUE())

Conversions = CALCULATE(COUNTROWS(campaign_events), campaign_events[converted] = TRUE())

Delivery Rate = DIVIDE([Delivered], [Sends], 0)

Open Rate = DIVIDE([Opens], [Delivered], 0)

Click Through Rate = DIVIDE([Clicks], [Delivered], 0)

Click To Open Rate = DIVIDE([Clicks], [Opens], 0)

Conversion Rate = DIVIDE([Conversions], [Delivered], 0)

Attributed Revenue = SUM(campaign_events[attributed_revenue_eur])
```

## Formatting
- Format rates as percentages.
- Format revenue as EUR.
- Use `send_date` as a Date field.
- Label all campaign performance and A/B outputs as synthetic.
- Include a visible note: **Synthetic portfolio data; no real campaigns were sent.**
