"""Data integrity, consent and business-rule checks for the demo pipeline."""
from pathlib import Path
import json
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/"config/project_config.json").read_text(encoding="utf-8"))
def main():
    c=pd.read_csv(ROOT/"data/raw/customers.csv")
    o=pd.read_csv(ROOT/"data/raw/orders.csv")
    carts=pd.read_csv(ROOT/"data/raw/cart_events.csv")
    e=pd.read_csv(ROOT/"data/raw/campaign_events.csv")
    a=pd.read_csv(ROOT/"data/processed/journey_actions.csv")
    seg=pd.read_csv(ROOT/"data/processed/customer_segments.csv")
    checks=[]
    def add(name,passed,detail,severity="HIGH"):
        checks.append({"check_name":name,"passed":bool(passed),"severity":severity,"detail":detail})
    add("Unique customer IDs",c.customer_id.is_unique,"Customer primary key must be unique.")
    add("Unique synthetic emails",c.email.is_unique,"Email identifiers must be unique.")
    add("No null customer keys",c.customer_id.notna().all(),"Customer key is mandatory.")
    add("Order foreign keys",o.customer_id.isin(c.customer_id).all(),"Every order must map to a known customer.")
    add("Cart foreign keys",carts.customer_id.isin(c.customer_id).all(),"Every cart event must map to a known customer.")
    add("Campaign event foreign keys",e.customer_id.isin(c.customer_id).all(),"Every campaign event must map to a known customer.")
    permission={"email":"email_consent","sms":"sms_consent","push":"push_consent"}
    lookup=c.set_index("customer_id")
    channel_ok=e.apply(lambda r: bool(lookup.loc[r.customer_id,permission[r.channel]]),axis=1)
    add("Channel-specific consent on simulated sends",e.consent_at_send.astype(bool).all() and channel_ok.all(),"Every simulated send must have the relevant channel permission.")
    queued=a[a.action_status.eq("SIMULATED_QUEUED")]
    blocked=a[a.action_status.eq("BLOCKED_NO_CONSENT")]
    add("No queued action without consent",queued.consent_granted.astype(bool).all(),"Only consent-eligible candidates can be queued.")
    add("No blocked action marked as sent",(~blocked.message_sent.astype(bool)).all(),"Blocked candidates must never be marked as sent.")
    add("All actions are simulation only",(~a.message_sent.astype(bool)).all(),"No real messages are sent by this repository.")
    add("Order values non-negative",(o.order_value_eur>=0).all(),"Order values must be non-negative.")
    add("Campaign revenue non-negative",(e.attributed_revenue_eur>=0).all(),"Attributed revenue must be non-negative.")
    add("Clicks require opens",(~e.clicked.astype(bool)|e.opened.astype(bool)).all(),"A click must be preceded by an open in this simplified event model.")
    add("Conversions require clicks",(~e.converted.astype(bool)|e.clicked.astype(bool)).all(),"A conversion must follow a click in this simplified event model.")
    add("Segment output covers all customers",len(seg)==len(c) and seg.customer_id.is_unique,"One segment record per customer.")
    add("No future campaign events",(pd.to_datetime(e.send_date)<=pd.Timestamp(CFG["as_of_date"])).all(),"Event dates must not exceed the project as-of date.")
    out=pd.DataFrame(checks)
    out.to_csv(ROOT/"reports/quality_check_results.csv",index=False)
    print(out.to_string(index=False))
    if not out.passed.all():
        raise SystemExit("One or more data quality checks failed.")
    print(f"All {len(out)} data quality checks passed.")

if __name__=="__main__":
    main()
