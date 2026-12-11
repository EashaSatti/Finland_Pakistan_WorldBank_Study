
# ==============================================
# FINLAND VS PAKISTAN
# WORLD BANK COMPARATIVE DASHBOARD
# ==============================================

import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==============================================
# PAGE CONFIGURATION
# ==============================================

st.set_page_config(
    page_title="Finland vs Pakistan Dashboard",
    page_icon="🌍",
    layout="wide"
)

# ==============================================
# PROJECT PATH AND DATA LOADING
# ==============================================

PROJECT_DIR = Path(__file__).resolve().parent

DATA_FILE = (
    PROJECT_DIR / "data" / "processed"
    / "finland_pakistan_cleaned.csv"
)

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)
    return data

df = load_data()

# ==============================================
# DASHBOARD TITLE
# ==============================================

st.title("🌍 Finland vs Pakistan")
st.subheader("World Bank Socio-Economic Comparative Dashboard")

st.markdown(
    """
    Explore and compare the socio-economic development
    of Finland and Pakistan from 2000 to 2024.
    """
)

st.divider()

# ==============================================
# SIDEBAR FILTERS
# ==============================================

st.sidebar.header("Dashboard Filters")

countries = st.sidebar.multiselect(
    "Select Countries",
    options=sorted(df["country"].unique()),
    default=["Finland", "Pakistan"]
)

min_year = int(df["year"].min())
max_year = int(df["year"].max())

year_range = st.sidebar.slider(
    "Select Year Range",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)

indicator_options = {
    "GDP Per Capita": "gdp_per_capita",
    "GDP Growth": "gdp_growth",
    "Inflation": "inflation",
    "Life Expectancy": "life_expectancy",
    "Population": "population",
    "Urban Population": "urban_population",
    "Internet Users": "internet_users",
    "Electricity Access": "electricity_access",
    "Unemployment": "unemployment"
}

selected_indicator = st.sidebar.selectbox(
    "Select Indicator for Trend Analysis",
    options=list(indicator_options.keys())
)

# ==============================================
# FILTER DATA
# ==============================================

filtered_df = df[
    (df["country"].isin(countries)) &
    (df["year"] >= year_range[0]) &
    (df["year"] <= year_range[1])
].copy()

if filtered_df.empty:

    st.warning(
        "Please select at least one country "
        "and a valid year range."
    )

    st.stop()

# ==============================================
# KPI METRICS
# ==============================================

st.header("📊 Key Performance Indicators")

kpi1, kpi2, kpi3, kpi4 = st.columns(4)

with kpi1:
    value = filtered_df["gdp_per_capita"].mean()
    st.metric(
        "Average GDP Per Capita",
        f"${value:,.2f}" if pd.notna(value) else "N/A"
    )

with kpi2:
    value = filtered_df["life_expectancy"].mean()
    st.metric(
        "Average Life Expectancy",
        f"{value:.2f} years" if pd.notna(value) else "N/A"
    )

with kpi3:
    value = filtered_df["internet_users"].mean()
    st.metric(
        "Average Internet Users",
        f"{value:.2f}%" if pd.notna(value) else "N/A"
    )

with kpi4:
    value = filtered_df["electricity_access"].mean()
    st.metric(
        "Average Electricity Access",
        f"{value:.2f}%" if pd.notna(value) else "N/A"
    )

st.caption(
    "KPI values represent averages across the selected "
    "countries and selected years."
)

st.divider()

# ==============================================
# TREND ANALYSIS
# ==============================================

st.header("📈 Indicator Trend Analysis")

indicator_column = indicator_options[selected_indicator]

trend_fig = px.line(
    filtered_df,
    x="year",
    y=indicator_column,
    color="country",
    markers=True,
    title=f"{selected_indicator}: Country Comparison",
    labels={
        "year": "Year",
        indicator_column: selected_indicator,
        "country": "Country"
    }
)

trend_fig.update_layout(
    hovermode="x unified",
    template="plotly_white"
)

st.plotly_chart(
    trend_fig,
    use_container_width=True
)

# ==============================================
# COUNTRY COMPARISON
# ==============================================

st.header("📊 Average Country Comparison")

comparison_columns = [
    "gdp_per_capita",
    "gdp_growth",
    "inflation",
    "life_expectancy",
    "population",
    "urban_population",
    "internet_users",
    "electricity_access",
    "unemployment"
]

comparison_df = (
    filtered_df.groupby("country")[comparison_columns]
    .mean()
    .reset_index()
)

comparison_fig = px.bar(
    comparison_df,
    x="country",
    y=indicator_column,
    color="country",
    title=f"Average {selected_indicator} by Country",
    labels={
        "country": "Country",
        indicator_column: selected_indicator
    },
    barmode="group"
)

comparison_fig.update_layout(
    template="plotly_white"
)

st.plotly_chart(
    comparison_fig,
    use_container_width=True
)

# ==============================================
# COUNTRY COMPARISON TABLE
# ==============================================

st.subheader("Country Statistics")

st.dataframe(
    comparison_df.round(2),
    use_container_width=True,
    hide_index=True
)

st.divider()

# ==============================================
# CORRELATION HEATMAP
# ==============================================

st.header("🔥 Correlation Analysis")

correlation_country = st.selectbox(
    "Select Country for Correlation Analysis",
    options=sorted(filtered_df["country"].unique())
)

numeric_columns = [
    "gdp_per_capita",
    "gdp_growth",
    "inflation",
    "life_expectancy",
    "population",
    "urban_population",
    "internet_users",
    "electricity_access",
    "unemployment"
]

country_corr_data = filtered_df[
    filtered_df["country"] == correlation_country
][numeric_columns]

correlation_matrix = country_corr_data.corr()

correlation_fig = px.imshow(
    correlation_matrix,
    text_auto=".2f",
    aspect="auto",
    color_continuous_scale="RdBu_r",
    zmin=-1,
    zmax=1,
    title=f"{correlation_country}: Correlation Heatmap"
)

correlation_fig.update_layout(
    template="plotly_white"
)

st.plotly_chart(
    correlation_fig,
    use_container_width=True
)

st.caption(
    "Correlation measures linear association, not causation. "
    "Constant indicators may have undefined correlations."
)

st.divider()

# ==============================================
# RAW FILTERED DATA
# ==============================================

with st.expander("View Filtered Dataset"):

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv_data,
        file_name="finland_pakistan_filtered_data.csv",
        mime="text/csv"
    )

# ==============================================
# FOOTER
# ==============================================

st.divider()

st.markdown(
    """
    **Data Source:** World Bank Open Data

    **Countries:** Finland and Pakistan

    **Analysis Period:** 2000–2024

    **Tools:** Python, Pandas, Plotly and Streamlit
    """
)

st.caption("Finland vs Pakistan | World Bank Comparative Study")
