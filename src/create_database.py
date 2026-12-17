"""Build a constrained SQLite database from the generated CSV files."""
from pathlib import Path
import sqlite3
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]
DB=ROOT/"data/processed/marketing_operations.sqlite"

def main():
    if DB.exists(): DB.unlink()
    with sqlite3.connect(DB) as con:
        con.execute("PRAGMA foreign_keys=ON")
        con.executescript((ROOT/"sql/schema.sql").read_text(encoding="utf-8"))
        for table,filename in [
            ("customers","customers.csv"),("orders","orders.csv"),
            ("cart_events","cart_events.csv"),("campaign_events","campaign_events.csv")
        ]:
            frame=pd.read_csv(ROOT/"data/raw"/filename)
            frame=frame.where(pd.notna(frame),None)
            frame.to_sql(table,con,if_exists="append",index=False)
        violations=con.execute("PRAGMA foreign_key_check").fetchall()
        if violations:
            raise RuntimeError(f"Foreign key violations: {violations[:5]}")
        count=con.execute("SELECT COUNT(*) FROM campaign_events").fetchone()[0]
    print(f"Built SQLite database with foreign keys and indexes ({count:,} campaign events).")

if __name__=="__main__":
    main()
