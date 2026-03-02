"""
seasonal_trends.py
Author: Mousumi Paul
Seasonal and monthly trend analysis
"""

import pandas as pd


MONTH_NAMES = {1:"Jan",2:"Feb",3:"Mar",4:"Apr",5:"May",6:"Jun",
               7:"Jul",8:"Aug",9:"Sep",10:"Oct",11:"Nov",12:"Dec"}


def monthly_trends(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["Month_Name"] = df["Month"].map(MONTH_NAMES)
    return df.groupby(["Year","Month","Month_Name"]).agg(
        Avg_Revenue = ("Total_Revenue","mean"),
        Avg_Cost    = ("Total_Cost","mean"),
        Avg_Profit  = ("Net_Profit","mean"),
        Record_Count= ("Farmer_ID","count"),
    ).round(2).reset_index().sort_values(["Year","Month"])


def seasonal_crop_performance(df: pd.DataFrame) -> pd.DataFrame:
    return df.groupby(["Season","Crop"]).agg(
        Avg_Revenue    = ("Total_Revenue","mean"),
        Avg_Profit     = ("Net_Profit","mean"),
        Avg_Margin_Pct = ("Profit_Margin_Pct","mean"),
        Farmer_Count   = ("Farmer_ID","count"),
    ).round(2).reset_index()


def year_over_year(df: pd.DataFrame) -> pd.DataFrame:
    yoy = df.groupby(["Year","Crop"]).agg(
        Total_Revenue = ("Total_Revenue","sum"),
        Total_Profit  = ("Net_Profit","sum"),
        Avg_Margin    = ("Profit_Margin_Pct","mean"),
    ).round(2).reset_index()

    yoy_pivot = yoy.pivot_table(
        index="Crop", columns="Year",
        values="Avg_Margin", aggfunc="mean"
    ).round(2)

    return yoy_pivot


def best_season_per_crop(df: pd.DataFrame) -> pd.DataFrame:
    """Identify which season yields highest profit for each crop."""
    sc = seasonal_crop_performance(df)
    return sc.loc[sc.groupby("Crop")["Avg_Profit"].idxmax()][
        ["Crop","Season","Avg_Profit","Avg_Margin_Pct"]
    ].reset_index(drop=True)
