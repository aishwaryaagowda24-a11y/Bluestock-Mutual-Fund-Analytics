PRAGMA foreign_keys = ON;
CREATE TABLE dim_fund (
 amfi_code INTEGER PRIMARY KEY, fund_house TEXT, scheme_name TEXT,
 category TEXT, sub_category TEXT, plan TEXT, risk_category TEXT,
 expense_ratio_pct REAL, benchmark TEXT
);
CREATE TABLE dim_date (
 date TEXT PRIMARY KEY, year INTEGER, month INTEGER, month_name TEXT, quarter TEXT
);
CREATE TABLE fact_nav (
 amfi_code INTEGER NOT NULL, date TEXT NOT NULL, nav REAL NOT NULL,
 PRIMARY KEY(amfi_code,date),
 FOREIGN KEY(amfi_code) REFERENCES dim_fund(amfi_code),
 FOREIGN KEY(date) REFERENCES dim_date(date)
);
CREATE TABLE fact_transactions (
 transaction_id TEXT, amfi_code INTEGER, transaction_date TEXT,
 transaction_type TEXT, amount REAL, state TEXT, age_group TEXT, city_tier TEXT, gender TEXT
);
CREATE TABLE fact_performance (
 amfi_code INTEGER, period TEXT, return_pct REAL, expense_ratio_pct REAL
);
CREATE TABLE fact_aum (fund_house TEXT, date TEXT, aum_crore REAL);
