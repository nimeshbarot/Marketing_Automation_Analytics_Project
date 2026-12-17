# Solution architecture

```mermaid
flowchart TD
    A[Deterministic synthetic data generator] --> B[Raw CSV tables]
    B --> C[Customer segmentation]
    B --> D[Campaign event analysis]
    C --> E[Consent-aware journey rules]
    E --> F[Journey action log]
    B --> G[SQLite database]
    C --> H[Audience reporting]
    D --> I[Campaign KPIs and A/B analysis]
    J[HTML email templates] --> K[Campaign template QA]
    L[UTM builder] --> M[Tracking examples]
    F --> N[Data quality checks]
    I --> O[Power BI and Excel outputs]
    H --> O
    K --> P[QA reports]
    M --> P
```

## Operational flow

1. Generate deterministic synthetic source data using a fixed random seed.
2. Aggregate completed orders to calculate customer recency, frequency and spend.
3. Assign lifecycle segments and channel eligibility flags.
4. Evaluate journey candidates. A candidate is only marked `SIMULATED_QUEUED` when the required channel permission is present; otherwise it is `BLOCKED_NO_CONSENT`.
5. Build campaign and audience aggregates for reporting.
6. Compare A/B variants descriptively.
7. Load source tables into SQLite with relational constraints.
8. Validate source data, journey rules, HTML templates and tracking links.
9. Refresh the Excel workbook and load CSV outputs into Power BI.

## Production extension

A production implementation would replace the synthetic generator with governed CRM/event ingestion and connect to an approved ESP sandbox. A human approval step, suppression logic, channel-specific consent evidence, frequency caps, unsubscribe synchronization, delivery webhooks, audit logging and monitoring would be required before any campaign could be activated.
