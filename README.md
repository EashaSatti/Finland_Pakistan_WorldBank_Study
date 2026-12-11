# Finland vs Pakistan: World Bank Socio-Economic Comparative Study

## Project Overview

This project compares the socio-economic development of **Finland (developed economy)** and **Pakistan (developing economy)** using data from the World Bank Open Data platform.

The study covers the period **2000–2024** and explores economic performance, living standards, digital development, population and infrastructure through data analysis and visualization.

The project includes data collection, data cleaning, exploratory data analysis (EDA), comparative visualizations, correlation analysis, a PDF report and an interactive Streamlit dashboard.

## Project Objectives

- Collect socio-economic indicators using the World Bank API.
- Clean and preprocess the collected data.
- Compare Finland and Pakistan over 25 years.
- Analyze economic and social development trends.
- Create comparative charts and correlation heatmaps.
- Identify key development differences.
- Build an interactive Streamlit dashboard.

## Data Source

**World Bank – World Development Indicators (WDI)**

- Website: https://data.worldbank.org/
- API: https://api.worldbank.org/v2/
- Countries:
  - Finland (FIN)
  - Pakistan (PAK)
- Analysis period: 2000–2024

## Selected Indicators

The project uses nine socio-economic indicators:

| Indicator | Description |
|---|---|
| GDP per capita | Economic output per person (current US$) |
| GDP growth | Annual GDP growth (%) |
| Inflation | Consumer price inflation (%) |
| Life expectancy | Life expectancy at birth (years) |
| Population | Total population |
| Urban population | Urban population (% of total) |
| Internet users | Individuals using the internet (%) |
| Electricity access | Population with electricity access (%) |
| Unemployment | Unemployment rate (%) |

## Tools and Technologies

- Python
- Pandas
- NumPy
- Requests
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Jupyter Notebook
- ReportLab
- Git and GitHub

## Project Workflow

### 1. Data Collection

Data was collected from the World Bank API for Finland and Pakistan covering 2000–2024.

The collected raw dataset contains **450 observations** across nine indicators.

### 2. Data Cleaning and Preprocessing

- Checked dataset dimensions and data types.
- Identified duplicate records.
- Converted year and indicator values into appropriate numeric formats.
- Checked missing observations.
- Transformed the dataset from long format into wide format.
- Saved the cleaned dataset for further analysis.

**Cleaning results:**

- Raw observations: 450
- Cleaned observations: 450
- Duplicate records: 0
- Final wide dataset: 50 rows × 12 columns
- Missing observations: 4 in Pakistan's internet users indicator.

Missing values were preserved instead of being replaced with zero.

### 3. Exploratory Data Analysis (EDA)

Performed descriptive statistics and country-wise average comparisons to understand differences in socio-economic indicators.

### 4. Data Visualization

Created eight visualizations:

1. GDP per capita comparison
2. Life expectancy comparison
3. Internet users comparison
4. GDP growth comparison
5. Inflation comparison
6. Electricity access comparison
7. Finland correlation heatmap
8. Pakistan correlation heatmap

### 5. Comparative Analysis

Compared country performance using:

- Average indicator values from 2000–2024.
- Selected-year comparison between 2000 and 2024.
- Economic and social development indicators.
- Country-specific correlation analysis.

## Key Findings

Based on the analysis of 2000–2024:

- Finland's average GDP per capita was approximately **$44,413.77**, compared with Pakistan's **$1,130.62**.
- Finland's average life expectancy was **80.30 years**, compared with Pakistan's **64.82 years**.
- Average internet usage was **81.37% in Finland** and **11.34% in Pakistan**.
- Pakistan recorded higher average inflation of **9.51%**, compared with Finland's **1.90%**.
- Pakistan's average GDP growth was **3.97%**, compared with Finland's **1.30%**.
- Average electricity access was **100% in Finland** and **86.29% in Pakistan**.

These results demonstrate differences in economic output, living standards, digital connectivity and infrastructure.

## Streamlit Dashboard

An interactive Streamlit dashboard is included in this project.

Dashboard features:

- Country selection filters.
- Year range selection.
- Key Performance Indicator (KPI) cards.
- Interactive indicator trend charts.
- Average country comparison.
- Country-specific correlation heatmaps.
- Filtered dataset viewing.
- CSV download functionality.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Finland_Pakistan_WorldBank_W2_T1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Jupyter Notebook

Open the analysis notebook in Jupyter Notebook or VS Code and execute the cells.

### 5. Run the Streamlit Dashboard

```bash
streamlit run app.py
```

The dashboard will open in your web browser.

## Project Structure

```text
Finland_Pakistan_WorldBank_W2_T1/
│
├── data/
│   ├── raw/
│   │   └── world_bank_raw.csv
│   │
│   └── processed/
│       ├── finland_pakistan_cleaned.csv
│       └── country_comparison_2000_2024.csv
│
├── notebooks/
│   └── Analysis_Notebook.ipynb
│
├── charts/
│   ├── gdp_per_capita_comparison.png
│   ├── life_expectancy_comparison.png
│   ├── internet_users_comparison.png
│   ├── gdp_growth_comparison.png
│   ├── inflation_comparison.png
│   ├── electricity_access_comparison.png
│   ├── finland_correlation_heatmap.png
│   └── pakistan_correlation_heatmap.png
│
├── reports/
│   └── Finland_Pakistan_Comparative_Report.pdf
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Limitations

- Four observations for Pakistan's internet users indicator were missing.
- GDP per capita is measured in current US dollars and is not inflation-adjusted.
- Correlation does not establish causation.
- The analysis depends on the availability and reporting of World Bank data.

## Conclusion

This comparative study highlights differences in socio-economic development between Finland and Pakistan from 2000 to 2024.

Finland demonstrated higher average GDP per capita, life expectancy, internet usage and electricity access. Pakistan also showed progress in several indicators, including life expectancy and electricity access, alongside higher average GDP growth.

The project demonstrates how publicly available World Bank data can be used with Python to explore development patterns and communicate findings through analytical reports and interactive dashboards.

## Author

World Bank Comparative Data Analysis Project

**Technologies:** Python | Pandas | Matplotlib | Seaborn | Plotly | Streamlit | GitHub

**Data Source:** World Bank Open Data