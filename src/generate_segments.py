"""Create reproducible customer lifecycle and RFM-style segments."""
from pathlib import Path
import json
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
CFG=json.loads((ROOT/"config/project_config.json").read_text(encoding="utf-8"))
AS_OF=pd.Timestamp(CFG["as_of_date"])

def main():
    customers=pd.read_csv(ROOT/"data/raw/customers.csv",parse_dates=["signup_date"])
    orders=pd.read_csv(ROOT/"data/raw/orders.csv",parse_dates=["order_date"])
    completed=orders[orders.order_status.eq("completed")]
    agg=completed.groupby("customer_id").agg(
        last_order_date=("order_date","max"),
        completed_order_count=("order_id","count"),
        total_spend_eur=("order_value_eur","sum")
    ).reset_index()
    result=customers.merge(agg,on="customer_id",how="left")
    result["completed_order_count"]=result.completed_order_count.fillna(0).astype(int)
    result["total_spend_eur"]=result.total_spend_eur.fillna(0).round(2)
    result["days_since_last_order"]=(AS_OF-result.last_order_date).dt.days
    result["days_since_last_order"]=result.days_since_last_order.astype("Int64")
    result["segment"]="No Purchase"
    result.loc[result.completed_order_count.eq(1),"segment"]="One-time"
    result.loc[result.completed_order_count.between(2,4),"segment"]="Occasional"
    result.loc[result.completed_order_count.ge(5),"segment"]="Loyal"
    result.loc[result.completed_order_count.ge(5)&result.total_spend_eur.ge(250),"segment"]="VIP"
    result.loc[result.days_since_last_order.ge(CFG["recency_days_for_winback"]).fillna(False)&result.completed_order_count.gt(0),"segment"]="At Risk"
    result["lifecycle_stage"]="Active"
    result.loc[result.completed_order_count.eq(0),"lifecycle_stage"]="Lead"
    result.loc[result.days_since_last_order.ge(CFG["recency_days_for_winback"]).fillna(False),"lifecycle_stage"]="Winback"
    result["is_email_eligible"]=result.email_consent.astype(bool)
    result["is_sms_eligible"]=result.sms_consent.astype(bool)
    result["is_push_eligible"]=result.push_consent.astype(bool)
    out=ROOT/"data/processed/customer_segments.csv"
    result.to_csv(out,index=False)
    print(f"Wrote {len(result):,} customer segments to {out}")

if __name__=="__main__":
    main()
