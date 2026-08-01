# World's Largest Companies Analysis


## Project Overview

This project performs an end-to-end data analysis on the **world's 50 largest companies by revenue**, sourced directly from Wikipedia via web scraping. The goal is to explore the economic landscape of global business giants — examining revenue distribution, profitability, workforce scale, and industry dominance — and to transform raw, messy data into actionable business intelligence.

The analysis covers the full data science workflow: from raw web scraping and data cleaning, through feature engineering and exploratory data analysis (EDA), to rich static and interactive visualizations that tell a compelling story about global commerce.

---

## Objectives

- **Identify revenue leaders** — Rank and profile the highest-grossing companies across the globe.
- **Analyze industry composition** — Understand which sectors dominate the global revenue landscape.
- **Assess profitability** — Compare profit margins across companies and industries to distinguish efficient operators from volume players.
- **Measure workforce productivity** — Evaluate revenue and profit per employee as a proxy for operational efficiency.
- **Uncover geographic patterns** — Map company distribution across countries and continents.
- **Explore relationships** — Investigate correlations between revenue, profit, employee count, and profit margin.
- **Derive business insights** — Translate analytical findings into clear, stakeholder-ready conclusions.

---

## Dataset

| Attribute | Details |
|-----------|---------|
| **Source** | [Wikipedia — List of Largest Companies by Revenue](https://en.wikipedia.org/wiki/List_of_largest_companies_by_revenue) |
| **Collection Method** | Custom Python web scraper using `requests` + `BeautifulSoup` |
| **Number of Rows** | 50 companies |
| **Number of Columns** | 7 |

### Main Variables

| Column | Description | Type |
|--------|-------------|------|
| `Rank` | Global revenue ranking (1–50) | Integer |
| `Company` | Official company name | String |
| `Country` | Country of headquarters | String |
| `Industry` | Primary industry / sector | String |
| `Revenue` | Annual revenue (USD Billions) | Float |
| `Profit` | Annual net profit (USD Billions) | Float |
| `Employees` | Total number of employees worldwide | Integer |

> **Note:** The raw dataset contained formatting inconsistencies including comma-separated employee counts, `n/a` profit values, and mixed industry labels — all addressed during the cleaning phase.

---

## Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Python 3.x** | Core programming language for all analysis and scripting |
| **Pandas** | Data loading, manipulation, cleaning, and aggregation |
| **NumPy** | Numerical operations and array-based computations |
| **Regular Expressions (`re`)** | Pattern-based text cleaning (e.g., stripping commas from employee counts, parsing numeric strings) |
| **Matplotlib** | Static chart generation — bar charts, scatter plots, histograms |
| **Seaborn** | Statistical visualizations — boxplots, correlation heatmaps, distribution plots |
| **Plotly** | Interactive, browser-based charts and dashboards |
| **Jupyter Notebook** | Iterative analysis environment combining code, output, and narrative |

---

## Project Workflow

```
┌─────────────────────────────────────┐
│   1. Data Collection                │
│   Web scraping Wikipedia with       │
│   requests + BeautifulSoup          │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│   2. Data Inspection                │
│   Shape, dtypes, head/tail,         │
│   value counts, basic statistics    │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│   3. Data Quality Assessment        │
│   Missing values, duplicates,       │
│   inconsistent formats, outliers    │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│   4. Data Cleaning                  │
│   Strip commas from employees,      │
│   handle n/a profits, fix dtypes,   │
│   standardize industry labels       │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│   5. Feature Engineering            │
│   Profit Margin %, Revenue per      │
│   Employee, Profit per Employee     │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│   6. Exploratory Data Analysis      │
│   Aggregations by country/industry, │
│   rankings, correlation analysis    │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│   7. Visualization                  │
│   13 static charts (Matplotlib /    │
│   Seaborn) + interactive Plotly     │
│   dashboard                         │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│   8. Business Insights              │
│   Key takeaways, patterns, and      │
│   stakeholder-ready conclusions     │
└─────────────────────────────────────┘
```

### Phase Details

**1. Data Collection / Dataset Loading**
The dataset was web-scraped from Wikipedia using a custom Python script (`src/collect_data.py`) that uses `requests` to fetch the HTML page and `BeautifulSoup` to parse the revenue table. The raw output was saved to `cleaned_data/row/largest_companies.csv`.

**2. Data Inspection**
Initial inspection involved reviewing shape, column types, sample rows, and basic descriptive statistics to understand the data landscape before any transformation.

**3. Data Quality Assessment**
A systematic audit was performed to identify: missing/null values (`n/a` entries in Profit), improper data types (employees stored as strings with commas), and inconsistent industry labeling.

**4. Data Cleaning**
Performed in `cleaning.ipynb`:
- Removed comma separators from the `Employees` column using Regular Expressions
- Replaced `n/a` profit values with `NaN` and applied appropriate imputation strategies
- Converted `Revenue`, `Profit`, and `Employees` columns to numeric types
- Standardized column names to lowercase snake_case

**5. Feature Engineering**
Performed in `feature_engineering.ipynb`:
- **Profit Margin (%)** = `(Profit / Revenue) × 100`
- **Revenue per Employee** = `Revenue / Employees` (USD)
- **Profit per Employee** = `Profit / Employees` (USD)

**6. Exploratory Data Analysis (EDA)**
Conducted in `company_analysis.ipynb`:
- Industry-level aggregations (mean revenue, mean profit, company count)
- Country-level distributions and rankings
- Correlation analysis between key numerical metrics
- Identification of top performers and outliers

**7. Visualization**
13 static charts were generated and saved to `charts/static/`, covering:
- Top 10 companies by revenue and profit
- Revenue & profit averages by industry
- Profit margin distributions and boxplots
- Revenue vs. profit and employee vs. revenue scatter plots
- Correlation matrix heatmap
- Revenue-per-employee rankings

An interactive Plotly notebook is available at `charts/interactive/interactive.ipynb`.

**8. Business Insights**
Final conclusions distilled from the analysis, highlighting industry dominance, efficiency champions, and geographic concentration of global wealth.

---

## Key Findings

- 🇺🇸 **The United States dominates** — With the most companies in the top 50, the US leads in both count and aggregate revenue, driven by tech giants and healthcare conglomerates.
- 🇨🇳 **China is the second powerhouse** — Chinese companies are concentrated in Oil & Gas, Construction, Financials, and State Grid utilities, reflecting state-backed enterprise scale.
- **Technology sector leads in profitability** — Despite not always having the highest revenues, tech companies (Apple, Alphabet, Nvidia, Microsoft) post the highest profit margins, with **Nvidia** standing out as an efficiency outlier at ~56% profit margin.
- **Oil & Gas dominates by revenue** — The energy sector accounts for a large share of top-50 revenue, but profit margins are considerably lower than tech.
- **Retail employs the most** — Companies like Walmart (~2.1M employees) and Amazon (~1.58M) employ far more people than any other sector, yet their margins are thin.
- **Revenue and Profit are strongly correlated** — but significant outliers exist where high-revenue companies report disproportionately low profits (e.g., commodity traders like Vitol and Trafigura).
- **Revenue per Employee varies enormously** — Saudi Aramco and tech companies generate hundreds of thousands of dollars per employee, while labour-intensive industries like retail and construction generate far less.
- **Financial sector is highly profitable** — Chinese and US banks (ICBC, JPMorgan Chase) rank among the most profitable companies despite moderate revenue figures.

---

## Project Structure

```
DA Project/
│
├── 📓 cleaning.ipynb                    # Data cleaning notebook (regex, type fixes, null handling)
├── 📓 company_analysis.ipynb            # Main EDA and visualization notebook
├── 📓 feature_engineering.ipynb         # Derived metrics (profit margin, revenue per employee)
├── 📄 README.md                         # Project documentation (this file)
│
├── 📂 src/
│   ├── collect_data.py                  # Web scraper (Wikipedia → CSV)
│   └── data_utils.py                    # Shared utility functions
│
├── 📂 cleaned_data/
│   ├── 📂 row/
│   │   └── largest_companies.csv        # Raw scraped dataset (original, uncleaned)
│   └── companies_cleaned.csv            # Cleaned and processed dataset
│
└── 📂 charts/
    ├── 📂 static/                       # Static PNG charts (Matplotlib / Seaborn)
    │   ├── Top 10 Companies by Revenue.png
    │   ├── Top 10 Companies by Profit.png
    │   ├── Average Revenue & Profit by Industry.png
    │   ├── Company Counts by Country.png
    │   ├── Company Counts by Industry.png
    │   ├── Correlation Matrix of Key Business Metrics.png
    │   ├── Distribution of Profit Margins.png
    │   ├── Boxplot of Profit Margins.png
    │   ├── Profit Margin Spread Across Industries.png
    │   ├── Relationship Revenue vs Profit.png
    │   ├── Relationship Employee Count vs Revenue.png
    │   ├── Top 10 Companies Revenue per Employee.png
    │   └── Top 10 Industries Avg Revenue per Employee.png
    │
    └── 📂 interactive/
        └── interactive.ipynb            # Interactive Plotly dashboard notebook
``` │   
    │
    └── Streamlit/app.py              # Streamlit dashboard for interactive analysis

---

## Getting Started

### Prerequisites

## License

This project is for educational and analytical purposes. Data sourced from [Wikipedia](https://en.wikipedia.org/wiki/List_of_largest_companies_by_revenue) under the [Creative Commons Attribution-ShareAlike License](https://creativecommons.org/licenses/by-sa/4.0/).

