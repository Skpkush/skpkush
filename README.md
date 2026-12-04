![Sumit Kumar Prajapat · Analytics & Business Intelligence · Analytics Engineering](assets/hero.svg)

**Transforming raw data into tested data models, reliable business metrics, and actionable decisions.**

[LinkedIn](https://www.linkedin.com/in/sumit-k-prajapat/) · [Portfolio](https://skpkush.github.io/Sumitkprajapat/) · [Email](mailto:sumitkprajapat29@gmail.com) · [QueryScratch](https://www.queryscratch.com/)

## About me

I build analytics from source to report: Azure ingestion pipelines, SQL and dimensional models, incremental dbt transformations, and Power BI reporting with DAX. I use Python for statistical analysis and model evaluation, and use data tests, lineage, CI and SQL-to-DAX reconciliation to check that results are reproducible. My portfolio spans retail promotions, financial risk, healthcare claims and e-commerce retention. My background in BFSI informs how I approach insurance and investment data.

I passed **Microsoft Exam DP-600** and am open to Data Analyst, Power BI Developer, BI Analyst, Business Intelligence Developer and Analytics Engineer roles.

## Portfolio at a glance

![1.46M+ grocery transaction lines, 20.9M+ promotion records, 9.7M+ usable daily NAV records, 558K+ healthcare claims, 102 dbt data tests, 58 Power BI–SQL checks and 631 SQL practice questions.](assets/portfolio-metrics.svg)

[Metric definitions, project sources and limitations](docs/portfolio-evidence.md)

## Featured projects

### Grocery Retail Analytics

[![50.6% of scored redemptions came from prior buyers](assets/project-cards/grocery.svg)](https://github.com/Skpkush/grocery-retail-analytics)

**Can coupon targeting generate incremental sales?**

- **Architecture** · dbt + DuckDB → incremental facts → dimensional marts → Power BI and Python
- **Evidence** · 102 dbt data tests, 6 unit tests and 58 of 58 Power BI–SQL checks matched.
- **Finding** · 50.6% of 2,046 scored redemptions came from prior buyers. The campaign placebo checks failed, so a randomized holdout is the next step.

[View repository](https://github.com/Skpkush/grocery-retail-analytics) · [Power BI–SQL reconciliation](https://github.com/Skpkush/grocery-retail-analytics/blob/main/reports/reconciliation.md)

### Healthcare Insurance Claims Analytics

[![35.3% of flagged reimbursement in the top 50](assets/project-cards/healthcare.svg)](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics)

**Which provider files should a team with 50 audit slots review first?**

- **Architecture** · Azure Blob → Data Factory → PostgreSQL feature views → scikit-learn → Power BI
- **Evidence** · 558,211 claims across 5,410 providers. Logistic regression scored 0.9573 ROC AUC on held-out providers.
- **Finding** · The top 50 providers covered 35.3% of flagged reimbursement. The ranking supports audit triage, and the amounts represent gross exposure.

[View repository](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics)

### Mutual Fund Analytics Platform

[![3.62% average maximum drawdown versus 4.83% for peers](assets/project-cards/funds.svg)](https://github.com/Skpkush/mf-analytics-platform)

**Which funds fit a moderate-risk screen?**

- **Architecture** · AMFI and market data → Azure Blob and Data Factory → Python and Azure SQL → Power BI and Streamlit
- **Evidence** · 9,706,307 usable daily NAV records and 11 overlapping walk-forward windows.
- **Finding** · The shortlist averaged 3.62% maximum drawdown versus 4.83% for peers, with similar returns. These are historical backtest results.

[View repository](https://github.com/Skpkush/mf-analytics-platform)

### QueryScratch

[![631 SQL practice questions on the live site](assets/project-cards/queryscratch.svg)](https://www.queryscratch.com/)

**How can learners practice SQL and check their work without installing a database?**

- **Architecture** · Browser SQLite and PostgreSQL engines → practice datasets → result checking
- **Evidence** · 631 publicly listed questions, including 463 hands-on queries. Exercises with expected results provide automatic feedback.
- **Finding** · Learners can practice against tables in their browser and check the result as they work.

[View repository](https://www.queryscratch.com/)

### BI Copilot

[![29.2% of demo revenue from the top 10% of customers](assets/project-cards/copilot.svg)](https://github.com/Skpkush/bi-copilot)

**How can teams answer routine KPI questions with consistent definitions and traceable results?**

- **Architecture** · CSV → SQLite → semantic metrics → read-only SQL and cited answers → audit log
- **Evidence** · Offline CI runs pytest and a golden-set evaluation with a 90% minimum score. The demo uses 490 synthetic orders.
- **Finding** · On the demo dataset, the top 10% of customers account for 29.2% of revenue. The shared definition lets analysts reproduce the answer.

[View repository](https://github.com/Skpkush/bi-copilot)

### Olist E-Commerce Analytics

[![~97% of unique buyers ordered once](assets/project-cards/olist.svg)](https://github.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard)

**Where should an e-commerce team focus retention and delivery analysis?**

- **Architecture** · Azure Blob → Data Factory → PostgreSQL star schema → Power BI and DAX
- **Evidence** · Eight source tables feed a star schema and a three-page Power BI report. SQL analysis uses the unique buyer grain.
- **Finding** · About 97% of 96,096 unique buyers ordered once. Counting per-order customer IDs would mask repeat purchases.

[View repository](https://github.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard)

## Technical capabilities

![Tools by layer, from Azure Data Factory and source files through SQL warehouses, dbt and Python transformations, statistical analysis, Power BI and engineering checks.](assets/skills-architecture.svg)

<details>
<summary>Read the toolkit as text</summary>

- **Sources & ingestion** · Azure Data Factory · APIs · CSV
- **Storage & warehousing** · PostgreSQL · Azure SQL · DuckDB
- **Transformation & modelling** · SQL · dbt · Python · dimensional modelling
- **Analytics & statistics** · pandas · NumPy · SciPy · statsmodels · scikit-learn
- **Business intelligence** · Power BI · DAX · Power Query · Streamlit
- **Engineering & reliability** · Git · GitHub Actions · pytest · dbt tests · lineage

</details>

## Analytics engineering architecture

![Sources → ingestion → data storage → staging → intermediate transforms → analytics marts → semantic models → business intelligence. Data testing, governance, lineage and CI support the pipeline.](assets/analytics-architecture.svg)

This is the reference flow behind my portfolio. Grocery Retail Analytics shows how staged source data becomes tested marts, then how Power BI measures are reconciled against independent DuckDB SQL.

## Currently developing

- **Microsoft Fabric** · Hands-on lakehouse and semantic model projects following DP-600.
- **Azure Databricks, Delta Lake and Unity Catalog** · Incremental lakehouse processing and governed access.
- **Enterprise Power BI Service and production monitoring** · Deployment, refresh monitoring and incident triage.

## Microsoft certifications and exams

- **[DP-600 · Fabric Analytics Engineer Associate](https://learn.microsoft.com/en-us/credentials/certifications/fabric-analytics-engineer-associate/)** · Exam passed
- [PL-300 · Power BI Data Analyst Associate](https://learn.microsoft.com/en-us/credentials/certifications/data-analyst-associate/)
- [AZ-900 · Azure Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/azure-fundamentals/)
- [DP-900 · Azure Data Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/azure-data-fundamentals/)

## Contact

For analytics and BI opportunities, reach me through [LinkedIn](https://www.linkedin.com/in/sumit-k-prajapat/) · [Portfolio](https://skpkush.github.io/Sumitkprajapat/) · [Email](mailto:sumitkprajapat29@gmail.com) · [QueryScratch](https://www.queryscratch.com/).
