"""Run the complete reproducible project pipeline from the repository root."""
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=[
    "generate_demo_data.py",
    "generate_segments.py",
    "run_campaign_rules.py",
    "tracking_builder.py",
    "build_dashboard_data.py",
    "analyze_ab_tests.py",
    "create_database.py",
    "quality_checks.py",
    "campaign_qa.py",
    "build_excel_report.py"
]
for script in SCRIPTS:
    print(f"\n===== {script} =====",flush=True)
    subprocess.run([sys.executable,str(ROOT/"src"/script)],cwd=ROOT,check=True)
print("\nPipeline completed successfully.")
