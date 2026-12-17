"""Run with: python -m unittest discover -s tests -v"""
from pathlib import Path
import sqlite3
import unittest
import pandas as pd

ROOT=Path(__file__).resolve().parents[1]

class ProjectTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.customers=pd.read_csv(ROOT/"data/raw/customers.csv")
        cls.orders=pd.read_csv(ROOT/"data/raw/orders.csv")
        cls.carts=pd.read_csv(ROOT/"data/raw/cart_events.csv")
        cls.events=pd.read_csv(ROOT/"data/raw/campaign_events.csv")
        cls.actions=pd.read_csv(ROOT/"data/processed/journey_actions.csv")

    def test_all_required_raw_data_exists(self):
        for name in ["customers.csv","orders.csv","cart_events.csv","campaign_events.csv"]:
            self.assertTrue((ROOT/"data/raw"/name).exists(),name)

    def test_customer_ids_and_emails_are_unique(self):
        self.assertTrue(self.customers.customer_id.is_unique)
        self.assertTrue(self.customers.email.is_unique)

    def test_all_foreign_keys_resolve(self):
        known=set(self.customers.customer_id)
        self.assertTrue(set(self.orders.customer_id).issubset(known))
        self.assertTrue(set(self.carts.customer_id).issubset(known))
        self.assertTrue(set(self.events.customer_id).issubset(known))

    def test_all_simulated_sends_have_channel_consent(self):
        lookup=self.customers.set_index("customer_id")
        permission={"email":"email_consent","sms":"sms_consent","push":"push_consent"}
        for row in self.events.itertuples():
            self.assertTrue(bool(getattr(lookup.loc[row.customer_id],permission[row.channel])))
            self.assertTrue(bool(row.consent_at_send))

    def test_journey_engine_blocks_missing_consent(self):
        queued=self.actions[self.actions.action_status.eq("SIMULATED_QUEUED")]
        blocked=self.actions[self.actions.action_status.eq("BLOCKED_NO_CONSENT")]
        self.assertTrue(queued.consent_granted.astype(bool).all())
        self.assertFalse(blocked.message_sent.astype(bool).any())
        self.assertFalse(self.actions.message_sent.astype(bool).any())

    def test_event_funnel_logic(self):
        self.assertTrue((~self.events.clicked.astype(bool)|self.events.opened.astype(bool)).all())
        self.assertTrue((~self.events.converted.astype(bool)|self.events.clicked.astype(bool)).all())

    def test_html_templates_are_full_documents(self):
        templates=list((ROOT/"email_templates").glob("*.html"))
        self.assertGreaterEqual(len(templates),6)
        for path in templates:
            content=path.read_text(encoding="utf-8").lower()
            self.assertIn("<!doctype html>",content,path.name)
            self.assertIn("</html>",content,path.name)
            self.assertIn("unsubscribe_url",content,path.name)
            self.assertIn("utm_source=",content,path.name)

    def test_qa_reports_pass(self):
        for path in ["reports/quality_check_results.csv","reports/campaign_qa_results.csv"]:
            report=pd.read_csv(ROOT/path)
            self.assertTrue(report.passed.all(),path)

    def test_sqlite_database_and_view_work(self):
        db=ROOT/"data/processed/marketing_operations.sqlite"
        self.assertTrue(db.exists())
        with sqlite3.connect(db) as con:
            count=con.execute("SELECT COUNT(*) FROM campaign_events").fetchone()[0]
            self.assertEqual(count,len(self.events))
            rows=con.execute("SELECT COUNT(*) FROM vw_campaign_performance").fetchone()[0]
            self.assertGreater(rows,0)
            self.assertEqual(con.execute("PRAGMA foreign_key_check").fetchall(),[])

    def test_power_bi_outputs_exist(self):
        for name in ["campaign_kpis.csv","daily_campaign_kpis.csv","audience_summary.csv","ab_test_results.csv"]:
            self.assertTrue((ROOT/"data/processed"/name).exists(),name)

    def test_all_documented_sql_queries_execute(self):
        import sqlite3
        sql=(ROOT/"sql/analysis_queries.sql").read_text(encoding="utf-8")
        clean="\n".join(line for line in sql.splitlines() if not line.strip().startswith("--"))
        statements=[part.strip() for part in clean.split(";") if part.strip()]
        with sqlite3.connect(ROOT/"data/processed/marketing_operations.sqlite") as con:
            for statement in statements:
                con.execute(statement).fetchall()

    def test_github_upload_guide_exists(self):
        self.assertTrue((ROOT/"GITHUB_UPLOAD_GUIDE.md").exists())

if __name__=="__main__":
    unittest.main()
