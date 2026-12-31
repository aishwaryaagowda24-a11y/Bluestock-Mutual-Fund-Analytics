import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Bluestock Mutual Fund Analytics",
    page_icon="📊",
    layout="wide"
)

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data", "processed")
REPORTS = os.path.join(BASE, "reports")


def load_csv(folder, filename):
    path = os.path.join(folder, filename)
    if os.path.exists(path):
        return pd.read_csv(path)
    return pd.DataFrame()


funds = load_csv(DATA, "01_fund_master_clean.csv")
nav = load_csv(DATA, "02_nav_history_clean.csv")
aum = load_csv(DATA, "03_aum_by_fund_house_clean.csv")
sip = load_csv(DATA, "04_monthly_sip_inflows_clean.csv")
category = load_csv(DATA, "05_category_inflows_clean.csv")
industry = load_csv(DATA, "06_industry_folio_count_clean.csv")
performance = load_csv(DATA, "07_scheme_performance_clean.csv")
transactions = load_csv(DATA, "08_investor_transactions_clean.csv")
holdings = load_csv(DATA, "09_portfolio_holdings_clean.csv")
benchmark = load_csv(DATA, "10_benchmark_indices_clean.csv")

scorecard = load_csv(REPORTS, "fund_scorecard.csv")
risk = load_csv(REPORTS, "var_cvar_report.csv")
rolling = load_csv(REPORTS, "rolling_sharpe.csv")
cohort = load_csv(REPORTS, "investor_cohort_analysis.csv")
sip_report = load_csv(REPORTS, "sip_continuity_report.csv")
hhi = load_csv(REPORTS, "sector_hhi_report.csv")


def find_col(df, words):
    for col in df.columns:
        if any(word in col.lower() for word in words):
            return col
    return None


st.title("📊 Bluestock Mutual Fund Analytics Platform")
st.write("End-to-End Data Engineering, ETL Pipeline and Interactive Dashboard")
st.divider()

# SIDEBAR

st.sidebar.title("Dashboard Filters")

category_col = find_col(funds, ["category"])
house_col = find_col(funds, ["fund_house", "fund house"])

filtered_funds = funds.copy()

if category_col:
    choices = ["All"] + sorted(
        funds[category_col].dropna().astype(str).unique().tolist()
    )
    selected_category = st.sidebar.selectbox(
        "Select Fund Category", choices
    )
    if selected_category != "All":
        filtered_funds = filtered_funds[
            filtered_funds[category_col].astype(str) == selected_category
        ]

if house_col:
    choices = ["All"] + sorted(
        funds[house_col].dropna().astype(str).unique().tolist()
    )
    selected_house = st.sidebar.selectbox(
        "Select Fund House", choices
    )
    if selected_house != "All":
        filtered_funds = filtered_funds[
            filtered_funds[house_col].astype(str) == selected_house
        ]

# INDUSTRY SNAPSHOT

st.subheader("Industry Snapshot")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Schemes", len(filtered_funds))

if house_col:
    c2.metric(
        "Fund Houses",
        filtered_funds[house_col].nunique()
    )
else:
    c2.metric("Fund Houses", "N/A")

aum_value_col = find_col(aum, ["aum_crore", "aum"])
if aum_value_col and not aum.empty:
    c3.metric(
        "Total AUM",
        f"₹{pd.to_numeric(aum[aum_value_col], errors='coerce').sum():,.0f}"
    )
else:
    c3.metric("Total AUM", "N/A")

c4.metric("Transaction Records", len(transactions))

st.divider()

# DASHBOARD TABS

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Industry Overview",
    "Fund Performance",
    "Risk Analytics",
    "Investor Analytics",
    "Data Explorer"
])

# TAB 1: INDUSTRY OVERVIEW

with tab1:
    st.header("Industry Overview")

    if not aum.empty:
        st.subheader("Assets Under Management")

        house = find_col(aum, ["fund_house", "fund house"])
        value = find_col(aum, ["aum_crore", "aum"])

        if house and value:
            chart = px.bar(
                aum,
                x=house,
                y=value,
                title="AUM by Fund House",
                color=house
            )
            st.plotly_chart(chart, use_container_width=True)

        date_col = find_col(aum, ["date"])
        if date_col and value:
            temp = aum.copy()
            temp[date_col] = pd.to_datetime(
                temp[date_col], errors="coerce"
            )
            temp[value] = pd.to_numeric(
                temp[value], errors="coerce"
            )
            trend = temp.groupby(date_col)[value].sum().reset_index()

            chart = px.line(
                trend,
                x=date_col,
                y=value,
                title="Total AUM Trend"
            )
            st.plotly_chart(chart, use_container_width=True)

    if not sip.empty:
        st.subheader("Monthly SIP Inflows")
        date_col = find_col(sip, ["month", "date"])
        value = find_col(sip, ["inflow", "amount", "value"])

        if date_col and value:
            chart = px.line(
                sip,
                x=date_col,
                y=value,
                markers=True,
                title="Monthly SIP Inflows"
            )
            st.plotly_chart(chart, use_container_width=True)
        else:
            st.info("SIP columns could not be identified.")

    if not category.empty:
        st.subheader("Category Inflows")
        cat = find_col(category, ["category"])
        val = find_col(category, ["inflow", "amount", "value"])

        if cat and val:
            chart = px.bar(
                category,
                x=cat,
                y=val,
                color=cat,
                title="Category-wise Inflows"
            )
            st.plotly_chart(chart, use_container_width=True)

