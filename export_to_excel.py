"""
export_to_excel.py
Author: Mousumi Paul
Exports farm analysis to a formatted multi-sheet Excel workbook
"""

import pandas as pd
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import (Font, PatternFill, Alignment, Border, Side,
                              numbers)
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, LineChart, Reference
from openpyxl.chart.series import DataPoint
import os

# ── Color palette ────────────────────────────────────────────────────────────
GREEN_DARK  = "1F6B2E"
GREEN_LIGHT = "D9EAD3"
YELLOW      = "FFF2CC"
BLUE_HEADER = "1F4E79"
BLUE_LIGHT  = "D6E4F0"
WHITE       = "FFFFFF"
GRAY_LIGHT  = "F2F2F2"

def border(style="thin"):
    s = Side(style=style)
    return Border(left=s, right=s, top=s, bottom=s)

def header_font(size=11, bold=True, color=WHITE):
    return Font(name="Arial", size=size, bold=bold, color=color)

def cell_font(size=10, bold=False, color="000000"):
    return Font(name="Arial", size=size, bold=bold, color=color)

def fill(hex_color):
    return PatternFill("solid", start_color=hex_color, fgColor=hex_color)

def set_col_widths(ws, widths: dict):
    for col, w in widths.items():
        ws.column_dimensions[col].width = w

# ── Load / generate data ─────────────────────────────────────────────────────
def load_data():
    path = "data/raw/farmer_survey_data.csv"
    if not os.path.exists(path):
        os.system("python scripts/generate_sample_data.py")
    return pd.read_csv(path)

def build_summary(df):
    return df.groupby("Crop").agg(
        Farmers         = ("Farmer_ID", "count"),
        Avg_Area_Acres  = ("Area_Acres", "mean"),
        Total_Revenue   = ("Total_Revenue", "sum"),
        Total_Cost      = ("Total_Cost", "sum"),
        Net_Profit      = ("Net_Profit", "sum"),
        Avg_Margin_Pct  = ("Profit_Margin_Pct", "mean"),
        Avg_Yield       = ("Yield_Quintals_Per_Acre", "mean"),
    ).reset_index().round(2)

def build_cost_breakdown(df):
    cost_cols = ["Seed_Cost_Per_Acre","Labor_Cost_Per_Acre","Irrigation_Cost_Per_Acre",
                 "Fertilizer_Cost_Per_Acre","Pesticide_Cost_Per_Acre",
                 "Machinery_Cost_Per_Acre","Misc_Cost_Per_Acre"]
    return df.groupby("Crop")[cost_cols].mean().reset_index().round(2)

def build_seasonal(df):
    return df.groupby(["Season","Crop"]).agg(
        Avg_Revenue = ("Total_Revenue","mean"),
        Avg_Profit  = ("Net_Profit","mean"),
        Avg_Margin  = ("Profit_Margin_Pct","mean"),
    ).reset_index().round(2)

def build_breakeven(df):
    grp = df.groupby("Crop").agg(
        Avg_Total_Cost   = ("Total_Cost_Per_Acre","mean"),
        Avg_Market_Price = ("Market_Price_Per_Quintal","mean"),
    ).reset_index()
    grp["Breakeven_Quintals_Per_Acre"] = (grp["Avg_Total_Cost"] / grp["Avg_Market_Price"]).round(2)
    grp["Avg_Actual_Yield"] = df.groupby("Crop")["Yield_Quintals_Per_Acre"].mean().values.round(2)
    grp["Safety_Margin_Quintals"] = (grp["Avg_Actual_Yield"] - grp["Breakeven_Quintals_Per_Acre"]).round(2)
    return grp.round(2)

# ── Sheet writers ─────────────────────────────────────────────────────────────
def write_cover(wb, author="Mousumi Paul"):
    ws = wb.create_sheet("Cover", 0)
    ws.sheet_view.showGridLines = False
    ws.column_dimensions["A"].width = 5
    ws.column_dimensions["B"].width = 60

    ws.row_dimensions[3].height = 40
    ws.merge_cells("B3:H3")
    c = ws["B3"]
    c.value = "🌾 Farm Revenue & Cost Analysis Report"
    c.font = Font(name="Arial", size=22, bold=True, color=GREEN_DARK)
    c.alignment = Alignment(horizontal="center", vertical="center")

    info = [
        ("Author",  author),
        ("Date",    "2024"),
        ("Purpose", "Profitability analysis across crop types"),
        ("Sheets",  "Cover | Summary | Cost Breakdown | Seasonal Trends | Break-Even | Raw Data"),
    ]
    for i, (k, v) in enumerate(info, start=5):
        ws.row_dimensions[i].height = 22
        ws[f"B{i}"] = k
        ws[f"B{i}"].font = Font(name="Arial", size=11, bold=True, color=BLUE_HEADER)
        ws[f"C{i}"] = v
        ws[f"C{i}"].font = Font(name="Arial", size=11)

