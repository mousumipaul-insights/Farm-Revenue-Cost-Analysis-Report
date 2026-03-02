"""
generate_sample_data.py
Author: Mousumi Paul
Generates realistic sample farm revenue and cost data
"""

import pandas as pd
import numpy as np
import os

np.random.seed(42)

CROPS = ["Rice", "Wheat", "Corn", "Sugarcane", "Cotton", "Soybean", "Tomato", "Potato"]
SEASONS = ["Kharif (Jun-Oct)", "Rabi (Nov-Mar)", "Zaid (Apr-Jun)"]
REGIONS = ["North", "South", "East", "West", "Central"]

def generate_farmer_data(n=200):
    records = []
    for i in range(n):
        crop = np.random.choice(CROPS)
        season = np.random.choice(SEASONS)
        region = np.random.choice(REGIONS)
        area_acres = round(np.random.uniform(1, 20), 2)

        # Cost components per acre (INR)
        seed_cost = np.random.uniform(800, 3000)
        labor_cost = np.random.uniform(2000, 8000)
        irrigation_cost = np.random.uniform(500, 3000)
        fertilizer_cost = np.random.uniform(1000, 4000)
        pesticide_cost = np.random.uniform(300, 1500)
        machinery_cost = np.random.uniform(500, 2500)
        misc_cost = np.random.uniform(200, 800)

        total_cost_per_acre = (seed_cost + labor_cost + irrigation_cost +
                               fertilizer_cost + pesticide_cost + machinery_cost + misc_cost)

        yield_per_acre = np.random.uniform(8, 40)  # quintals
        market_price = np.random.uniform(800, 5000)  # INR per quintal

        revenue_per_acre = yield_per_acre * market_price
        total_revenue = revenue_per_acre * area_acres
        total_cost = total_cost_per_acre * area_acres
        net_profit = total_revenue - total_cost
        profit_margin_pct = (net_profit / total_revenue) * 100 if total_revenue > 0 else 0

        year = np.random.choice([2022, 2023, 2024])
        month = np.random.randint(1, 13)

        records.append({
            "Farmer_ID": f"F{str(i+1).zfill(4)}",
            "Crop": crop,
            "Season": season,
            "Region": region,
            "Year": year,
            "Month": month,
            "Area_Acres": area_acres,
            "Seed_Cost_Per_Acre": round(seed_cost, 2),
            "Labor_Cost_Per_Acre": round(labor_cost, 2),
            "Irrigation_Cost_Per_Acre": round(irrigation_cost, 2),
            "Fertilizer_Cost_Per_Acre": round(fertilizer_cost, 2),
            "Pesticide_Cost_Per_Acre": round(pesticide_cost, 2),
            "Machinery_Cost_Per_Acre": round(machinery_cost, 2),
            "Misc_Cost_Per_Acre": round(misc_cost, 2),
            "Total_Cost_Per_Acre": round(total_cost_per_acre, 2),
            "Yield_Quintals_Per_Acre": round(yield_per_acre, 2),
            "Market_Price_Per_Quintal": round(market_price, 2),
            "Revenue_Per_Acre": round(revenue_per_acre, 2),
            "Total_Revenue": round(total_revenue, 2),
            "Total_Cost": round(total_cost, 2),
            "Net_Profit": round(net_profit, 2),
            "Profit_Margin_Pct": round(profit_margin_pct, 2),
        })

    return pd.DataFrame(records)

if __name__ == "__main__":
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)

    df = generate_farmer_data(200)
    df.to_csv("data/raw/farmer_survey_data.csv", index=False)
    print(f"✅ Generated {len(df)} farmer records → data/raw/farmer_survey_data.csv")

    # Market prices reference
    market_data = pd.DataFrame({
        "Crop": CROPS,
        "Min_Price_Per_Quintal": [1200, 1500, 900, 300, 5500, 3800, 800, 600],
        "Max_Price_Per_Quintal": [2200, 2200, 1600, 500, 7000, 5500, 2000, 1200],
        "MSP_2024": [2183, 2275, 1735, 315, 6620, 4600, None, None],
    })
    market_data.to_csv("data/raw/crop_prices_market.csv", index=False)
    print("✅ Market price reference saved → data/raw/crop_prices_market.csv")
