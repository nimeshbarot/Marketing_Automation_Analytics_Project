"""Export Power BI-ready campaign and audience aggregates."""
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]

def add_rates(df):
    df["delivery_rate"]=df["delivered"]/df["sends"].replace(0,pd.NA)
    df["open_rate"]=df["opens"]/df["delivered"].replace(0,pd.NA)
    df["click_through_rate"]=df["clicks"]/df["delivered"].replace(0,pd.NA)
    df["click_to_open_rate"]=df["clicks"]/df["opens"].replace(0,pd.NA)
    df["conversion_rate"]=df["conversions"]/df["delivered"].replace(0,pd.NA)
    return df.fillna(0)

def main():
    events=pd.read_csv(ROOT/"data/raw/campaign_events.csv")
    summary=events.groupby(["campaign_name","channel"],as_index=False).agg(
        sends=("event_id","count"),delivered=("delivered","sum"),opens=("opened","sum"),
        clicks=("clicked","sum"),conversions=("converted","sum"),
        attributed_revenue_eur=("attributed_revenue_eur","sum"))
    add_rates(summary).to_csv(ROOT/"data/processed/campaign_kpis.csv",index=False)
    daily=events.groupby(["send_date","campaign_name","channel"],as_index=False).agg(
        sends=("event_id","count"),delivered=("delivered","sum"),opens=("opened","sum"),
        clicks=("clicked","sum"),conversions=("converted","sum"),
        attributed_revenue_eur=("attributed_revenue_eur","sum"))
    add_rates(daily).to_csv(ROOT/"data/processed/daily_campaign_kpis.csv",index=False)
    segments=pd.read_csv(ROOT/"data/processed/customer_segments.csv")
    audience=segments.groupby(["segment","country"],as_index=False).agg(
        customers=("customer_id","count"),email_opt_in=("email_consent","sum"),
        sms_opt_in=("sms_consent","sum"),push_opt_in=("push_consent","sum"))
    audience.to_csv(ROOT/"data/processed/audience_summary.csv",index=False)
    print("Exported campaign, daily and audience dashboard tables.")

if __name__=="__main__":
    main()
