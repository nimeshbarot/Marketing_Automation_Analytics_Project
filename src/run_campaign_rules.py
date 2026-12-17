"""Evaluate lifecycle rules and log queued/blocked demo actions. Never sends messages."""
from pathlib import Path
import json
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/"config/project_config.json").read_text(encoding="utf-8"))
AS_OF=pd.Timestamp(CFG["as_of_date"])

def main():
    seg=pd.read_csv(ROOT/"data/processed/customer_segments.csv",parse_dates=["signup_date","last_order_date"])
    carts=pd.read_csv(ROOT/"data/raw/cart_events.csv",parse_dates=["cart_date"])
    rules=[]
    welcome=seg[seg.signup_date.ge(AS_OF-pd.Timedelta(days=CFG["recent_signup_days_for_welcome"]))]
    for r in welcome.itertuples(): rules.append((r.customer_id,"Welcome Series","email",r.signup_date.date().isoformat()))
    winback=seg[seg.lifecycle_stage.eq("Winback")]
    for r in winback.itertuples(): rules.append((r.customer_id,"Winback 90D","email",AS_OF.date().isoformat()))
    vip=seg[seg.segment.eq("VIP")]
    for r in vip.itertuples(): rules.append((r.customer_id,"VIP Reorder","push",AS_OF.date().isoformat()))
    recent=seg[seg.days_since_last_order.notna() & seg.days_since_last_order.le(CFG["recent_purchase_days_for_post_purchase"])]
    for r in recent.itertuples(): rules.append((r.customer_id,"Post-Purchase Care","email",r.last_order_date.date().isoformat()))
    abandoned=carts[carts.is_abandoned & ~carts.purchased_within_24h]
    # Cart recovery defaults to the customer's preferred channel.
    channel_map=seg.set_index("customer_id").preferred_channel.to_dict()
    for r in abandoned.itertuples():
        rules.append((r.customer_id,"Cart Recovery",channel_map[r.customer_id],r.cart_date.date().isoformat()))
    permission_cols={"email":"email_consent","sms":"sms_consent","push":"push_consent"}
    customer_permissions=seg.set_index("customer_id")
    rows=[]
    for idx,(cid,journey,channel,trigger_date) in enumerate(rules,1):
        permission=bool(customer_permissions.loc[cid,permission_cols[channel]])
        rows.append({
            "action_id":idx,"customer_id":int(cid),"journey_name":journey,"channel":channel,
            "trigger_date":trigger_date,"required_permission":permission_cols[channel],
            "consent_granted":permission,
            "action_status":"SIMULATED_QUEUED" if permission else "BLOCKED_NO_CONSENT",
            "message_sent":False,
            "reason":"Consent permission present; queued for hypothetical platform review." if permission else "Blocked because channel-specific consent is absent."
        })
    actions=pd.DataFrame(rows)
    out=ROOT/"data/processed/journey_actions.csv"
    actions.to_csv(out,index=False)
    queued=int(actions.action_status.eq("SIMULATED_QUEUED").sum())
    blocked=int(actions.action_status.eq("BLOCKED_NO_CONSENT").sum())
    print(f"Logged {len(actions):,} candidate actions: {queued:,} eligible simulations, {blocked:,} blocked. No messages sent.")

if __name__=="__main__":
    main()