# TAB 2: FUND PERFORMANCE

with tab2:
    st.header("Fund Performance Analysis")

    if not performance.empty:
        st.subheader("Scheme Performance")

        name = find_col(performance, ["scheme_name", "scheme", "fund_name"])
        returns = find_col(performance, ["return", "cagr"])

        if name and returns:
            temp = performance.copy()
            temp[returns] = pd.to_numeric(
                temp[returns], errors="coerce"
            )
            temp = temp.nlargest(15, returns)

            chart = px.bar(
                temp,
                x=name,
                y=returns,
                color=returns,
                title="Top 15 Schemes by Performance"
            )
            st.plotly_chart(chart, use_container_width=True)

    if not scorecard.empty:
        st.subheader("Fund Scorecard")
        st.dataframe(scorecard, use_container_width=True)

    if not funds.empty:
        st.subheader("Fund Information")
        st.dataframe(filtered_funds, use_container_width=True)

# TAB 3: RISK ANALYTICS

with tab3:
    st.header("Risk Analytics")

    if not risk.empty:
        st.subheader("Value at Risk and Conditional VaR")
        st.dataframe(risk, use_container_width=True)
    else:
        st.info("Risk report is not available.")

    if not rolling.empty:
        st.subheader("Rolling Sharpe Ratio")

        scheme = find_col(
            rolling, ["scheme_name", "scheme", "amfi_code"]
        )
        date = find_col(rolling, ["date"])
        sharpe = find_col(rolling, ["sharpe"])

        if scheme and date and sharpe:
            options = rolling[scheme].dropna().unique().tolist()
            selected = st.selectbox(
                "Select Scheme", options
            )

            temp = rolling[rolling[scheme] == selected]

            chart = px.line(
                temp,
                x=date,
                y=sharpe,
                title="Rolling Sharpe Ratio"
            )
            st.plotly_chart(chart, use_container_width=True)

    if not hhi.empty:
        st.subheader("Sector Concentration Analysis")
        st.dataframe(hhi, use_container_width=True)

# TAB 4: INVESTOR ANALYTICS

with tab4:
    st.header("Investor Analytics")

    if not transactions.empty:
        transaction_type = find_col(
            transactions, ["transaction_type", "type"]
        )
        state = find_col(transactions, ["state"])
        amount = find_col(transactions, ["amount"])

        if transaction_type:
            st.subheader("Transaction Distribution")

            chart = px.pie(
                transactions,
                names=transaction_type,
                title="Transaction Types"
            )
            st.plotly_chart(chart, use_container_width=True)

        if state:
            st.subheader("Transactions by State")

            chart = px.bar(
                transactions[state].value_counts().reset_index(),
                x=state,
                y="count",
                title="Transactions by State"
            )
            st.plotly_chart(chart, use_container_width=True)

        if transaction_type and amount:
            st.subheader("Transaction Amount by Type")

            temp = transactions.copy()
            temp[amount] = pd.to_numeric(
                temp[amount], errors="coerce"
            )

            chart = px.bar(
                temp.groupby(transaction_type)[amount].sum().reset_index(),
                x=transaction_type,
                y=amount,
                title="Transaction Amount by Type"
            )
            st.plotly_chart(chart, use_container_width=True)

    if not sip_report.empty:
        st.subheader("SIP Continuity Report")
        st.dataframe(sip_report, use_container_width=True)

    if not cohort.empty:
        st.subheader("Investor Cohort Analysis")
        st.dataframe(cohort, use_container_width=True)

# TAB 5: DATA EXPLORER

with tab5:
    st.header("Data Explorer")

    datasets = {
        "Fund Master": funds,
        "NAV History": nav,
        "AUM": aum,
        "SIP Inflows": sip,
        "Category Inflows": category,
        "Industry Folio Count": industry,
        "Scheme Performance": performance,
        "Investor Transactions": transactions,
        "Portfolio Holdings": holdings,
        "Benchmark Indices": benchmark
    }

    selected_dataset = st.selectbox(
        "Choose Dataset",
        list(datasets.keys())
    )

    selected_data = datasets[selected_dataset]

    if not selected_data.empty:
        st.write("Dataset Preview")
        st.dataframe(
            selected_data.head(100),
            use_container_width=True
        )

        csv = selected_data.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Dataset",
            data=csv,
            file_name=selected_dataset.replace(" ", "_") + ".csv",
            mime="text/csv"
        )
    else:
        st.warning("Dataset is empty or unavailable.")

# FOOTER

st.divider()
st.caption(
    "Bluestock Fintech | Mutual Fund Analytics Project | "
    "Educational and analytical dashboard. "
    "Historical data does not guarantee future performance."
)