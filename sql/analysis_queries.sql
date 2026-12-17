-- Run against data/processed/marketing_operations.sqlite

-- 1. Campaign/channel performance
SELECT * FROM vw_campaign_performance
ORDER BY attributed_revenue_eur DESC;

-- 2. Customer lifecycle segmentation (completed orders only)
WITH customer_metrics AS (
    SELECT c.customer_id, c.country, c.email_consent,
           MAX(CASE WHEN o.order_status='completed' THEN o.order_date END) AS last_order_date,
           SUM(CASE WHEN o.order_status='completed' THEN 1 ELSE 0 END) AS completed_orders,
           COALESCE(SUM(CASE WHEN o.order_status='completed' THEN o.order_value_eur ELSE 0 END),0) AS spend_eur
    FROM customers c
    LEFT JOIN orders o ON c.customer_id=o.customer_id
    GROUP BY c.customer_id, c.country, c.email_consent
)
SELECT *,
       CASE WHEN completed_orders=0 THEN 'No Purchase'
            WHEN completed_orders>=5 AND spend_eur>=250 THEN 'VIP'
            WHEN completed_orders>=5 THEN 'Loyal'
            WHEN completed_orders BETWEEN 2 AND 4 THEN 'Occasional'
            ELSE 'One-time' END AS segment
FROM customer_metrics;

-- 3. Channel consent audit: any sent event must be backed by the matching channel permission
SELECT e.event_id, e.customer_id, e.channel
FROM campaign_events e
JOIN customers c USING(customer_id)
WHERE (e.channel='email' AND c.email_consent=0)
   OR (e.channel='sms' AND c.sms_consent=0)
   OR (e.channel='push' AND c.push_consent=0);

-- 4. Cart recovery opportunity and simulated recovery
SELECT COUNT(*) AS abandoned_carts,
       SUM(purchased_within_24h) AS purchased_without_reminder,
       SUM(recovered_after_reminder) AS simulated_recoveries,
       ROUND(AVG(cart_value_eur),2) AS average_cart_value_eur
FROM cart_events
WHERE is_abandoned=1;

-- 5. Variant comparison (descriptive only)
SELECT campaign_name, ab_variant, COUNT(*) AS sends,
       SUM(delivered) AS delivered, SUM(converted) AS conversions,
       ROUND(100.0*SUM(converted)/NULLIF(SUM(delivered),0),2) AS conversion_rate_pct
FROM campaign_events
GROUP BY campaign_name, ab_variant
ORDER BY campaign_name, ab_variant;
