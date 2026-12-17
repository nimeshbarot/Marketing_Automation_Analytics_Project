# Validation summary

This report records the local validation run for the checked-in project snapshot.

| Validation | Result |
|---|---:|
| Full reproducible pipeline | Passed |
| Python source compilation | Passed |
| Automated unit/integration tests | 12 passed |
| Data quality checks | 16/16 passed |
| HTML and tracking QA checks | 45/45 passed |
| SQL analytical queries | 5/5 executed successfully |
| SQLite foreign-key check | Passed |
| Excel workbook open/read check | Passed |

## Generated data volume

- Customers: 1,500
- Orders: 5,200
- Cart events: 1,100
- Campaign events: 3,134
- Journey candidates: 2,166

## Important interpretation

All data is synthetic. Campaign and journey outcomes are simulated. No live CRM or ESP integration exists and no messages are sent. HTML checks are structural and do not replace rendering tests in real email clients.
