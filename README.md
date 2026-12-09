![Sumit Kumar Prajapat · Analytics & Business Intelligence · Analytics Engineering](assets/branding/hero.svg)

# Sumit Kumar Prajapat

**Engineering reliable data. Delivering meaningful intelligence.**

[Recruiter evidence](#recruiter-quick-review--evidence-by-role) · [Selected work](#selected-work) · [Technical ecosystem](#technical-ecosystem) · [Credentials](#certifications-and-exams) · [Connect](#connect)

## About me

I build SQL models and Power BI reports for decisions about promotions, provider audits and investment risk. My work starts with a business question and follows it through Azure ingestion, dimensional modelling and statistical analysis. Before I recommend action, I check the measure against its source and ask whether the evidence supports the decision.

## Recruiter quick review — evidence by role

**Target roles:** Data Analyst · Power BI Developer · BI Analyst · Analytics Engineer

| Capability | Demonstrated proof | Inspect the artifact |
| --- | --- | --- |
| Analytics engineering | Incremental dbt facts; staged transformations; 102 data tests + 6 unit tests | [Model architecture](https://github.com/Skpkush/grocery-retail-analytics#architecture) · [Build workflow](https://github.com/Skpkush/grocery-retail-analytics/blob/main/.github/workflows/dbt.yml) |
| BI development | 45 grocery DAX measures; 58/58 independently reconciled values | [Power BI project](https://github.com/Skpkush/grocery-retail-analytics/tree/main/powerbi) · [Reconciliation results](https://github.com/Skpkush/grocery-retail-analytics/blob/main/reports/reconciliation.md) |
| Data quality | 24/24 documented business checks; 4,836 unmatched-product lines quarantined rather than silently dropped | [Generated quality report](https://github.com/Skpkush/grocery-retail-analytics/blob/main/docs/data_quality.md) |
| SQL and analytical reasoning | Prior-purchase lookback, RFM segmentation, campaign placebo checks and explicit limits on causal claims | [Generated findings](https://github.com/Skpkush/grocery-retail-analytics/blob/main/reports/findings.md) |
| Cloud ingestion and BI debugging | Azure ADF → PostgreSQL; corrected fraud-provider scope from 440 to 506 | [Pipeline documentation](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics#azure-adf-pipeline) · [Root-cause and SQL evidence](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics/blob/v2-real-data/docs/exposure_reconciliation.md) |
| Financial analytics | 9,706,307 usable NAV records; historical walk-forward evaluation | [Generated metrics](https://github.com/Skpkush/mf-analytics-platform/blob/main/docs/metrics.json) · [Methodology](https://github.com/Skpkush/mf-analytics-platform/blob/main/docs/analysis/moderate_risk/README.md) |
| Governed BI automation | Read-only SQL validation and offline evaluation on synthetic orders | [Evaluation cases](https://github.com/Skpkush/bi-copilot/blob/main/evals/golden_questions.json) · [CI workflow](https://github.com/Skpkush/bi-copilot/blob/main/.github/workflows/ci.yml) |

**Start here:** [Grocery build history](https://github.com/Skpkush/grocery-retail-analytics/actions/workflows/dbt.yml) → [Power BI reconciliation](https://github.com/Skpkush/grocery-retail-analytics/blob/main/reports/reconciliation.md) → [Healthcare measure correction](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics/blob/v2-real-data/docs/exposure_reconciliation.md).

### Reproduce the flagship project

From the grocery repository root, using Python 3.11:

```bash
pip install -r requirements.txt -e .
dbt deps
dbt build --target ci
dbt docs generate --target ci
```

The CI sample contains 5,899 transaction lines from nine households; it does not require downloading the full dataset. The full-data results above are documented separately. [Build instructions](https://github.com/Skpkush/grocery-retail-analytics#run-it-locally).

These are independent portfolio projects, not claims of paid production experience. Results link to repository artifacts; credentials and in-progress skills are listed separately.


## Portfolio in numbers

![Scale and testing across my portfolio projects](assets/metrics/portfolio-metrics.svg)

The projects cover **1.46M+ grocery transaction lines**, **20.9M+ promotion records**, **9.7M+ daily mutual fund NAV records** and **558K+ healthcare claims**. The grocery warehouse has **102 dbt data tests** and **58 SQL-to-Power BI reconciliation checks**. QueryScratch offers **631 SQL practice questions**. [Metric definitions and sources](docs/portfolio-evidence.md)

## Selected work

### 01 · Grocery Retail Analytics · Flagship

[![Grocery Retail Analytics · Executive overview report](assets/projects/grocery-retail.svg)](https://github.com/Skpkush/grocery-retail-analytics)

**Do coupons reach households that would have bought anyway?** I modelled 1,469,307 transaction lines in DuckDB using incremental dbt facts and dimensional marts. Python placebo tests weakened the case for a campaign effect. Of 2,046 scored coupon redemptions, 50.6% came from households that had already bought the product. I’d test excluding recent buyers with a randomized holdout before changing the mailing list.

The warehouse has **102 dbt data tests and six unit tests**. Independent SQL calculations matched **58 of 58 Power BI values**. [Read the reconciliation report](https://github.com/Skpkush/grocery-retail-analytics/blob/main/reports/reconciliation.md)

[Explore the project](https://github.com/Skpkush/grocery-retail-analytics)

### 02 · Healthcare Insurance Claims Analytics

[![Healthcare Insurance Claims Analytics · Operations report](assets/projects/healthcare.svg)](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics)

**Which 50 provider files deserve the first audit slots?** Azure Data Factory loaded claims into PostgreSQL, where provider-level features fed a scikit-learn model and Power BI report. Across 558,211 claims and 5,410 providers, the top 50 files accounted for 35.3% of reimbursements to flagged providers. That measures exposure for an audit team to investigate.

[Explore the project](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics)

### 03 · Mutual Fund Analytics Platform

[![Mutual Fund Analytics Platform · Risk and volatility report](assets/projects/mutual-funds.svg)](https://github.com/Skpkush/mf-analytics-platform)

**Can a moderate-risk shortlist reduce drawdowns?** An Azure Data Factory pipeline and Azure SQL star schema feed Python risk screens, Power BI and Streamlit. Across 9,706,307 usable daily NAV records, the historical screen narrowed 179 funds to five. In 11 overlapping walk-forward windows, the shortlist’s average maximum drawdown was 3.62% versus 4.83% for peers, with similar returns.

[Explore the project](https://github.com/Skpkush/mf-analytics-platform)

### 04 · QueryScratch

[![QueryScratch · SQL learning platform](assets/projects/queryscratch.svg)](https://www.queryscratch.com/)

**How can someone practice SQL on a real engine before installing a database?** QueryScratch runs SQLite and PostgreSQL in the browser. Its 631-question catalogue includes 463 hands-on queries. Learners can change a query and compare the resulting rows with the expected output where provided.

[Open QueryScratch](https://www.queryscratch.com/)

### 05 · BI Copilot

[![BI Copilot · Chat and source citations](assets/projects/bi-copilot.svg)](https://github.com/Skpkush/bi-copilot)

**Did margin really fall by 8%?** BI Copilot compares document claims with SQL results from a shared metric layer. On 490 synthetic orders, product gross margin rose from 55.3% to 56.5%. Freight costs were missing, so the broader margin claim needed carrier invoices. Read-only SQL validation, citations and an offline CI evaluation gate make the answer inspectable.

[Explore the project](https://github.com/Skpkush/bi-copilot)

### 06 · Olist E-Commerce Analytics

[![Olist E-Commerce Analytics · Sales intelligence report](assets/projects/olist.svg)](https://github.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard)

**How many buyers actually return?** An Azure pipeline loads eight source tables into PostgreSQL for dimensional modelling and Power BI reporting. Measuring retention on the stable buyer ID reveals that about 97% of 96,096 unique customers ordered once. Using the per-order ID would hide repeat purchases entirely.

[Explore the project](https://github.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard)

## Technical ecosystem

![Six layers of demonstrated skills from ingestion to reliability](assets/architecture/technical-ecosystem.svg)

<details>
<summary>Explore the tools by layer</summary>

- **Data ingestion** · Azure Data Factory, APIs and CSV extracts.
- **Data storage** · PostgreSQL, Azure SQL and DuckDB.
- **Data transformation** · SQL, Python, dbt and dimensional modelling.
- **Analytics and statistics** · pandas, NumPy, statsmodels and scikit-learn.
- **Business intelligence** · Power BI, DAX, Power Query and Streamlit.
- **Engineering and reliability** · Git, GitHub Actions, pytest, data quality checks and dbt tests.

</details>

## How I engineer data

![Raw data → ingestion → storage → transformation → analytics marts → semantic layer → business intelligence](assets/architecture/data-architecture.svg)

In the grocery project, dbt rebuilds whole trading days to preserve the grain of each sales line. Lineage traces each report measure back to the source, fixture tests run in CI, and independent SQL checks reconcile DAX results. In BI Copilot, shared definitions and a query audit log make governance visible at the point where someone asks a question.

## Certifications and exams

| Microsoft exam | Credential area |
| --- | --- |
| **DP-600 · Passed** | [Fabric Analytics Engineer Associate](https://learn.microsoft.com/en-us/credentials/certifications/fabric-analytics-engineer-associate/) |
| PL-300 | [Power BI Data Analyst Associate](https://learn.microsoft.com/en-us/credentials/certifications/data-analyst-associate/) |
| AZ-900 | [Azure Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/azure-fundamentals/) |
| DP-900 | [Azure Data Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/azure-data-fundamentals/) |

## Inside QueryScratch

I built QueryScratch as an independent SQL learning platform. Start with a dataset in the playground, write a query, then move into a structured practice track or one of five timed mock interviews. SQLite and PostgreSQL run directly in the browser. On exercises with an expected result, the platform checks the returned rows automatically.

[Try the playground](https://www.queryscratch.com/playground) · [Browse the platform](https://www.queryscratch.com/)

## Current development

| Focus | What I’m working toward |
| --- | --- |
| Microsoft Fabric | Build a lakehouse and publish a semantic model after passing DP-600. |
| Azure Databricks, Delta Lake and Unity Catalog | Implement incremental ingestion and govern table access. |
| Enterprise Power BI and production observability | Practice deployment, refresh monitoring and incident diagnosis. |

## Connect

![Let's turn complex data into reliable, actionable intelligence.](assets/branding/footer.svg)

I’m open to analytics engineering, data analyst and Power BI roles. [Email me](mailto:sumitkprajapat29@gmail.com) · [LinkedIn](https://www.linkedin.com/in/sumit-k-prajapat/) · [Professional portfolio](https://skpkush.github.io/Sumitkprajapat/) · [GitHub repositories](https://github.com/Skpkush?tab=repositories) · [QueryScratch](https://www.queryscratch.com/)
