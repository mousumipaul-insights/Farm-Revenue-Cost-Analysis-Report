"""
breakeven.py
Author: Mousumi Paul
Break-even point calculations for each crop
"""

import pandas as pd


def calculate_breakeven(df: pd.DataFrame) -> pd.DataFrame:
    """
    Break-Even Yield (quintals/acre) = Total Cost Per Acre / Market Price Per Quintal
    Safety Margin = Actual Yield - Break-Even Yield
    """
    grp = df.groupby("Crop").agg(
        Avg_Cost_Per_Acre    = ("Total_Cost_Per_Acre", "mean"),
        Avg_Market_Price     = ("Market_Price_Per_Quintal", "mean"),
        Avg_Actual_Yield     = ("Yield_Quintals_Per_Acre", "mean"),
        Avg_Revenue_Per_Acre = ("Revenue_Per_Acre", "mean"),
    ).reset_index()

    grp["Breakeven_Yield_Qtl"] = (
        grp["Avg_Cost_Per_Acre"] / grp["Avg_Market_Price"]
    ).round(2)

    grp["Safety_Margin_Qtl"] = (
        grp["Avg_Actual_Yield"] - grp["Breakeven_Yield_Qtl"]
    ).round(2)

    grp["Safety_Margin_Pct"] = (
        grp["Safety_Margin_Qtl"] / grp["Avg_Actual_Yield"] * 100
    ).round(2)

    grp["Status"] = grp["Safety_Margin_Qtl"].apply(
        lambda x: "✅ Above Break-Even" if x > 0 else "❌ Below Break-Even"
    )

    return grp.round(2)


def breakeven_revenue(df: pd.DataFrame) -> pd.DataFrame:
    """Minimum revenue needed per acre to cover costs."""
    grp = df.groupby("Crop").agg(
        Avg_Cost_Per_Acre    = ("Total_Cost_Per_Acre", "mean"),
        Avg_Revenue_Per_Acre = ("Revenue_Per_Acre", "mean"),
    ).reset_index()
    grp["Surplus_Deficit"] = (grp["Avg_Revenue_Per_Acre"] - grp["Avg_Cost_Per_Acre"]).round(2)
    return grp
