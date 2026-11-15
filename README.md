<p><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-light.svg" width="100%" alt="Sumit Kumar Prajapat, Data Analyst and BI Developer. One headline number, not a wall of charts. Open to Data Analyst and BI roles.">
</picture></p>

<p>
  <a href="mailto:sumitkprajapat29@gmail.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-email-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/btn-email-light.svg"><img src="assets/btn-email-light.svg" height="38" alt="Email me"></picture></a>
  &nbsp;
  <a href="https://www.linkedin.com/in/sumit-k-prajapat/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-linkedin-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/btn-linkedin-light.svg"><img src="assets/btn-linkedin-light.svg" height="38" alt="LinkedIn"></picture></a>
  &nbsp;
  <a href="https://skpkush.github.io/Sumitkprajapat/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/btn-portfolio-dark.svg"><source media="(prefers-color-scheme: light)" srcset="assets/btn-portfolio-light.svg"><img src="assets/btn-portfolio-light.svg" height="38" alt="Portfolio"></picture></a>
</p>

I take data the whole way: ingestion, Azure pipelines, SQL star schemas, Power BI reports and ML models. Every report I build opens with one quantified headline, and the rest of the page is the evidence for it.

Before I analysed insurance and investment products I spent 2+ years in BFSI selling and servicing them. Today I freelance as a Data Analyst with **Finonus Capital**. B.Com graduate, certified by Microsoft (PL-300, AZ-900, DP-900) and AWS.

**Domains:** Retail & FMCG, Finance & Insurance, Healthcare, E-Commerce &nbsp;·&nbsp; **Open to:** Data Analyst, BI Developer, Power BI Developer

## Six questions, six answers

Each project starts from a business question and ends on one number. Open any of them for the method and the report pages.

<br>

<a href="https://github.com/Skpkush/grocery-retail-analytics"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/finding-01-grocery-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/finding-01-grocery-light.svg">
  <img src="assets/finding-01-grocery-light.svg" width="100%" alt="Does promo spend change behaviour? 50.6% of 2,046 scored coupon redemptions went to households that were already buying the product (95% CI 48.5 to 52.8%).">
</picture></a>

