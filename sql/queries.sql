-- 1 Top 5 fund houses by latest AUM
SELECT fund_house, MAX(aum_crore) AS latest_aum_crore
FROM fact_aum GROUP BY fund_house ORDER BY latest_aum_crore DESC LIMIT 5;

-- 2 Average NAV per month
SELECT amfi_code, substr(date,1,7) AS month, AVG(nav) AS avg_nav
FROM fact_nav GROUP BY amfi_code, substr(date,1,7);

-- 3 SIP year-over-year growth (requires month/date and inflow columns in source SIP table)
-- 4 Transactions by state
SELECT state, COUNT(*) AS transactions, SUM(amount) AS amount
FROM fact_transactions GROUP BY state ORDER BY amount DESC;

-- 5 Funds with expense ratio below 1%
SELECT amfi_code, scheme_name, expense_ratio_pct
FROM dim_fund WHERE expense_ratio_pct < 1 ORDER BY expense_ratio_pct;

-- 6 Fund count by category
SELECT category, COUNT(*) AS fund_count FROM dim_fund GROUP BY category;

-- 7 Transaction split by type
SELECT transaction_type, COUNT(*) AS txn_count, SUM(amount) AS amount
FROM fact_transactions GROUP BY transaction_type;

-- 8 Average NAV by fund
SELECT amfi_code, AVG(nav) AS average_nav FROM fact_nav GROUP BY amfi_code;

-- 9 Monthly transaction amount
SELECT substr(transaction_date,1,7) AS month, SUM(amount) AS amount
FROM fact_transactions GROUP BY substr(transaction_date,1,7) ORDER BY month;

-- 10 Fund house count by category
SELECT fund_house, category, COUNT(*) AS schemes
FROM dim_fund GROUP BY fund_house, category;
