"""
data_processing.py
Author: Mousumi Paul
Cleans and transforms raw farm data into analysis-ready format
"""

import pandas as pd
import numpy as np
import os

def load_raw_data(path="data/raw/farmer_survey_data.csv"):
    df = pd.read_csv(path)
    print(f"Loaded {len(df)} records from {path}")
    return df

def clean_data(df):
    # Remove duplicates
    df = df.drop_duplicates()

    # Fill missing values
    num_cols = df.select_dtypes(include=np.number).columns
    df[num_cols] = df[num_cols].fillna(df[num_cols].median())

    # Remove negative revenue rows
    df = df[df["Total_Revenue"] > 0]

    # Cap extreme outliers using IQR
    for col in ["Net_Profit", "Total_Revenue", "Total_Cost"]:
        Q1, Q3 = df[col].quantile([0.01, 0.99])
        df = df[(df[col] >= Q1) & (df[col] <= Q3)]

    return df.reset_index(drop=True)

def feature_engineer(df):
    df["Cost_Revenue_Ratio"] = (df["Total_Cost"] / df["Total_Revenue"]).round(4)
    df["Labor_Share_Pct"]    = (df["Labor_Cost_Per_Acre"] / df["Total_Cost_Per_Acre"] * 100).round(2)
    df["Seed_Share_Pct"]     = (df["Seed_Cost_Per_Acre"] / df["Total_Cost_Per_Acre"] * 100).round(2)
    df["Is_Profitable"]      = (df["Net_Profit"] > 0).astype(int)
    df["Quarter"] = pd.cut(df["Month"], bins=[0,3,6,9,12],
                           labels=["Q1","Q2","Q3","Q4"])
    return df

def save_processed(df, out_path="data/processed/farm_cost_analysis.xlsx"):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    df.to_excel(out_path, index=False)
    print(f"✅ Processed data saved → {out_path}")

    # Save CSV copy too
    csv_path = out_path.replace(".xlsx", ".csv")
    df.to_csv(csv_path, index=False)

    # Profit summary
    summary = df.groupby("Crop").agg(
        Records=("Farmer_ID","count"),
        Avg_Profit=("Net_Profit","mean"),
        Avg_Margin=("Profit_Margin_Pct","mean"),
        Profitable_Pct=("Is_Profitable","mean"),
    ).round(2)
    summary["Profitable_Pct"] = (summary["Profitable_Pct"] * 100).round(1)
    summary.to_excel("data/processed/profit_margin_summary.xlsx")
    print("✅ Profit summary saved → data/processed/profit_margin_summary.xlsx")

def main():
    df = load_raw_data()
    df = clean_data(df)
    df = feature_engineer(df)
    save_processed(df)
    print(f"\n📊 Final dataset: {df.shape[0]} rows × {df.shape[1]} columns")

if __name__ == "__main__":
    main()
