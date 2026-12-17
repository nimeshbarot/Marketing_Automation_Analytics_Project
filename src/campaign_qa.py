"""Structural QA for portfolio HTML email templates and tracking examples."""
from pathlib import Path
from html.parser import HTMLParser
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags=[]
        self.links=[]
        self.images_without_alt=0
        self.scripts=0
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        self.tags.append(tag)
        if tag=="a": self.links.append(attrs.get("href",""))
        if tag=="img" and "alt" not in attrs: self.images_without_alt+=1
        if tag=="script": self.scripts+=1

def main():
    results=[]
    def add(name,passed,detail):
        results.append({"check":name,"passed":bool(passed),"detail":detail})
    templates=sorted((ROOT/"email_templates").glob("*.html"))
    for path in templates:
        source=path.read_text(encoding="utf-8")
        lower=source.lower()
        parser=AuditParser()
        parser.feed(source)
        placeholders_balanced=source.count("{{")==source.count("}}")
        required=["<!doctype html>","<html lang=","<head>","<body>","</html>","name=","viewport","@media","role=","presentation","unsubscribe_url","utm_source="]
        add(f"{path.name}: complete responsive HTML",all(x in lower for x in required),"Must be a complete document with mobile viewport, responsive CSS and email-safe table layout.")
        add(f"{path.name}: valid unsubscribe placeholder","{{ unsubscribe_url }}" in source,"An unsubscribe destination placeholder must be present.")
        add(f"{path.name}: tracked CTA link",any("utm_source=" in link for link in parser.links),"At least one anchor must contain UTM tracking parameters.")
        add(f"{path.name}: balanced template placeholders",placeholders_balanced,"Opening and closing template braces must balance.")
        add(f"{path.name}: no JavaScript",parser.scripts==0,"Email templates must not depend on JavaScript.")
        add(f"{path.name}: image alt text",parser.images_without_alt==0,"Every image must have alternative text.")
        add(f"{path.name}: links use placeholders or HTTPS",all((not link) or link.startswith(("https://","{{")) for link in parser.links),"Links should use HTTPS or a template placeholder.")
    tracking=pd.read_csv(ROOT/"data/processed/tracking_examples.csv")
    add("Tracking: source parameter",tracking.url.str.contains("utm_source=").all(),"Every generated URL includes utm_source.")
    add("Tracking: medium parameter",tracking.url.str.contains("utm_medium=").all(),"Every generated URL includes utm_medium.")
    add("Tracking: campaign parameter",tracking.url.str.contains("utm_campaign=").all(),"Every generated URL includes utm_campaign.")
    result=pd.DataFrame(results)
    result.to_csv(ROOT/"reports/campaign_qa_results.csv",index=False)
    print(result.to_string(index=False))
    if not result.passed.all():
        raise SystemExit("Campaign template QA failed.")
    print(f"All {len(result)} campaign QA checks passed across {len(templates)} HTML templates.")

if __name__=="__main__":
    main()
