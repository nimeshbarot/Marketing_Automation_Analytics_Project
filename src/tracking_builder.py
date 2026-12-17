"""Build deterministic example tracking URLs without sending traffic."""
from pathlib import Path
from urllib.parse import urlparse, parse_qsl, urlencode, urlunparse
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]

def add_utm(url,source,medium,campaign,content=None):
    parts=urlparse(url)
    params=dict(parse_qsl(parts.query,keep_blank_values=True))
    params.update({"utm_source":source,"utm_medium":medium,"utm_campaign":campaign})
    if content: params["utm_content"]=content
    return urlunparse(parts._replace(query=urlencode(params)))

def main():
    examples=[
        ("welcome_series","email","A","https://shop.example.test/welcome"),
        ("cart_recovery","sms","B","https://shop.example.test/cart"),
        ("vip_reorder","push","A","https://shop.example.test/vip")
    ]
    rows=[{"campaign":c,"channel":ch,"variant":v,"url":add_utm(url,"lifecycle",ch,c,v)} for c,ch,v,url in examples]
    pd.DataFrame(rows).to_csv(ROOT/"data/processed/tracking_examples.csv",index=False)
    print("Created UTM tracking examples.")

if __name__=="__main__":
    main()
