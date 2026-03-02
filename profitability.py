"""
profitability.py
Author: Mousumi Paul
Core profitability calculation functions
"""

import pandas as pd
import numpy as np


def profit_by_crop(df: pd.DataFrame) -> pd.DataFrame:
    """Returns average revenue, cost, profit and margin by crop."""
    return df.groupby("Crop").agg(
        Avg_Revenue        = ("Total_Revenue", "mean"),
        Avg_Cost           = ("Total_Cost", "mean"),
        Avg_Net_Profit     = ("Net_Profit", "mean"),
        Avg_Margin_Pct     = ("Profit_Margin_Pct", "mean"),
        Total_Net_Profit   = ("Net_Profit", "sum"),
        Farmer_Count       = ("Farmer_ID", "count"),
    ).round(2).reset_index()


def roi_by_crop(df: pd.DataFrame) -> pd.DataFrame:
    """Return on Investment = (Net Profit / Total Cost) * 100"""
    grp = df.groupby("Crop").agg(
        Total_Revenue = ("Total_Revenue", "sum"),
        Total_Cost    = ("Total_Cost", "sum"),
        Net_Profit    = ("Net_Profit", "sum"),
    )
    grp["ROI_Pct"] = ((grp["Net_Profit"] / grp["Total_Cost"]) * 100).round(2)
    return grp.reset_index()


def top_profitable_crops(df: pd.DataFrame, n: int = 3) -> pd.DataFrame:
    """Return top N crops by average profit margin."""
    result = profit_by_crop(df)
    return result.nlargest(n, "Avg_Margin_Pct")[["Crop", "Avg_Margin_Pct", "Avg_Net_Profit"]]


def loss_making_records(df: pd.DataFrame) -> pd.DataFrame:
    """Returns rows where Net_Profit < 0."""
    return df[df["Net_Profit"] < 0].copy()


def profitability_by_region(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby(["Region", "Crop"]).agg(
        Avg_Margin = ("Profit_Margin_Pct", "mean"),
        Avg_Profit = ("Net_Profit", "mean"),
    ).round(2).reset_index()