**[Grocery Retail Analytics](https://github.com/Skpkush/grocery-retail-analytics)** · latest build · [live app](https://grocery-retail-analytics-gej2xcqxwhwypm7lvjhher.streamlit.app/)<br>
<sub>`dbt` `DuckDB` `SQL` `Python` `statsmodels` `Power BI` `DAX` `Streamlit` `GitHub Actions`</sub>

<details>
<summary>Method, findings and report pages</summary>
<br>

1.46M real transactions from 2,469 households. A dbt project on DuckDB with 28 models (staging, intermediate, marts), 102 data tests and 6 unit tests, incremental fact tables and CI on every push. On top of it: 13 SQL analyses, difference-in-differences with placebo tests, a 5-page Power BI report (45 DAX measures) and a Streamlit app with a cite-or-refuse "ask the data" assistant.

- The top 10% of households drive **34.2%** of sales, and 318 lapsing regulars still hold **13.4%**
- Display plus mailer is linked to **225%** higher sales, but the placebo checks failed, so the recommendation is a **10% random holdout** rather than a claimed win
- Every table was checked row by row against the old pipeline during the move to dbt, and the SQL-vs-DAX reconciliation (**58 of 58** checks now match) caught **3 DAX bugs**

<a href="https://github.com/Skpkush/grocery-retail-analytics"><img src="https://raw.githubusercontent.com/Skpkush/grocery-retail-analytics/main/docs/images/powerbi_1_executive_overview.png" width="49%" alt="Power BI executive overview page"></a> <a href="https://github.com/Skpkush/grocery-retail-analytics"><img src="https://raw.githubusercontent.com/Skpkush/grocery-retail-analytics/main/docs/images/dbt_lineage.png" width="49%" alt="dbt lineage graph from sources to the Power BI report"></a>

</details>

<br>

<a href="https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/finding-02-fraud-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/finding-02-fraud-light.svg">
  <img src="assets/finding-02-fraud-light.svg" width="100%" alt="Where does the fraud concentrate? Providers in the top billing quartile are flagged for fraud at 34.02%, against 0.15% in the bottom quartile: 226 times the rate.">
</picture></a>

**[Healthcare Provider Fraud Detection](https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics)**<br>
<sub>`Azure Data Factory` `PostgreSQL` `Python` `scikit-learn` `Power BI` `DAX`</sub>

<details>
<summary>Method, findings and report pages</summary>
<br>

558,211 Medicare claims across 5,410 providers. Azure Blob to Data Factory to a 9-table PostgreSQL warehouse (2.43M rows), a scikit-learn fraud model (AUC 0.9573, 90.1% fraud recall) and a 4-page Power BI report with provider drill-through.

- Audit list: the top **50** providers (0.9%) cover **35.3%** of flagged dollars, and all 50 are flagged
- **$295.7M** sits with the 506 flagged providers
- Threshold tuning lifted XGBoost recall from **65%** to **93%**, at the cost of a larger review queue
- **96%** of high-velocity providers (more than 10 claims a day) are fraud-flagged
- Fraud providers file 9+ diagnosis codes **1.66×** as often, a sign of diagnosis stuffing

<a href="https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics"><img src="https://raw.githubusercontent.com/Skpkush/Healthcare-Insurance-Claims-Analytics/v2-real-data/dashboard/Executive%20command%20center.png" width="49%" alt="Power BI executive overview page"></a> <a href="https://github.com/Skpkush/Healthcare-Insurance-Claims-Analytics"><img src="https://raw.githubusercontent.com/Skpkush/Healthcare-Insurance-Claims-Analytics/v2-real-data/dashboard/Fraud%20Dectection.png" width="49%" alt="Power BI fraud detection page"></a>

</details>

<br>

<a href="https://github.com/Skpkush/mf-analytics-platform"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/finding-03-funds-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/finding-03-funds-light.svg">
  <img src="assets/finding-03-funds-light.svg" width="100%" alt="Which 5 funds suit a moderate-risk client? 179 funds screened to a 5-fund shortlist whose average worst fall was 3.62%, against 4.83% for category peers, across 11 test windows.">
</picture></a>

**[Mutual Fund Analytics Platform](https://github.com/Skpkush/mf-analytics-platform)** · [live app](https://mf-analytics-platform-nmndaxxuzmzhckvswpue3h.streamlit.app/)<br>
<sub>`Azure Data Factory` `Azure SQL` `Python` `Prophet` `Power BI` `Streamlit`</sub>

<details>
<summary>Method, findings and report pages</summary>
<br>

9.7M daily NAVs across 8,620 live schemes. Yahoo Finance and AMFI data land in Azure Blob, move through Data Factory into an Azure SQL star schema, then into a Python risk suite, a 4-page Power BI report and a live Streamlit app.

- Tested out of sample, the shortlist's return matched its peers (**9.6% vs 9.5%**). The edge is smaller falls, not higher returns: a shallower worst fall in **11 of 11** overlapping windows
- **Trend exploration, not forecasting:** Prophet lost to a no-change baseline at 30, 60 and 90 days, so it is only used to describe trends
- Every number in the project comes from **one generated file**, and a test fails if the README drifts from it

<a href="https://github.com/Skpkush/mf-analytics-platform"><img src="https://raw.githubusercontent.com/Skpkush/mf-analytics-platform/main/docs/screenshots/page1_executive.png" width="49%" alt="Power BI executive overview page"></a> <a href="https://github.com/Skpkush/mf-analytics-platform"><img src="https://raw.githubusercontent.com/Skpkush/mf-analytics-platform/main/docs/screenshots/page4_risk.png" width="49%" alt="Power BI risk and volatility page"></a>

</details>

<br>

<a href="https://github.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/finding-04-olist-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/finding-04-olist-light.svg">
  <img src="assets/finding-04-olist-light.svg" width="100%" alt="Why don't buyers come back? About 97% of 96,096 real customers bought once and never ordered again.">
</picture></a>

**[Olist E-Commerce Analytics](https://github.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard)**<br>
<sub>`Azure Data Factory` `PostgreSQL` `SQL` `Power BI` `DAX` `Power Query`</sub>

<details>
<summary>Method, findings and report pages</summary>
<br>

112,650 sales records. Eight raw tables land in Azure Blob, move through Data Factory into an Azure PostgreSQL star schema (4 dimensions, 1 fact), and feed a 3-page Power BI report with 40+ DAX measures, a decomposition tree, key influencers and a what-if price simulation.

- Retention is measured on `customer_unique_id`, the real person. Olist issues a fresh `customer_id` per order, so counting that column would show 0% repeat customers
- São Paulo drives **38.3%** of revenue, and **health_beauty** leads at R$1.4M
- On-time delivery is **91.88%**, but the remote state of AP waits **28 days** against a 21-day average

<a href="https://github.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard"><img src="https://raw.githubusercontent.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard/main/Images/page1_sales_intelligence.png" width="49%" alt="Power BI sales intelligence page"></a> <a href="https://github.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard"><img src="https://raw.githubusercontent.com/Skpkush/Olist-E-Commerce-Analytics-Dashboard/main/Images/page3_delivery_operations.png" width="49%" alt="Power BI delivery and operations page"></a>

</details>

<br>

<a href="https://github.com/Skpkush/Customer-Segmentation"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/finding-05-segments-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/finding-05-segments-light.svg">
  <img src="assets/finding-05-segments-light.svg" width="100%" alt="Who is worth keeping? About 40% of revenue comes from Champions, the top 15% of customers.">
</picture></a>

**[Customer Segmentation Engine](https://github.com/Skpkush/Customer-Segmentation)** · [live app](https://customer-segmentation-g4vjra3jvttxstxguxhnff.streamlit.app/)<br>
<sub>`Python` `Pandas` `scikit-learn` `PCA` `Streamlit`</sub>

<details>
<summary>Method, findings and charts</summary>
<br>

About 541K UCI Online Retail transactions: cleaning, RFM scoring, then K-Means, Hierarchical and DBSCAN benchmarked head to head, followed by PCA, CLV and cohort analysis in an interactive Streamlit app.

- K-Means (K=4) beat Hierarchical and DBSCAN on compact, explainable clusters, with a silhouette score of **0.52**
- Champions are worth **8×** the lifetime value of lost customers
- Cohorts lose **70%+** of customers by month 3, which is the window to act
- The "At Risk" and "Cannot Lose Them" segments hold **£127K** of recoverable revenue

<a href="https://github.com/Skpkush/Customer-Segmentation"><img src="https://raw.githubusercontent.com/Skpkush/Customer-Segmentation/main/images/rfm_segments.png" width="49%" alt="Customer count and revenue by RFM segment"></a> <a href="https://github.com/Skpkush/Customer-Segmentation"><img src="https://raw.githubusercontent.com/Skpkush/Customer-Segmentation/main/images/cluster_2d_scatter.png" width="49%" alt="K-Means cluster scatter plots"></a>

</details>

<br>

<a href="https://www.queryscratch.com/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/finding-06-queryscratch-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/finding-06-queryscratch-light.svg">
  <img src="assets/finding-06-queryscratch-light.svg" width="100%" alt="Can you learn SQL with nothing installed? 500 SQL challenges that run in the browser, from a first SELECT to recursive CTEs.">
</picture></a>

**[QueryScratch](https://www.queryscratch.com/)** · learn SQL by doing, live at [queryscratch.com](https://www.queryscratch.com/)<br>
<sub>`SQL` `sql.js` `WebAssembly` `Supabase` `JavaScript`</sub>

<details>
<summary>How it works, with a screenshot</summary>
<br>

A free SQL learning platform with 500 hand-written challenges. Queries run client-side on sql.js (WebAssembly) and are checked against the exact expected output.

- No server round trip and nothing to install: every query runs **inside the browser**
- Learn, playground, mock-interview and practice tracks, from **beginner to expert**
- Streaks and per-user progress on **Supabase** auth

<a href="https://www.queryscratch.com/"><img src="assets/queryscratch.png" width="100%" alt="QueryScratch home page"></a>

</details>

## How I work

<p><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/pipeline-light.svg">
  <img src="assets/pipeline-light.svg" width="100%" alt="Source, land in Azure Blob, transform with Data Factory or dbt, model as a star schema, analyse in Power BI and Python, decide on one headline number. Checked at every hop: grain checks, null audits, dedup, reconcile to source, artifact-vs-signal test.">
</picture></p>

What I check before I trust a number:

- **The grain.** Olist retention only makes sense on `customer_unique_id`. Counted on the per-order `customer_id`, repeat customers come out at 0%.
- **Artifact or signal.** A dataset cut-off looks exactly like a downturn. I flag it before anyone reads it as one.
- **Whether the data can prove it.** When the placebo tests failed on the grocery campaigns, the finding became "the data can't show this worked", with a holdout design that would.
- **Whether the model beats doing nothing.** Prophet lost to a no-change baseline on fund NAVs, so it describes trends and forecasts nothing.
- **Whether two tools agree.** On the grocery report, reconciling DAX against SQL caught 3 DAX bugs before anyone saw them.

## Toolkit

<table>
  <tr><td><b>Business intelligence</b></td><td><code>Power BI</code> <code>DAX</code> <code>Power Query</code> <code>Excel</code></td></tr>
  <tr><td><b>Data engineering</b></td><td><code>SQL</code> <code>dbt</code> <code>PostgreSQL</code> <code>DuckDB</code> <code>Azure Data Factory</code> <code>Star schema</code> <code>ETL</code></td></tr>
  <tr><td><b>Python and ML</b></td><td><code>Python</code> <code>Pandas</code> <code>NumPy</code> <code>scikit-learn</code> <code>statsmodels</code> <code>Prophet</code> <code>Streamlit</code></td></tr>
  <tr><td><b>Cloud and ops</b></td><td><code>Microsoft Azure</code> <code>AWS</code> <code>Git</code> <code>GitHub Actions</code> <code>Jupyter</code></td></tr>
</table>

## Certifications

| Credential | Issuer |
| :--- | :--- |
| **[PL-300 · Power BI Data Analyst Associate](https://learn.microsoft.com/en-us/credentials/certifications/data-analyst-associate/)** | Microsoft |
| [AZ-900 · Azure Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/azure-fundamentals/) | Microsoft |
| [DP-900 · Azure Data Fundamentals](https://learn.microsoft.com/en-us/credentials/certifications/azure-data-fundamentals/) | Microsoft |
| [Cloud Practitioner](https://aws.amazon.com/certification/certified-cloud-practitioner/) | AWS |
| [Investment Foundations](https://www.cfainstitute.org/en/programs/investment-foundations) | CFA Institute |
| [SQL certificate](https://www.hackerrank.com/certificates/) | HackerRank |

---

Open to Data Analyst and BI Developer roles. [sumitkprajapat29@gmail.com](mailto:sumitkprajapat29@gmail.com) · [LinkedIn](https://www.linkedin.com/in/sumit-k-prajapat/) · [Portfolio](https://skpkush.github.io/Sumitkprajapat/)

<sub>The graphics on this page are generated by <a href="scripts/build_assets.py"><code>scripts/build_assets.py</code></a>, in a light and a dark version.</sub>
