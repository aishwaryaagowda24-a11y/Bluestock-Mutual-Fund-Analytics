# Data Dictionary

This dictionary documents the expected source datasets. Confirm exact column spellings against the supplied CSV headers and update any source-specific descriptions before final submission.

| Dataset | Column | Typical type | Business definition | Source |
|---|---|---|---|---|
| fund_master | amfi_code | integer | AMFI scheme identifier | Provided CSV |
| fund_master | scheme_name | text | Mutual fund scheme name | Provided CSV |
| fund_master | fund_house | text | Asset management company | Provided CSV |
| fund_master | category | text | Broad scheme category | Provided CSV |
| fund_master | risk_category | text | Source risk classification | Provided CSV |
| nav_history | amfi_code | integer | AMFI scheme identifier | Provided CSV |
| nav_history | date | date | NAV observation date | Provided CSV |
| nav_history | nav | decimal | Net asset value per unit | Provided CSV / MFAPI |
| investor_transactions | transaction_date | date | Transaction date | Simulated provided CSV |
| investor_transactions | transaction_type | text | SIP, Lumpsum or Redemption | Simulated provided CSV |
| investor_transactions | amount | decimal | Transaction amount | Simulated provided CSV |
| aum_by_fund_house | date/year | date/integer | Reporting period | Provided CSV |
| aum_by_fund_house | aum | decimal | Assets under management; preserve source unit | Provided CSV |
| monthly_sip_inflows | month | date | SIP reporting month | Provided CSV |
| monthly_sip_inflows | inflow | decimal | Monthly SIP inflow; preserve source unit | Provided CSV |
| category_inflows | category | text | Fund category | Provided CSV |
| category_inflows | net_inflow | decimal | Net category inflow | Provided CSV |
| industry_folio_count | date | date | Reporting date | Provided CSV |
| industry_folio_count | folio_count | decimal | Industry folio count | Provided CSV |
| scheme_performance | return fields | decimal | Scheme return measures | Provided CSV |
| portfolio_holdings | sector | text | Holding sector/industry | Provided CSV |
| portfolio_holdings | weight | decimal | Holding weight; confirm percentage or fraction | Provided CSV |
| benchmark_indices | date/index value | date/decimal | Benchmark level by date | Provided CSV |

**Important:** `investor_transactions.csv` is simulated according to the capstone brief. Treat those records as synthetic in the report. Do not present source headline figures as independently verified unless they appear in the data.
