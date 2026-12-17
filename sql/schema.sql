PRAGMA foreign_keys = ON;

DROP VIEW IF EXISTS vw_campaign_performance;
DROP TABLE IF EXISTS campaign_events;
DROP TABLE IF EXISTS cart_events;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customers;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    country TEXT NOT NULL,
    signup_date TEXT NOT NULL,
    email_consent INTEGER NOT NULL CHECK (email_consent IN (0,1)),
    sms_consent INTEGER NOT NULL CHECK (sms_consent IN (0,1)),
    push_consent INTEGER NOT NULL CHECK (push_consent IN (0,1)),
    preferred_channel TEXT NOT NULL CHECK (preferred_channel IN ('email','sms','push')),
    acquisition_source TEXT NOT NULL,
    consent_updated_at TEXT NOT NULL
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    order_date TEXT NOT NULL,
    product_id TEXT NOT NULL,
    category TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    order_value_eur REAL NOT NULL CHECK (order_value_eur >= 0),
    order_status TEXT NOT NULL CHECK (order_status IN ('completed','returned','cancelled'))
);

CREATE TABLE cart_events (
    cart_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    cart_date TEXT NOT NULL,
    cart_value_eur REAL NOT NULL CHECK (cart_value_eur >= 0),
    item_count INTEGER NOT NULL CHECK (item_count > 0),
    is_abandoned INTEGER NOT NULL CHECK (is_abandoned IN (0,1)),
    purchased_within_24h INTEGER NOT NULL CHECK (purchased_within_24h IN (0,1)),
    recovered_after_reminder INTEGER NOT NULL CHECK (recovered_after_reminder IN (0,1))
);

CREATE TABLE campaign_events (
    event_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    campaign_name TEXT NOT NULL,
    channel TEXT NOT NULL CHECK (channel IN ('email','sms','push')),
    send_date TEXT NOT NULL,
    consent_at_send INTEGER NOT NULL CHECK (consent_at_send = 1),
    delivered INTEGER NOT NULL CHECK (delivered IN (0,1)),
    opened INTEGER NOT NULL CHECK (opened IN (0,1)),
    clicked INTEGER NOT NULL CHECK (clicked IN (0,1)),
    converted INTEGER NOT NULL CHECK (converted IN (0,1)),
    attributed_revenue_eur REAL NOT NULL CHECK (attributed_revenue_eur >= 0),
    ab_variant TEXT NOT NULL CHECK (ab_variant IN ('A','B')),
    CHECK (clicked <= opened),
    CHECK (converted <= clicked)
);

CREATE INDEX idx_orders_customer ON orders(customer_id);
CREATE INDEX idx_orders_date ON orders(order_date);
CREATE INDEX idx_cart_customer ON cart_events(customer_id);
CREATE INDEX idx_campaign_customer ON campaign_events(customer_id);
CREATE INDEX idx_campaign_date ON campaign_events(send_date);

CREATE VIEW vw_campaign_performance AS
SELECT campaign_name, channel,
       COUNT(*) AS sends,
       SUM(delivered) AS delivered,
       SUM(opened) AS opens,
       SUM(clicked) AS clicks,
       SUM(converted) AS conversions,
       ROUND(100.0 * SUM(opened) / NULLIF(SUM(delivered),0),2) AS open_rate_pct,
       ROUND(100.0 * SUM(clicked) / NULLIF(SUM(delivered),0),2) AS click_through_rate_pct,
       ROUND(SUM(attributed_revenue_eur),2) AS attributed_revenue_eur
FROM campaign_events
GROUP BY campaign_name, channel;
