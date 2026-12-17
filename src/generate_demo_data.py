"""Generate deterministic, fictional portfolio data. No real people or messages."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / "config/project_config.json").read_text(encoding="utf-8"))
RNG = np.random.default_rng(CONFIG["random_seed"])
AS_OF = pd.Timestamp(CONFIG["as_of_date"])

def make_data():
    n_customers, n_orders = 1500, 5200
    ids = np.arange(100001, 100001 + n_customers)
    first_names = ["Alex","Sam","Jordan","Taylor","Morgan","Jamie","Casey","Riley","Cameron","Drew","Avery","Robin"]
    last_names = ["Novak","Dvorak","Smith","Brown","Wilson","Miller","Taylor","Clark","Hall","Young","King","Wright"]
    countries = ["CZ","DE","AT","PL","SK"]
    customers = pd.DataFrame({
        "customer_id": ids,
        "first_name": RNG.choice(first_names, n_customers),
        "last_name": RNG.choice(last_names, n_customers),
        "email": [f"customer{cid}@example.test" for cid in ids],
        "country": RNG.choice(countries, n_customers, p=[.55,.18,.10,.10,.07]),
        "signup_date": (pd.Timestamp("2024-01-01") + pd.to_timedelta(RNG.integers(0, (AS_OF-pd.Timestamp("2024-01-01")).days, n_customers), unit="D")).date.astype(str),
        "email_consent": RNG.random(n_customers) < .80,
        "sms_consent": RNG.random(n_customers) < .38,
        "push_consent": RNG.random(n_customers) < .46,
        "preferred_channel": RNG.choice(["email","sms","push"], n_customers, p=[.70,.16,.14]),
        "acquisition_source": RNG.choice(["organic","paid_search","social","referral","affiliate"], n_customers)
    })
    customers["consent_updated_at"] = customers["signup_date"]
    # Generate completed, returned and cancelled orders.
    order_customer = RNG.choice(ids, n_orders)
    order_dates = pd.Timestamp("2025-01-01") + pd.to_timedelta(RNG.integers(0, (AS_OF-pd.Timestamp("2025-01-01")).days, n_orders), unit="D")
    quantity = RNG.integers(1,5,n_orders)
    unit_price = RNG.choice([12.5,19.9,24.9,39.9,59.9,89.9,119.9],n_orders)
    orders = pd.DataFrame({
        "order_id": np.arange(500001,500001+n_orders),
        "customer_id": order_customer,
        "order_date": order_dates.date.astype(str),
        "product_id": [f"P{x:03d}" for x in RNG.integers(1,31,n_orders)],
        "category": RNG.choice(["Home","Beauty","Electronics","Sports","Books"],n_orders),
        "quantity": quantity,
        "order_value_eur": np.round(quantity*unit_price,2),
        "order_status": RNG.choice(["completed","returned","cancelled"],n_orders,p=[.91,.05,.04])
    })
    # Abandoned carts are synthetic event records; recovery outcomes are simulated.
    n_carts=1100
    cart_customer=RNG.choice(ids,n_carts)
    cart_dates=pd.Timestamp("2025-01-01")+pd.to_timedelta(RNG.integers(0,(AS_OF-pd.Timestamp("2025-01-01")).days,n_carts),unit="D")
    carts=pd.DataFrame({
        "cart_id":np.arange(700001,700001+n_carts),
        "customer_id":cart_customer,
        "cart_date":cart_dates.date.astype(str),
        "cart_value_eur":np.round(RNG.uniform(15,240,n_carts),2),
        "item_count":RNG.integers(1,6,n_carts),
        "is_abandoned":True,
        "purchased_within_24h":RNG.random(n_carts)<.24,
        "recovered_after_reminder":RNG.random(n_carts)<.17
    })
    # Simulated campaign send events are only generated for customers with channel consent.
    customer_lookup=customers.set_index("customer_id")
    campaign_names=["Welcome Series","Browse Abandonment","Cart Recovery","Post-Purchase Care","Winback 90D","VIP Reorder"]
    channels=["email","sms","push"]
    channel_weights=[.72,.15,.13]
    events=[]
    event_id=900001
    for cid in ids:
        for _ in range(int(RNG.integers(1,6))):
            channel=str(RNG.choice(channels,p=channel_weights))
            permission=bool(customer_lookup.loc[cid,f"{channel}_consent"])
            if not permission:
                continue
            campaign=str(RNG.choice(campaign_names))
            send_date=AS_OF-pd.Timedelta(days=int(RNG.integers(0,350)))
            delivered=bool(RNG.random()<.975)
            opened=bool(delivered and RNG.random()<({"email":.40,"sms":.48,"push":.52}[channel]))
            clicked=bool(opened and RNG.random()<.25)
            variant=str(RNG.choice(["A","B"]))
            conversion_probability={"A":.14,"B":.17}[variant]
            converted=bool(clicked and RNG.random()<conversion_probability)
            revenue=float(RNG.choice([19.9,29.9,49.9,79.9,129.9])) if converted else 0.0
            events.append({
                "event_id":event_id,"customer_id":int(cid),"campaign_name":campaign,"channel":channel,
                "send_date":send_date.date().isoformat(),"consent_at_send":True,"delivered":delivered,
                "opened":opened,"clicked":clicked,"converted":converted,
                "attributed_revenue_eur":round(revenue,2),"ab_variant":variant
            })
            event_id+=1
    campaign_events=pd.DataFrame(events)
    # Campaign catalogue: delay is an example configuration, not a deployed scheduler.
    campaign_config=pd.DataFrame([
        ["WELCOME_01","Welcome Series","welcome","email","signup","Immediately","welcome.html","email_consent"],
        ["CART_01","Cart Recovery","cart_abandonment","email","cart_abandoned","2 hours","cart_recovery.html","email_consent"],
        ["CART_02","Cart Recovery","cart_abandonment","sms","cart_abandoned","4 hours","sms_cart.txt","sms_consent"],
        ["POST_01","Post-Purchase Care","post_purchase","email","order_completed","1 day","post_purchase.html","email_consent"],
        ["WINBACK_01","Winback 90D","winback","email","inactive_90d","90 days","winback.html","email_consent"],
        ["VIP_01","VIP Reorder","vip_reorder","push","vip_segment","30 days","push_vip.txt","push_consent"]
    ],columns=["campaign_id","campaign_name","journey_type","channel","trigger_event","example_delay","content_asset","required_permission"])
    (ROOT/"data/raw").mkdir(parents=True,exist_ok=True)
    customers.to_csv(ROOT/"data/raw/customers.csv",index=False)
    orders.to_csv(ROOT/"data/raw/orders.csv",index=False)
    carts.to_csv(ROOT/"data/raw/cart_events.csv",index=False)
    campaign_events.to_csv(ROOT/"data/raw/campaign_events.csv",index=False)
    campaign_config.to_csv(ROOT/"data/processed/campaign_configuration.csv",index=False)
    print(f"Generated {len(customers):,} customers, {len(orders):,} orders, {len(carts):,} cart events and {len(campaign_events):,} consent-eligible campaign events.")

if __name__=="__main__":
    make_data()
