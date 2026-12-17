# Interview talking points

## 60-second explanation

“I built a customer lifecycle marketing operations prototype for a fictional e-commerce retailer. I used Python and SQL to prepare customer, order, cart and campaign data; calculate lifecycle segments; and evaluate welcome, cart recovery, post-purchase, winback and VIP journey rules. The journey engine checks channel-specific permission and logs eligible candidates separately from blocked candidates. I also created responsive HTML email templates, UTM tracking examples, automated template QA, descriptive A/B comparisons and Power BI-ready reporting tables. The dataset and campaign outcomes are synthetic, and the prototype does not send messages.”

## Likely questions

**How did you handle consent?**
Each journey candidate is checked against the permission flag for its intended channel. Eligible candidates are logged as simulated-queued; candidates without permission are blocked. A production system would need auditable consent evidence, unsubscribe synchronization and suppression lists.

**What did you automate?**
The repeatable pipeline generates demo data, segments customers, evaluates journey rules, builds tracking URLs and reporting tables, creates a SQLite database, runs QA and refreshes an Excel workbook.

**How do you measure campaign performance?**
I report delivery rate, open rate, click-through rate, click-to-open rate, conversion rate and attributed revenue. I document denominators because KPI definitions must be consistent.

**How would you improve the A/B test?**
Use randomized assignment at customer level, define one primary metric and attribution window in advance, estimate sample size, prevent cross-variant contamination and evaluate results after the planned duration. The current comparison is descriptive only.

**What is not implemented?**
There is no live CRM/ESP connection, campaign scheduling service, real-time event trigger, actual send, unsubscribe webhook or production deliverability monitoring. Those require platform access and operational controls.
