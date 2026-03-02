# 📊 Power BI Dashboard Guide
**Author:** Mousumi Paul

## Setup Instructions

### 1. Open the Dashboard
- Open `farm_analysis.pbix` in **Power BI Desktop**
- Click **Refresh** to load latest data from `data/processed/farm_cost_analysis.xlsx`

### 2. Data Connection
- Go to **Home → Transform Data**
- Update file paths to point to your local `data/processed/` folder

---

## Dashboard Pages

### Page 1: Executive Overview
| Visual | Type | KPIs |
|--------|------|------|
| Total Revenue | Card | Sum of Total_Revenue |
| Total Net Profit | Card | Sum of Net_Profit |
| Avg Profit Margin | Card | Mean Profit_Margin_Pct |
| Revenue by Crop | Bar Chart | Crop vs Total_Revenue |
| Profit vs Cost | Grouped Bar | Crop vs Net_Profit & Total_Cost |

### Page 2: Cost Breakdown
| Visual | Type | Description |
|--------|------|-------------|
| Cost Components Pie | Donut | Seed/Labor/Irrigation/Fertilizer/Pesticide |
| Cost per Acre by Crop | Stacked Bar | All cost categories stacked |
| Labor Share Trend | Line | Monthly labor cost % |

### Page 3: Profitability Analysis
| Visual | Type | Description |
|--------|------|-------------|
| Profit Margin Ranking | Horizontal Bar | Crops sorted by margin |
| ROI Comparison | Column Chart | ROI% by crop |
| Loss-Making Records | Table | Filtered Net_Profit < 0 |
| Scatter: Yield vs Profit | Scatter | Yield vs Net_Profit colored by crop |

### Page 4: Seasonal Trends
| Visual | Type | Description |
|--------|------|-------------|
| Monthly Revenue Line | Line Chart | Month vs Avg_Revenue |
| Season Comparison | Grouped Bar | Season vs Avg_Profit by Crop |
| Year-over-Year | Matrix | Crop × Year heatmap of margins |

### Page 5: Break-Even Analysis
| Visual | Type | Description |
|--------|------|-------------|
| Break-Even vs Actual | Clustered Bar | BEP vs Actual Yield |
| Safety Margin Gauge | Gauge | Per-crop safety margin |
| BEP Table | Table | Full break-even reference |

---

## Filters / Slicers
- Crop (multi-select)
- Season
- Region
- Year
- Profitability Status (Profitable / Loss)

---

## Refresh Schedule
Set up scheduled refresh in Power BI Service after publishing:
- Go to **Dataset Settings → Scheduled Refresh**
- Connect to your data gateway
- Set daily refresh
