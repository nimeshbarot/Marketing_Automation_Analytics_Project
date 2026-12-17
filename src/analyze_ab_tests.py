"""Descriptive two-proportion A/B analysis; synthetic data, not a powered experiment."""
from pathlib import Path
import math
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]

def two_sided_p_value(a_success,a_total,b_success,b_total):
    if min(a_total,b_total)==0:
        return None
    p_pool=(a_success+b_success)/(a_total+b_total)
    se=math.sqrt(p_pool*(1-p_pool)*(1/a_total+1/b_total)) if 0<p_pool<1 else 0
    if se==0:
        return 1.0
    z=((b_success/b_total)-(a_success/a_total))/se
    return math.erfc(abs(z)/math.sqrt(2))

def main():
    df=pd.read_csv(ROOT/"data/raw/campaign_events.csv")
    rows=[]
    for campaign,grp in df.groupby("campaign_name"):
        stats={}
        for variant in ["A","B"]:
            g=grp[grp.ab_variant.eq(variant)]
            denom=int(g.delivered.sum())
            conv=int(g.converted.sum())
            stats[variant]={"sends":len(g),"delivered":denom,"conversions":conv,
                            "conversion_rate":conv/denom if denom else 0}
        a,b=stats["A"],stats["B"]
        rows.append({
            "campaign_name":campaign,
            "variant_a_delivered":a["delivered"],"variant_a_conversions":a["conversions"],
            "variant_a_conversion_rate":a["conversion_rate"],
            "variant_b_delivered":b["delivered"],"variant_b_conversions":b["conversions"],
            "variant_b_conversion_rate":b["conversion_rate"],
            "absolute_lift_b_minus_a":b["conversion_rate"]-a["conversion_rate"],
            "two_sided_p_value_descriptive":two_sided_p_value(a["conversions"],a["delivered"],b["conversions"],b["delivered"]),
            "interpretation_note":"Synthetic descriptive comparison only; not a pre-registered or powered experiment."
        })
    out=ROOT/"data/processed/ab_test_results.csv"
    pd.DataFrame(rows).to_csv(out,index=False)
    print(f"Created descriptive A/B comparison for {len(rows)} campaigns.")

if __name__=="__main__":
    main()
