Bluestock Mutual Fund Analytics Platform



End-to-End Data Engineering, ETL Pipeline and Interactive Dashboard



Project Overview



The Bluestock Mutual Fund Analytics Platform is a data analytics project developed to analyse mutual fund industry data, scheme performance, Net Asset Value (NAV), Assets Under Management (AUM), investor transactions and investment trends.



The project uses Python, SQL, SQLite and Streamlit to transform raw financial datasets into meaningful analytical reports and interactive visualisations.



Objectives



\- Collect and organise mutual fund datasets.

\- Clean and preprocess raw financial data.

\- Build a structured SQLite database.

\- Analyse mutual fund performance and risk.

\- Study investor transactions and SIP trends.

\- Create meaningful charts and business insights.

\- Develop an interactive dashboard using Streamlit.



Technologies Used



\- Python

\- Pandas and NumPy

\- Matplotlib and Seaborn

\- Plotly

\- SQL

\- SQLite

\- Streamlit

\- Jupyter Notebook

\- Git and GitHub



Project Modules



Day 1 – Data Ingestion



\- Loaded mutual fund datasets.

\- Collected live NAV data.

\- Organised raw datasets.



Day 2 – Data Cleaning and Database



\- Cleaned missing and inconsistent values.

\- Generated processed CSV files.

\- Created SQLite database tables.

\- Executed SQL queries.



Day 3 – Performance Analytics



\- Calculated CAGR.

\- Analysed daily returns and volatility.

\- Calculated Sharpe ratio, Sortino ratio and maximum drawdown.

\- Created fund scorecards and benchmark comparisons.



Day 4 – Exploratory Data Analysis



\- Analysed AUM trends.

\- Studied SIP inflows and fund categories.

\- Explored investor transactions.

\- Generated analytical charts.



Day 5 – Advanced Analytics



\- Analysed Value at Risk and Conditional VaR.

\- Calculated rolling Sharpe ratios.

\- Performed investor cohort analysis.

\- Studied SIP continuity and sector concentration.



Day 6 – Interactive Dashboard



\- Developed a Streamlit dashboard.

\- Added fund category and fund house filters.

\- Created interactive charts and tables.

\- Added five dashboard sections:

&#x20; 1. Industry Overview

&#x20; 2. Fund Performance

&#x20; 3. Risk Analytics

&#x20; 4. Investor Analytics

&#x20; 5. Data Explorer



Project Folder Structure



Bluestock-Mutual-Fund-Analytics/

│

├── Dashboard/

│   └── app.py

│

├── data/

│   ├── raw/

│   ├── processed/

│   └── db/

│

├── Notebooks/

│   ├── day1\_data\_ingestion.ipynb

│   ├── Performance\_Analytics.ipynb

│   ├── EDA\_Analysis.ipynb

│   └── Advanced\_Analytics.ipynb

│

├── reports/

│

├── Scripts/

│

├── Sql/

│   ├── schema.sql

│   └── queries.sql

│

├── requirements.txt

└── README.md



How to Run the Dashboard



1\. Install the required Python packages:



pip install -r requirements.txt



2\. Navigate to the project directory:



cd Bluestock-Mutual-Fund-Analytics



3\. Run the Streamlit dashboard:



streamlit run Dashboard/app.py



4\. Open the local URL displayed in the terminal, usually:



http://localhost:8501



Key Outputs



\- Cleaned mutual fund datasets.

\- SQLite database.

\- Fund performance scorecard.

\- Risk analytics reports.

\- Investor cohort and SIP continuity reports.

\- EDA visualisations.

\- Interactive Streamlit dashboard.



Conclusion



This project demonstrates an end-to-end data analytics workflow, beginning with data ingestion and preprocessing and progressing through database development, financial analytics, data visualisation and interactive dashboard development.



It provides an analytical view of mutual fund industry trends and investor activity using Python and SQL.



Disclaimer



This is an educational data analytics project. Historical financial performance and analytical results do not guarantee future returns and should not be treated as investment recommendations.

