# 📖 Data Dictionary
**Author:** Mousumi Paul

## farmer_survey_data.csv / farm_cost_analysis.xlsx

| Column | Type | Unit | Description |
|--------|------|------|-------------|
| Farmer_ID | string | — | Unique farmer identifier (F0001–F0200) |
| Crop | string | — | Crop type: Rice, Wheat, Corn, etc. |
| Season | string | — | Growing season (Kharif / Rabi / Zaid) |
| Region | string | — | Geographic region (North/South/East/West/Central) |
| Year | integer | — | Harvest year (2022–2024) |
| Month | integer | 1–12 | Harvest month |
| Area_Acres | float | Acres | Total cultivated area |
| Seed_Cost_Per_Acre | float | INR | Seed & planting material cost |
| Labor_Cost_Per_Acre | float | INR | Wages for all farm labor |
| Irrigation_Cost_Per_Acre | float | INR | Water, pump, channel maintenance |
| Fertilizer_Cost_Per_Acre | float | INR | Organic & chemical fertilizers |
| Pesticide_Cost_Per_Acre | float | INR | Pesticides, herbicides, fungicides |
| Machinery_Cost_Per_Acre | float | INR | Tractor rental, harvester, etc. |
| Misc_Cost_Per_Acre | float | INR | Storage, transport, misc |
| Total_Cost_Per_Acre | float | INR | Sum of all costs per acre |
| Yield_Quintals_Per_Acre | float | Quintals | Actual harvest yield per acre |
| Market_Price_Per_Quintal | float | INR | Selling price at market |
| Revenue_Per_Acre | float | INR | Yield × Market Price |
| Total_Revenue | float | INR | Revenue_Per_Acre × Area_Acres |
| Total_Cost | float | INR | Total_Cost_Per_Acre × Area_Acres |
| Net_Profit | float | INR | Total_Revenue − Total_Cost |
| Profit_Margin_Pct | float | % | (Net_Profit / Total_Revenue) × 100 |
| Cost_Revenue_Ratio | float | ratio | Total_Cost / Total_Revenue |
| Labor_Share_Pct | float | % | Labor cost as % of total cost |
| Seed_Share_Pct | float | % | Seed cost as % of total cost |
| Is_Profitable | int | 0/1 | 1 if Net_Profit > 0 |
| Quarter | string | Q1–Q4 | Calendar quarter of harvest |

## crop_prices_market.csv

| Column | Description |
|--------|-------------|
| Crop | Crop name |
| Min_Price_Per_Quintal | Lowest recorded market price (INR) |
| Max_Price_Per_Quintal | Highest recorded market price (INR) |
| MSP_2024 | Minimum Support Price set by government (INR) |

---

## Key Formulas

| Metric | Formula |
|--------|---------|
| Net Profit | Revenue − Total Cost |
| Profit Margin % | (Net Profit / Revenue) × 100 |
| ROI % | (Net Profit / Total Cost) × 100 |
| Break-Even Yield | Total Cost Per Acre / Market Price Per Quintal |
| Safety Margin | Actual Yield − Break-Even Yield |
| Cost-Revenue Ratio | Total Cost / Total Revenue |
