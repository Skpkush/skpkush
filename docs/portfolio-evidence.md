# Portfolio evidence

The profile uses public project artifacts and the live QueryScratch product. The counts below refer to different datasets or checks and should be read individually. The audit checked repository documentation, checked-in reports and CI definitions. It did not rerun external project pipelines or Power BI models.

## Profile metrics

| Profile figure | Exact value and scope | Source |
| --- | --- | --- |
| 1.46M+ grocery transaction lines | 1,469,307 source lines. The curated sales fact has 1,464,471 rows. | [Grocery project and incremental design](https://github.com/Skpkush/grocery-retail-analytics/blob/main/README.md) |
| 20.9M+ promotion records | 20,927,744 rows in the incremental promotion fact. | [Grocery project and incremental design](https://github.com/Skpkush/grocery-retail-analytics/blob/main/README.md) |
| 9.7M+ daily NAV records | 9,706,307 usable records across 12,810 historical schemes. | [Generated mutual fund metrics](https://github.com/Skpkush/mf-analytics-platform/blob/main/docs/metrics.json) |
| 558K+ healthcare claims | 558,211 Medicare claims across 5,410 providers, November 2008–December 2009. | [Healthcare project documentation](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics/blob/v2-real-data/README.md) |
| 102 dbt data tests | 102 data tests; the documented build separately reports six unit tests. | [Grocery data quality and testing](https://github.com/Skpkush/grocery-retail-analytics/blob/main/README.md#data-quality-and-testing) |
| 58 Power BI–SQL checks | 58 matching DAX and independently computed DuckDB SQL results at a relative tolerance of 1e-6. | [Reconciliation report](https://github.com/Skpkush/grocery-retail-analytics/blob/main/reports/reconciliation.md) |
| 631 SQL questions | 631 total questions, including 463 hands-on queries, as listed by the live product. | [QueryScratch](https://www.queryscratch.com/) |

## Project audit

### Grocery Retail Analytics

The dbt project documents staging, intermediate and mart layers. Sales facts reload complete trading days and promotions reload by retail week. Python analyses include difference-in-differences and placebo checks. The checked-in reconciliation report gives 1,036 prior-buyer redemptions among 2,046 scored redemptions. That figure describes buying history; estimating incremental impact would require the proposed holdout. The quick CI workflow runs lint and fixture-based tests, while the warehouse-dependent reconciliation test requires the relevant warehouse data. [Repository documentation](https://github.com/Skpkush/grocery-retail-analytics) · [dbt configuration](https://github.com/Skpkush/grocery-retail-analytics/blob/main/dbt_project.yml) · [CI workflow](https://github.com/Skpkush/grocery-retail-analytics/blob/main/.github/workflows/ci.yml) · [Reconciliation test](https://github.com/Skpkush/grocery-retail-analytics/blob/main/tests/test_reconciliation.py)

### Healthcare Insurance Claims Analytics

The portfolio project models historical claims in PostgreSQL and evaluates fraud-label prediction at provider level. The checked-in audit coverage curve shows 35.28% coverage of flagged reimbursement for the top 50. The holdout result and out-of-fold result apply to different evaluation populations. The project also documents older dashboard screenshots that predate a Power BI measure correction. Treat flagged dollars as gross exposure and risk scores as inputs to manual review. [Project and model evaluation](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics/blob/v2-real-data/README.md) · [Audit coverage CSV](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics/blob/v2-real-data/ml/reports/audit_coverage_curve.csv)

### Mutual Fund Analytics Platform

The shortlist uses diversification rules and walk-forward comparisons. The 11 windows overlap, so their results are dependent and describe historical performance. Prophet performed below the no-change baseline at the reported horizons and is used for trend exploration. The investor demo uses synthetic data. [Generated metrics](https://github.com/Skpkush/mf-analytics-platform/blob/main/docs/metrics.json) · [Shortlist methodology](https://github.com/Skpkush/mf-analytics-platform/blob/main/docs/analysis/moderate_risk/README.md) · [Project documentation](https://github.com/Skpkush/mf-analytics-platform)

### QueryScratch

The public site documents browser-based SQLite and PostgreSQL, question-specific tables, and automated output checks where an expected result is provided. Cross-engine test coverage, database internals and security controls are outside the public evidence reviewed. [Public product](https://www.queryscratch.com/)

### BI Copilot

The project documents shared metric definitions, SQL validation, citations and an audit log. The committed offline workflow builds its sample warehouse, runs pytest and applies a 90% evaluation gate. Its 490 orders are synthetic, offline question coverage is template-bound, and production tenancy and row-level security remain future work. [Project documentation](https://github.com/Skpkush/bi-copilot) · [Golden questions](https://github.com/Skpkush/bi-copilot/blob/main/evals/golden_questions.json) · [CI workflow](https://github.com/Skpkush/bi-copilot/blob/main/.github/workflows/ci.yml)

### Olist E-Commerce Analytics

The project documents ADF copy activities, a PostgreSQL star schema and Power BI Desktop reporting. Repeat purchasing is computed using the stable buyer identifier, `customer_unique_id`. SQL modelling and analytical queries are demonstrated; this profile makes no measured query-speed claim. The source documents Power BI Service publishing as a future deployment step. [Project architecture and retention analysis](https://github.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard)

### Additional project reviewed

[Customer Segmentation Engine](https://github.com/Skpkush/Customer-Segmentation) documents RFM scoring, clustering comparisons, PCA and cohort analysis. It supports the analytics toolkit. The six featured projects follow the portfolio brief.

## Credentials and contact

DP-600 is recorded as passed based on Sumit's confirmation. Microsoft Learn links describe the credentials and exams. PL-300, AZ-900 and DP-900 were already listed in the profile. LinkedIn, portfolio and email are carried over from the existing README. The deployed portfolio page returned HTTP 200 and lists the same LinkedIn URL. LinkedIn blocked direct automated verification. The portfolio also lists PL-300, AZ-900 and DP-900. Public issuer records for this individual were unavailable. Email deliverability was not tested.
