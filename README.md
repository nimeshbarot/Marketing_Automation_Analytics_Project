# Customer Lifecycle Marketing Automation & Analytics

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![SQL](https://img.shields.io/badge/SQL-SQLite-lightgrey)
![Power%20BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)
![Status](https://img.shields.io/badge/Status-Portfolio%20Project-success)

A reproducible portfolio project demonstrating practical marketing operations workflows: customer segmentation, consent-aware lifecycle journeys, campaign performance reporting, email-template QA, UTM tracking, A/B test analysis and data-quality controls.

> **Data and ethics notice:** all customers, addresses, purchases, cart events, campaign sends and engagement outcomes in this repository are synthetic. Email addresses use the reserved `.test` domain. Journey actions are simulated; this project does not connect to a CRM or email service provider and does not send messages.

## Business scenario

A fictional e-commerce retailer wants to coordinate lifecycle communications across email, SMS and push notifications. The prototype prepares customer audiences, checks channel-specific marketing permissions, records eligible and blocked journey candidates, analyses campaign outcomes and prepares reporting tables for Power BI.

## What this project demonstrates

- **Python:** reproducible data generation, customer segmentation, campaign rules, UTM builder, quality checks and report generation.
- **SQL:** relational schema, foreign keys, indexes, campaign analysis, audience analysis and consent audits.
- **Marketing operations:** welcome, cart recovery, post-purchase, winback and VIP journey configuration.
- **Email production:** six complete responsive HTML email documents, reusable personalization placeholders, unsubscribe/preferences links and tracked CTA URLs.
- **Campaign QA:** structural checks for HTML, responsive layout, tracking, unsubscribe links, balanced template variables and absence of JavaScript.
- **Analytics:** delivery, open, click, click-to-open, conversion and attributed-revenue measures; descriptive A/B comparisons.
- **Power BI:** prepared campaign, daily trend, audience and experiment tables plus a dashboard build guide.
- **Excel:** generated multi-sheet review workbook.

## Technology

Python 3.10+, pandas, NumPy, SQLite, SQL, HTML/CSS, Excel (openpyxl) and Power BI Desktop.

## Quick start (Windows PowerShell)

1. Install Python 3.10 or newer.
2. Open this repository folder in VS Code.
3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Run the complete pipeline:

   ```powershell
   python src/run_all.py
   ```

6. Run automated tests:

   ```powershell
   python -m unittest discover -s tests -v
   ```

The pipeline regenerates the synthetic source datasets, segments customers, evaluates journey rules, creates UTM examples, builds Power BI tables and A/B analysis, creates the SQLite database, runs QA and refreshes the Excel workbook.

## Repository structure

```text
.
├── .github/workflows/       # Continuous integration
├── config/                  # Reproducible project settings
├── data/
│   ├── raw/                 # Synthetic customers, orders, carts, campaign events
│   └── processed/           # Segments, actions, KPIs, SQLite database
├── docs/                    # Architecture, workflow, data dictionary, interview notes
├── email_templates/         # Responsive HTML, SMS and push copy examples
├── reports/                 # QA outputs, Excel workbook, Power BI guide
├── sql/                     # Database schema and analytical queries
├── src/                     # Reproducible Python pipeline
└── tests/                   # Automated tests
```

## Data model

- `customers` is the parent table for orders, cart events and campaign events.
- `orders` contains order-level facts.
- `cart_events` contains abandoned-cart events and synthetic recovery outcomes.
- `campaign_events` contains synthetic send and engagement events.
- `customer_segments` and `journey_actions` are generated operational outputs.

The SQLite database is built at `data/processed/marketing_operations.sqlite`. Its schema includes primary keys, foreign keys, `CHECK` constraints, indexes and a campaign-performance view.

## Main outputs

| Output | Purpose |
|---|---|
| `data/processed/customer_segments.csv` | One lifecycle/RFM-style segment per customer |
| `data/processed/journey_actions.csv` | Candidate actions marked simulated-queued or blocked for missing consent |
| `data/processed/campaign_kpis.csv` | Campaign/channel performance for Power BI |
| `data/processed/daily_campaign_kpis.csv` | Daily campaign trend data |
| `data/processed/audience_summary.csv` | Segment and country audience summary |
| `data/processed/ab_test_results.csv` | Descriptive A/B variant comparison |
| `data/processed/marketing_operations.sqlite` | Relational SQLite database |
| `reports/marketing_operations_workbook.xlsx` | Multi-sheet Excel workbook |
| `reports/quality_check_results.csv` | Data quality validation results |
| `reports/campaign_qa_results.csv` | HTML and tracking QA results |

## Power BI

Import the following tables from CSV:

- `data/raw/campaign_events.csv`
- `data/processed/campaign_kpis.csv`
- `data/processed/daily_campaign_kpis.csv`
- `data/processed/customer_segments.csv`
- `data/processed/audience_summary.csv`
- `data/processed/ab_test_results.csv`
- `reports/quality_check_results.csv`
- `reports/campaign_qa_results.csv`

Follow `reports/POWER_BI_GUIDE.md` for model relationships, DAX measures and suggested report pages.

## Project limitations and responsible interpretation

- This is a **portfolio prototype**, not a production marketing automation platform.
- No live CRM, ESP, CDP or advertising account is connected.
- No emails, SMS or push notifications are sent.
- Channel consent flags are simplified portfolio fields, not legal evidence of consent.
- Real deployments require consent provenance, timestamp, purpose, jurisdiction, suppression lists, unsubscribe processing, frequency caps, deliverability monitoring, access controls and audit logs.
- Email QA in this project is structural. It does not replace inbox rendering tests across Outlook, Gmail, Apple Mail or mobile devices.
- A/B test outputs are descriptive calculations on synthetic data. They are not a pre-registered, randomized or statistically powered experiment.
- Open tracking is affected by privacy features and image proxying; interpret opens cautiously.

## Tailoring to the Marketing Operations role

See `reports/ROLE_REQUIREMENTS_MAPPING.md` for a transparent mapping from common marketing operations requirements to project evidence and the areas that would still require hands-on platform experience.

## Suggested interview summary

“I built a simulated customer lifecycle marketing operations workflow for a fictional e-commerce retailer. I used Python and SQL to prepare customer and campaign data, segment customers, and evaluate welcome, cart recovery, post-purchase, winback and VIP journeys. The rules check channel-specific consent and log candidates that are eligible or blocked. I created responsive HTML email templates, UTM tracking examples, campaign QA checks, A/B comparison outputs and Power BI-ready reporting tables. All data is synthetic and no messages are sent.”

## Publishing to GitHub

Follow `GITHUB_UPLOAD_GUIDE.md` to publish the extracted project files to a new GitHub repository. The guide includes both browser upload and Git commands. The `.html` templates should be opened in a browser for visual preview; VS Code displays their source code.

## License

The source code and documentation are provided under the MIT License. Synthetic datasets are generated specifically for this project and are fictional.