def write_sheet(wb, title, df, sheet_name, header_bg=BLUE_HEADER, row_alt=BLUE_LIGHT):
    ws = wb.create_sheet(sheet_name)
    ws.sheet_view.showGridLines = False

    # Title row
    ws.merge_cells(f"A1:{get_column_letter(len(df.columns))}1")
    ws["A1"].value = title
    ws["A1"].font = Font(name="Arial", size=13, bold=True, color=WHITE)
    ws["A1"].fill = fill(GREEN_DARK)
    ws["A1"].alignment = Alignment(horizontal="center", vertical="center")
    ws.row_dimensions[1].height = 28

    # Headers
    for c_idx, col in enumerate(df.columns, 1):
        cell = ws.cell(row=2, column=c_idx, value=col.replace("_", " "))
        cell.font = header_font()
        cell.fill = fill(header_bg)
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = border()

    # Data rows
    for r_idx, row in enumerate(df.itertuples(index=False), start=3):
        bg = row_alt if r_idx % 2 == 0 else WHITE
        for c_idx, val in enumerate(row, 1):
            cell = ws.cell(row=r_idx, column=c_idx, value=val)
            cell.font = cell_font()
            cell.fill = fill(bg)
            cell.border = border()
            cell.alignment = Alignment(horizontal="center")

    # Auto column widths
    for c_idx, col in enumerate(df.columns, 1):
        max_len = max(len(str(col)), df[col].astype(str).str.len().max())
        ws.column_dimensions[get_column_letter(c_idx)].width = min(max_len + 4, 30)

    return ws

def add_bar_chart(ws, title, data_row_start, data_row_end, cat_col, val_col,
                  anchor, sheet_title):
    chart = BarChart()
    chart.type = "col"
    chart.title = title
    chart.style = 10
    chart.y_axis.title = "Value"
    chart.x_axis.title = "Crop"
    chart.width = 18
    chart.height = 12

    data = Reference(ws, min_col=val_col, min_row=data_row_start, max_row=data_row_end)
    cats = Reference(ws, min_col=cat_col, min_row=data_row_start+1, max_row=data_row_end)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    ws.add_chart(chart, anchor)

# ── Main ──────────────────────────────────────────────────────────────────────
def main():
    os.makedirs("data/processed", exist_ok=True)
    os.makedirs("reports", exist_ok=True)

    df = load_data()
    summary    = build_summary(df)
    cost_break = build_cost_breakdown(df)
    seasonal   = build_seasonal(df)
    breakeven  = build_breakeven(df)

    wb = Workbook()
    wb.remove(wb.active)  # remove default sheet

    write_cover(wb)

    # Summary sheet
    ws_sum = write_sheet(wb, "Crop Profitability Summary", summary,
                         "Profitability Summary", BLUE_HEADER, BLUE_LIGHT)
    add_bar_chart(ws_sum, "Net Profit by Crop",
                  2, 2 + len(summary), 1, 6, "K3", "Profitability Summary")

    # Cost Breakdown
    write_sheet(wb, "Cost Breakdown Per Acre by Crop", cost_break,
                "Cost Breakdown", GREEN_DARK, GREEN_LIGHT)

    # Seasonal Trends
    write_sheet(wb, "Seasonal Revenue & Profit Trends", seasonal,
                "Seasonal Trends", "7B2D8B", "F3E5F5")

    # Break-Even
    ws_be = write_sheet(wb, "Break-Even Analysis by Crop", breakeven,
                        "Break-Even Analysis", "B45309", YELLOW)

    # Raw Data
    write_sheet(wb, "Raw Farmer Survey Data", df.head(200),
                "Raw Data", "374151", GRAY_LIGHT)

    out = "reports/farm_revenue_report.xlsx"
    wb.save(out)
    print(f"✅ Excel report saved → {out}")

if __name__ == "__main__":
    main()
