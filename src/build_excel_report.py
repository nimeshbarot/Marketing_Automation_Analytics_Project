"""Build a formatted workbook of project outputs for review."""
from pathlib import Path
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo

ROOT=Path(__file__).resolve().parents[1]
def main():
    output=ROOT/"reports/marketing_operations_workbook.xlsx"
    sheets=[
        ("Campaign KPIs","data/processed/campaign_kpis.csv",None),
        ("Daily KPIs","data/processed/daily_campaign_kpis.csv",None),
        ("A-B Test Results","data/processed/ab_test_results.csv",None),
        ("Audience Summary","data/processed/audience_summary.csv",None),
        ("Journey Actions","data/processed/journey_actions.csv",1000),
        ("Data QA","reports/quality_check_results.csv",None),
        ("Campaign QA","reports/campaign_qa_results.csv",None),
        ("Campaign Config","data/processed/campaign_configuration.csv",None)
    ]
    with pd.ExcelWriter(output,engine="openpyxl") as writer:
        start=pd.DataFrame([
            ["Project","Customer Lifecycle Marketing Automation & Analytics"],
            ["Purpose","Portfolio demonstration for marketing operations and automation workflows."],
            ["Data notice","All records and outcomes are synthetic. No real customers are contacted."],
            ["Execution","Run python src/run_all.py from the repository root to regenerate outputs."],
            ["Interpretation","A/B comparisons are descriptive only, not powered experiments."],
            ["Action safety","Journey actions are simulated; no email, SMS or push messages are sent."]
        ],columns=["Item","Description"])
        start.to_excel(writer,sheet_name="Start Here",index=False)
        for sheet,path,limit in sheets:
            df=pd.read_csv(ROOT/path)
            if limit: df=df.head(limit)
            df.to_excel(writer,sheet_name=sheet,index=False)
        wb=writer.book
        header_fill=PatternFill("solid",fgColor="17365D")
        header_font=Font(color="FFFFFF",bold=True)
        for ws in wb.worksheets:
            ws.freeze_panes="A2"
            ws.auto_filter.ref=ws.dimensions
            ws.sheet_view.showGridLines=False
            ws.row_dimensions[1].height=25
            for cell in ws[1]:
                cell.fill=header_fill
                cell.font=header_font
                cell.alignment=Alignment(vertical="center",wrap_text=True)
            for col in ws.columns:
                letter=col[0].column_letter
                max_len=max((len(str(cell.value)) if cell.value is not None else 0) for cell in col[:500])
                ws.column_dimensions[letter].width=min(max(max_len+2,13),42)
            # Apply readable number formats based on field names.
            headers={cell.column: str(cell.value or "").lower() for cell in ws[1]}
            for col_idx,header in headers.items():
                if "rate" in header or "lift" in header:
                    for row in range(2,ws.max_row+1):
                        ws.cell(row,col_idx).number_format="0.00%"
                elif "revenue_eur" in header or "cart_value_eur" in header or "spend_eur" in header:
                    for row in range(2,ws.max_row+1):
                        ws.cell(row,col_idx).number_format='€#,##0.00'
            # Excel tables make filtering and sorting convenient.
            if ws.max_row>1 and ws.max_column>1:
                safe="T_"+''.join(ch for ch in ws.title if ch.isalnum())[:20]
                table=Table(displayName=safe,ref=ws.dimensions)
                table.tableStyleInfo=TableStyleInfo(name="TableStyleMedium2",showFirstColumn=False,showLastColumn=False,showRowStripes=True,showColumnStripes=False)
                ws.add_table(table)
    print(f"Built formatted workbook: {output}")

if __name__=="__main__":
    main()
