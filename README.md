# 🌾 Farm Revenue & Cost Analysis Report

**Author:** Mousumi Paul  
**Project Type:** Agricultural Business Intelligence & Profitability Analysis

---

## 📋 Project Overview

This project analyzes profitability across different crop types using Excel/Google Sheets and Power BI / Tableau dashboards. It maps farm expenses (seeds, labor, irrigation), calculates profit margins, break-even points, and seasonal trends to guide business decisions.

---

## 📁 Project Structure

```
farm-revenue-analysis/
│
├── data/
│   ├── raw/                          # Original data from farmers (CSV/Excel)
│   │   ├── farmer_survey_data.csv
│   │   ├── crop_prices_market.csv
│   │   └── weather_seasonal_data.csv
│   │
│   └── processed/                    # Cleaned & transformed data
│       ├── farm_cost_analysis.xlsx
│       └── profit_margin_summary.xlsx
│
├── notebooks/
│   ├── 01_data_cleaning.ipynb        # Data preprocessing & exploration
│   ├── 02_cost_analysis.ipynb        # Expense breakdown analysis
│   ├── 03_profitability_analysis.ipynb # Profit margins & break-even
│   └── 04_seasonal_trends.ipynb      # Seasonal trend analysis
│
├── scripts/
│   ├── generate_sample_data.py       # Generates sample farm dataset
│   ├── data_processing.py            # ETL pipeline
│   ├── cost_analysis.py              # Cost calculation logic
│   └── export_to_excel.py            # Exports results to Excel
│
├── dashboards/
│   ├── PowerBI/
│   │   ├── farm_analysis.pbix        # Power BI dashboard file
│   │   └── dashboard_guide.md        # How to use the dashboard
│   └── Tableau/
│       ├── farm_analysis.twbx        # Tableau workbook
│       └── dashboard_guide.md
│
├── reports/
│   ├── farm_revenue_report.xlsx      # Final Excel analysis report
│   └── executive_summary.pdf        # Management summary
│
├── docs/
│   ├── data_dictionary.md           # Column definitions
│   ├── methodology.md               # Analysis approach
│   └── setup_guide.md              # How to run the project
│
├── src/
│   ├── data_collection/
│   │   ├── farmer_survey_template.xlsx
│   │   └── data_validator.py
│   ├── analysis/
│   │   ├── profitability.py
│   │   ├── breakeven.py
│   │   └── seasonal_trends.py
│   └── visualization/
│       ├── charts.py
│       └── dashboard_export.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/mousumi-paul/farm-revenue-analysis.git
cd farm-revenue-analysis
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Generate Sample Data
```bash
python scripts/generate_sample_data.py
```

### 4. Run the Analysis
```bash
python scripts/data_processing.py
python scripts/export_to_excel.py
```

### 5. Open Notebooks (Optional)
```bash
jupyter notebook notebooks/
```

---

## 📊 Key Metrics Analyzed

| Metric | Description |
|--------|-------------|
| **Profit Margin** | Revenue minus total cost per crop |
| **Break-Even Point** | Minimum yield needed to cover costs |
| **Cost per Acre** | Seeds + Labor + Irrigation + Misc |
| **ROI per Crop** | Return on investment by crop type |
| **Seasonal Trends** | Monthly revenue & cost fluctuations |

---

## 🌱 Crops Covered

- Rice | Wheat | Corn | Sugarcane | Cotton | Soybean | Tomato | Potato

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python (pandas, openpyxl) | Data processing & Excel export |
| Excel / Google Sheets | Financial modeling |
| Power BI / Tableau | Interactive dashboards |
| Jupyter Notebook | Exploratory analysis |

---

## 📬 Contact

**Mousumi Paul**  
GitHub: [@mousumi-paul](https://github.com/mousumi-paul)
