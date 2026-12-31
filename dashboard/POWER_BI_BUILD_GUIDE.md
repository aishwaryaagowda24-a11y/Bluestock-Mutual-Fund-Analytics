# Power BI Dashboard Build Guide

A `.pbix` file must be created and saved in Power BI Desktop; this package cannot author a native Power BI report file. Import the cleaned CSVs or SQLite database after running the notebooks.

## Model
- Connect `dim_fund` to NAV/performance by `amfi_code`.
- Connect date dimension to NAV and transaction date fields.
- Verify all required tables and data types before creating visuals.

## Page 1 — Industry Overview
KPI cards: total AUM, SIP inflows, folios, scheme count. Add industry AUM trend and AUM by AMC. Use units in titles.

## Page 2 — Fund Performance
Scatter: 3-year return vs annualised volatility, bubble size AUM. Add scorecard table, NAV vs benchmark line, and slicers for fund house/category/plan.

## Page 3 — Investor Analytics
State transaction amount bar, transaction type donut, age-group SIP average, monthly transaction line. Add state, age group and city tier slicers.

## Page 4 — SIP & Market Trends
Monthly SIP inflow bars with Nifty index line, category inflow matrix/heatmap, top five FY25 categories.

## Finish
Add fund drill-through to NAV detail, tooltips, Bluestock theme/logo, save `bluestock_mf_dashboard.pbix`, export PDF and four page PNGs.
