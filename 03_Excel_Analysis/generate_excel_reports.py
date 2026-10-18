"""
=============================================================
 Airbnb Open Data — Step 10: Excel Reports Generation
 File   : 03_Excel_Analysis/generate_excel_reports.py
 Author : Pratik Patil
 Purpose: Generate 3 comprehensive, beautifully formatted Excel
          workbooks using openpyxl:
          1. 01_pivot_tables/pivot_analysis.xlsx
          2. 02_dashboard/excel_dashboard.xlsx
          3. 03_formatted_report/formatted_report.xlsx
=============================================================
"""

import os
import pandas as pd
import numpy as np
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.chart import BarChart, Reference, Series, PieChart
from openpyxl.formatting.rule import ColorScaleRule, DataBarRule

# ── Paths ────────────────────────────────────────────────────
BASE_DIR   = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA_FILE  = os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'cleaned_data.csv')
EXCEL_DIR  = os.path.join(BASE_DIR, '03_Excel_Analysis')
PIVOT_FILE = os.path.join(EXCEL_DIR, '01_pivot_tables', 'pivot_analysis.xlsx')
DASH_FILE  = os.path.join(EXCEL_DIR, '02_dashboard', 'excel_dashboard.xlsx')
REP_FILE   = os.path.join(EXCEL_DIR, '03_formatted_report', 'formatted_report.xlsx')

os.makedirs(os.path.join(EXCEL_DIR, '01_pivot_tables'), exist_ok=True)
os.makedirs(os.path.join(EXCEL_DIR, '02_dashboard'), exist_ok=True)
os.makedirs(os.path.join(EXCEL_DIR, '03_formatted_report'), exist_ok=True)

print("=" * 60)
print(" GENERATING EXCEL ANALYSIS WORKBOOKS")
print("=" * 60)

# Load cleaned data
print("\n[1] Loading cleaned dataset ...")
df = pd.read_csv(DATA_FILE)
print(f"    Loaded {len(df):,} records")

# ── Styling Constants ────────────────────────────────────────
FONT_NAME      = 'Segoe UI'
HEADER_FILL    = PatternFill(start_color='1F4E79', end_color='1F4E79', fill_type='solid') # Deep Navy
HEADER_FONT    = Font(name=FONT_NAME, size=11, bold=True, color='FFFFFF')
TITLE_FONT     = Font(name=FONT_NAME, size=14, bold=True, color='1F4E79')
SUBTITLE_FONT  = Font(name=FONT_NAME, size=10, italic=True, color='595959')
BOLD_FONT      = Font(name=FONT_NAME, size=10, bold=True)
REG_FONT       = Font(name=FONT_NAME, size=10)
TOTAL_FILL     = PatternFill(start_color='D9E1F2', end_color='D9E1F2', fill_type='solid') # Soft blue
ZEBRA_FILL     = PatternFill(start_color='F9FBFD', end_color='F9FBFD', fill_type='solid')

THIN_BORDER    = Border(
    left=Side(style='thin', color='D9D9D9'),
    right=Side(style='thin', color='D9D9D9'),
    top=Side(style='thin', color='D9D9D9'),
    bottom=Side(style='thin', color='D9D9D9')
)
TOTAL_BORDER   = Border(
    top=Side(style='thin', color='1F4E79'),
    bottom=Side(style='double', color='1F4E79')
)

def auto_fit_columns(ws, min_width=12, padding=3):
    """Auto-adjust column widths based on content."""
    for col in ws.columns:
        max_len = 0
        col_letter = get_column_letter(col[0].column)
        for cell in col:
            val_str = str(cell.value or '')
            if cell.number_format and '%' in cell.number_format:
                val_str += '%'
            max_len = max(max_len, len(val_str))
        ws.column_dimensions[col_letter].width = max(max_len + padding, min_width)


# =============================================================
# WORKBOOK 1: PIVOT TABLES & MULTI-DIMENSIONAL ANALYSIS
# =============================================================
print("\n[2] Creating Workbook 1: pivot_analysis.xlsx ...")
wb1 = Workbook()

# --- Sheet 1: Borough Summary ---
ws1 = wb1.active
ws1.title = "Borough_Summary"
ws1.views.sheetView[0].showGridLines = True

ws1.cell(row=1, column=1, value="AIRBNB NYC — BOROUGH SUMMARY & KPI PIVOT").font = TITLE_FONT
ws1.cell(row=2, column=1, value="Aggregated performance metrics across NYC Boroughs").font = SUBTITLE_FONT

bor_df = df.groupby('borough').agg(
    listings=('id', 'count'),
    avg_price=('price', 'mean'),
    median_price=('price', 'median'),
    avg_service_fee=('service_fee', 'mean'),
    avg_rating=('review_rating', 'mean'),
    avg_avail=('availability_365', 'mean'),
    instant_pct=('instant_bookable', lambda x: (x == 'Yes').mean())
).reset_index().sort_values('listings', ascending=False)
bor_df['share_pct'] = bor_df['listings'] / bor_df['listings'].sum()

headers1 = ['Borough', 'Listing Count', 'Market Share %', 'Avg Price ($)', 'Median Price ($)', 
            'Avg Service Fee ($)', 'Avg Rating (1-5)', 'Avg Avail (Days)', 'Instant Book %']

row_idx = 4
for c_idx, h in enumerate(headers1, 1):
    cell = ws1.cell(row=row_idx, column=c_idx, value=h)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
ws1.row_dimensions[row_idx].height = 28

for _, r in bor_df.iterrows():
    row_idx += 1
    ws1.cell(row=row_idx, column=1, value=r['borough']).font = BOLD_FONT
    ws1.cell(row=row_idx, column=2, value=int(r['listings'])).number_format = '#,##0'
    ws1.cell(row=row_idx, column=3, value=r['share_pct']).number_format = '0.0%'
    ws1.cell(row=row_idx, column=4, value=r['avg_price']).number_format = '$#,##0.00'
    ws1.cell(row=row_idx, column=5, value=r['median_price']).number_format = '$#,##0.00'
    ws1.cell(row=row_idx, column=6, value=r['avg_service_fee']).number_format = '$#,##0.00'
    ws1.cell(row=row_idx, column=7, value=r['avg_rating']).number_format = '0.00'
    ws1.cell(row=row_idx, column=8, value=r['avg_avail']).number_format = '0.0'
    ws1.cell(row=row_idx, column=9, value=r['instant_pct']).number_format = '0.0%'
    
    for c in range(1, 10):
        cell = ws1.cell(row=row_idx, column=c)
        cell.border = THIN_BORDER
        if row_idx % 2 == 0:
            cell.fill = ZEBRA_FILL
        if c > 1:
            cell.alignment = Alignment(horizontal='right')

# Total row
row_idx += 1
ws1.cell(row=row_idx, column=1, value="Total / Overall").font = BOLD_FONT
ws1.cell(row=row_idx, column=2, value=len(df)).number_format = '#,##0'
ws1.cell(row=row_idx, column=3, value=1.0).number_format = '0.0%'
ws1.cell(row=row_idx, column=4, value=df['price'].mean()).number_format = '$#,##0.00'
ws1.cell(row=row_idx, column=5, value=df['price'].median()).number_format = '$#,##0.00'
ws1.cell(row=row_idx, column=6, value=df['service_fee'].mean()).number_format = '$#,##0.00'
ws1.cell(row=row_idx, column=7, value=df['review_rating'].mean()).number_format = '0.00'
ws1.cell(row=row_idx, column=8, value=df['availability_365'].mean()).number_format = '0.0'
ws1.cell(row=row_idx, column=9, value=(df['instant_bookable'] == 'Yes').mean()).number_format = '0.0%'

for c in range(1, 10):
    cell = ws1.cell(row=row_idx, column=c)
    cell.font = BOLD_FONT
    cell.fill = TOTAL_FILL
    cell.border = TOTAL_BORDER
    if c > 1:
        cell.alignment = Alignment(horizontal='right')

auto_fit_columns(ws1)

# --- Sheet 2: Room Type Stats ---
ws2 = wb1.create_sheet(title="Room_Type_Stats")
ws2.views.sheetView[0].showGridLines = True
ws2.cell(row=1, column=1, value="AIRBNB NYC — ROOM TYPE PERFORMANCE").font = TITLE_FONT
ws2.cell(row=2, column=1, value="Key volume and pricing metrics by room category").font = SUBTITLE_FONT

rt_df = df.groupby('room_type').agg(
    listings=('id', 'count'),
    avg_price=('price', 'mean'),
    min_price=('price', 'min'),
    max_price=('price', 'max'),
    avg_rating=('review_rating', 'mean'),
    avg_avail=('availability_365', 'mean'),
    median_nights=('minimum_nights', 'median'),
    avg_reviews=('num_reviews', 'mean')
).reset_index().sort_values('listings', ascending=False)
rt_df['share_pct'] = rt_df['listings'] / rt_df['listings'].sum()

headers2 = ['Room Type', 'Listing Count', 'Share %', 'Avg Price ($)', 'Min Price ($)', 
            'Max Price ($)', 'Avg Rating', 'Avg Avail (Days)', 'Median Min Nights', 'Avg Reviews']

row_idx = 4
for c_idx, h in enumerate(headers2, 1):
    cell = ws2.cell(row=row_idx, column=c_idx, value=h)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
ws2.row_dimensions[row_idx].height = 28

for _, r in rt_df.iterrows():
    row_idx += 1
    ws2.cell(row=row_idx, column=1, value=r['room_type']).font = BOLD_FONT
    ws2.cell(row=row_idx, column=2, value=int(r['listings'])).number_format = '#,##0'
    ws2.cell(row=row_idx, column=3, value=r['share_pct']).number_format = '0.0%'
    ws2.cell(row=row_idx, column=4, value=r['avg_price']).number_format = '$#,##0.00'
    ws2.cell(row=row_idx, column=5, value=r['min_price']).number_format = '$#,##0.00'
    ws2.cell(row=row_idx, column=6, value=r['max_price']).number_format = '$#,##0.00'
    ws2.cell(row=row_idx, column=7, value=r['avg_rating']).number_format = '0.00'
    ws2.cell(row=row_idx, column=8, value=r['avg_avail']).number_format = '0.0'
    ws2.cell(row=row_idx, column=9, value=r['median_nights']).number_format = '0'
    ws2.cell(row=row_idx, column=10, value=r['avg_reviews']).number_format = '0.0'
    
    for c in range(1, 11):
        cell = ws2.cell(row=row_idx, column=c)
        cell.border = THIN_BORDER
        if row_idx % 2 == 0:
            cell.fill = ZEBRA_FILL
        if c > 1:
            cell.alignment = Alignment(horizontal='right')

auto_fit_columns(ws2)

# --- Sheet 3: Borough x Room Type Cross-Tab Matrix ---
ws3 = wb1.create_sheet(title="Borough_x_RoomType")
ws3.views.sheetView[0].showGridLines = True
ws3.cell(row=1, column=1, value="AVERAGE PRICE MATRIX: BOROUGH × ROOM TYPE").font = TITLE_FONT
ws3.cell(row=2, column=1, value="2D Pivot table showing average nightly rate ($) by borough and room type").font = SUBTITLE_FONT

pt_price = df.pivot_table(index='borough', columns='room_type', values='price', aggfunc='mean').round(2)
pt_count = df.pivot_table(index='borough', columns='room_type', values='id', aggfunc='count', fill_value=0)

headers3 = ['Borough'] + list(pt_price.columns) + ['Grand Total']
row_idx = 4
for c_idx, h in enumerate(headers3, 1):
    cell = ws3.cell(row=row_idx, column=c_idx, value=h)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(horizontal='center', vertical='center')

for b_idx, (borough, row) in enumerate(pt_price.iterrows()):
    row_idx += 1
    ws3.cell(row=row_idx, column=1, value=borough).font = BOLD_FONT
    for c_idx, col_name in enumerate(pt_price.columns, 2):
        val = row[col_name]
        cell = ws3.cell(row=row_idx, column=c_idx, value=val if not pd.isna(val) else 0)
        cell.number_format = '$#,##0.00'
        cell.alignment = Alignment(horizontal='right')
        cell.border = THIN_BORDER
    # Overall borough avg
    bor_avg = df[df['borough'] == borough]['price'].mean()
    gt_cell = ws3.cell(row=row_idx, column=len(headers3), value=bor_avg)
    gt_cell.number_format = '$#,##0.00'
    gt_cell.font = BOLD_FONT
    gt_cell.alignment = Alignment(horizontal='right')
    gt_cell.border = THIN_BORDER

# Column Grand Total
row_idx += 1
ws3.cell(row=row_idx, column=1, value="Grand Total").font = BOLD_FONT
for c_idx, col_name in enumerate(pt_price.columns, 2):
    c_avg = df[df['room_type'] == col_name]['price'].mean()
    cell = ws3.cell(row=row_idx, column=c_idx, value=c_avg)
    cell.number_format = '$#,##0.00'
    cell.font = BOLD_FONT
    cell.fill = TOTAL_FILL
    cell.border = TOTAL_BORDER
    cell.alignment = Alignment(horizontal='right')

gt_all = ws3.cell(row=row_idx, column=len(headers3), value=df['price'].mean())
gt_all.number_format = '$#,##0.00'
gt_all.font = BOLD_FONT
gt_all.fill = TOTAL_FILL
gt_all.border = TOTAL_BORDER
gt_all.alignment = Alignment(horizontal='right')

auto_fit_columns(ws3)

# --- Sheet 4: Price Tiers ---
ws4 = wb1.create_sheet(title="Price_Tiers")
ws4.views.sheetView[0].showGridLines = True
ws4.cell(row=1, column=1, value="AIRBNB NYC — PRICE TIER SEGMENTATION").font = TITLE_FONT
ws4.cell(row=2, column=1, value="Listings segmented across 5 price categories").font = SUBTITLE_FONT

tier_df = df.groupby('price_category', observed=False).agg(
    listings=('id', 'count'),
    avg_price=('price', 'mean'),
    min_price=('price', 'min'),
    max_price=('price', 'max'),
    avg_rating=('review_rating', 'mean'),
    avg_avail=('availability_365', 'mean'),
    instant_pct=('instant_bookable', lambda x: (x == 'Yes').mean())
).reset_index()
tier_df['share_pct'] = tier_df['listings'] / tier_df['listings'].sum()

headers4 = ['Price Tier', 'Listing Count', 'Share %', 'Avg Price ($)', 'Price Range ($)', 
            'Avg Rating', 'Avg Avail (Days)', 'Instant Book %']
row_idx = 4
for c_idx, h in enumerate(headers4, 1):
    cell = ws4.cell(row=row_idx, column=c_idx, value=h)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(horizontal='center', vertical='center')

for _, r in tier_df.iterrows():
    row_idx += 1
    ws4.cell(row=row_idx, column=1, value=str(r['price_category'])).font = BOLD_FONT
    ws4.cell(row=row_idx, column=2, value=int(r['listings'])).number_format = '#,##0'
    ws4.cell(row=row_idx, column=3, value=r['share_pct']).number_format = '0.0%'
    ws4.cell(row=row_idx, column=4, value=r['avg_price']).number_format = '$#,##0.00'
    ws4.cell(row=row_idx, column=5, value=f"${r['min_price']:,.0f} - ${r['max_price']:,.0f}").alignment = Alignment(horizontal='center')
    ws4.cell(row=row_idx, column=6, value=r['avg_rating']).number_format = '0.00'
    ws4.cell(row=row_idx, column=7, value=r['avg_avail']).number_format = '0.0'
    ws4.cell(row=row_idx, column=8, value=r['instant_pct']).number_format = '0.0%'
    
    for c in range(1, 9):
        cell = ws4.cell(row=row_idx, column=c)
        cell.border = THIN_BORDER
        if row_idx % 2 == 0:
            cell.fill = ZEBRA_FILL
        if c in [2, 3, 4, 6, 7, 8]:
            cell.alignment = Alignment(horizontal='right')

auto_fit_columns(ws4)

wb1.save(PIVOT_FILE)
print(f"    Saved: {PIVOT_FILE}")


# =============================================================
# WORKBOOK 2: EXECUTIVE DASHBOARD WITH NATIVE CHARTS
# =============================================================
print("\n[3] Creating Workbook 2: excel_dashboard.xlsx ...")
wb2 = Workbook()

# --- Sheet 1: Dashboard Data Source ---
ws_ddata = wb2.active
ws_ddata.title = "Dashboard_Data"
ws_ddata.views.sheetView[0].showGridLines = True

ws_ddata.cell(row=1, column=1, value="Borough").font = HEADER_FONT
ws_ddata.cell(row=1, column=2, value="Listings").font = HEADER_FONT
ws_ddata.cell(row=1, column=3, value="Avg_Price").font = HEADER_FONT

for i, r in bor_df.iterrows():
    ws_ddata.cell(row=i+2, column=1, value=r['borough'])
    ws_ddata.cell(row=i+2, column=2, value=int(r['listings']))
    ws_ddata.cell(row=i+2, column=3, value=round(r['avg_price'], 2))

# Room type block on same data sheet
rt_start_row = len(bor_df) + 4
ws_ddata.cell(row=rt_start_row, column=1, value="Room_Type").font = HEADER_FONT
ws_ddata.cell(row=rt_start_row, column=2, value="Listings").font = HEADER_FONT
ws_ddata.cell(row=rt_start_row, column=3, value="Avg_Price").font = HEADER_FONT

for i, r in rt_df.iterrows():
    ws_ddata.cell(row=rt_start_row + i + 1, column=1, value=r['room_type'])
    ws_ddata.cell(row=rt_start_row + i + 1, column=2, value=int(r['listings']))
    ws_ddata.cell(row=rt_start_row + i + 1, column=3, value=round(r['avg_price'], 2))

# --- Sheet 2: Executive Dashboard ---
ws_dash = wb2.create_sheet(title="Executive_Dashboard", index=0)
ws_dash.views.sheetView[0].showGridLines = True

# Title Banner
ws_dash.merge_cells("A1:J2")
title_cell = ws_dash.cell(row=1, column=1, value="🏠 AIRBNB NYC MARKET PERFORMANCE DASHBOARD")
title_cell.font = Font(name=FONT_NAME, size=16, bold=True, color='FFFFFF')
title_cell.fill = PatternFill(start_color='1F4E79', end_color='1F4E79', fill_type='solid')
title_cell.alignment = Alignment(horizontal='center', vertical='center')

# KPI Cards Setup (Row 4 to 6)
kpis = [
    ("TOTAL LISTINGS", f"{len(df):,}", "Active NYC records", "B4:C5"),
    ("AVG NIGHTLY PRICE", f"${df['price'].mean():.2f}", "Across all room types", "D4:E5"),
    ("AVG RATING", f"{df['review_rating'].mean():.2f} / 5.0", "Customer review rating", "F4:G5"),
    ("AVG AVAILABILITY", f"{df['availability_365'].mean():.1f} Days", "Annual availability", "H4:I5"),
    ("INSTANT BOOKABLE", f"{(df['instant_bookable']=='Yes').mean()*100:.1f}%", "Direct booking share", "J4:K5")
]

KPI_CARD_FILL = PatternFill(start_color='F2F4F8', end_color='F2F4F8', fill_type='solid')
KPI_BORDER    = Border(
    left=Side(style='medium', color='1F4E79'),
    right=Side(style='thin', color='B0C4DE'),
    top=Side(style='thin', color='B0C4DE'),
    bottom=Side(style='thin', color='B0C4DE')
)

for label, val, sub, rng in kpis:
    start_col, start_row = rng.split(':')[0][0], int(rng.split(':')[0][1:])
    c_num = ord(start_col) - ord('A') + 1
    
    # Header label
    lbl_cell = ws_dash.cell(row=start_row, column=c_num, value=label)
    lbl_cell.font = Font(name=FONT_NAME, size=9, bold=True, color='595959')
    
    # Metric value
    val_cell = ws_dash.cell(row=start_row + 1, column=c_num, value=val)
    val_cell.font = Font(name=FONT_NAME, size=14, bold=True, color='1F4E79')
    
    # Subtitle
    sub_cell = ws_dash.cell(row=start_row + 2, column=c_num, value=sub)
    sub_cell.font = Font(name=FONT_NAME, size=8, italic=True, color='7F7F7F')

# Mini Summary Table on Dashboard (Row 8 to 15)
ws_dash.cell(row=8, column=1, value="Borough Performance Breakdown").font = Font(name=FONT_NAME, size=12, bold=True, color='1F4E79')
dash_headers = ['Borough', 'Listings', 'Share', 'Avg Price', 'Avg Rating', 'Avg Avail']
for c_idx, h in enumerate(dash_headers, 1):
    cell = ws_dash.cell(row=9, column=c_idx, value=h)
    cell.fill = HEADER_FILL
    cell.font = Font(name=FONT_NAME, size=10, bold=True, color='FFFFFF')
    cell.alignment = Alignment(horizontal='center')

d_row = 10
for _, r in bor_df.iterrows():
    ws_dash.cell(row=d_row, column=1, value=r['borough']).font = BOLD_FONT
    ws_dash.cell(row=d_row, column=2, value=int(r['listings'])).number_format = '#,##0'
    ws_dash.cell(row=d_row, column=3, value=r['share_pct']).number_format = '0.0%'
    ws_dash.cell(row=d_row, column=4, value=r['avg_price']).number_format = '$#,##0.00'
    ws_dash.cell(row=d_row, column=5, value=r['avg_rating']).number_format = '0.00'
    ws_dash.cell(row=d_row, column=6, value=r['avg_avail']).number_format = '0.0'
    for c in range(1, 7):
        ws_dash.cell(row=d_row, column=c).border = THIN_BORDER
        if d_row % 2 == 0:
            ws_dash.cell(row=d_row, column=c).fill = ZEBRA_FILL
    d_row += 1

# Add Native Excel Bar Chart: Listings by Borough
chart1 = BarChart()
chart1.type = "col"
chart1.style = 10
chart1.title = "Total Listings by Borough"
chart1.y_axis.title = "Number of Listings"
chart1.x_axis.title = "Borough"
chart1.width = 16
chart1.height = 10

data1 = Reference(ws_ddata, min_col=2, min_row=1, max_row=len(bor_df)+1)
cats1 = Reference(ws_ddata, min_col=1, min_row=2, max_row=len(bor_df)+1)
chart1.add_data(data1, titles_from_data=True)
chart1.set_categories(cats1)
chart1.legend = None
ws_dash.add_chart(chart1, "A17")

# Add Native Excel Bar Chart: Avg Price by Room Type
chart2 = BarChart()
chart2.type = "bar"
chart2.style = 11
chart2.title = "Average Price by Room Type ($)"
chart2.x_axis.title = "Nightly Price (USD)"
chart2.y_axis.title = "Room Type"
chart2.width = 16
chart2.height = 10

rt_data_start = rt_start_row
data2 = Reference(ws_ddata, min_col=3, min_row=rt_data_start, max_row=rt_data_start+len(rt_df))
cats2 = Reference(ws_ddata, min_col=1, min_row=rt_data_start+1, max_row=rt_data_start+len(rt_df))
chart2.add_data(data2, titles_from_data=True)
chart2.set_categories(cats2)
chart2.legend = None
ws_dash.add_chart(chart2, "I17")

auto_fit_columns(ws_dash)
wb2.save(DASH_FILE)
print(f"    Saved: {DASH_FILE}")


# =============================================================
# WORKBOOK 3: FORMATTED EXECUTIVE REPORT & BENCHMARKS
# =============================================================
print("\n[4] Creating Workbook 3: formatted_report.xlsx ...")
wb3 = Workbook()

# --- Sheet 1: Top 50 Premium Listings ---
ws_top = wb3.active
ws_top.title = "Top_50_Listings"
ws_top.views.sheetView[0].showGridLines = True

ws_top.cell(row=1, column=1, value="AIRBNB NYC — TOP 50 HIGHEST RATED LISTINGS").font = TITLE_FONT
ws_top.cell(row=2, column=1, value="Listings filtered by perfect 5.0 rating and highest review volume").font = SUBTITLE_FONT

top50 = (df[df['review_rating'] == 5.0]
         .sort_values(by=['num_reviews', 'price'], ascending=[False, True])
         .head(50)
         [['id', 'listing_name', 'borough', 'neighbourhood', 'room_type', 
           'price', 'service_fee', 'num_reviews', 'review_rating', 'availability_365', 'host_verified']])

headers_top = ['Listing ID', 'Listing Name', 'Borough', 'Neighbourhood', 'Room Type',
               'Nightly Price', 'Service Fee', 'Total Reviews', 'Rating', 'Availability (Days)', 'Host Verified']

row_idx = 4
for c_idx, h in enumerate(headers_top, 1):
    cell = ws_top.cell(row=row_idx, column=c_idx, value=h)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(horizontal='center', vertical='center')

for _, r in top50.iterrows():
    row_idx += 1
    ws_top.cell(row=row_idx, column=1, value=int(r['id'])).alignment = Alignment(horizontal='center')
    ws_top.cell(row=row_idx, column=2, value=str(r['listing_name']))
    ws_top.cell(row=row_idx, column=3, value=r['borough'])
    ws_top.cell(row=row_idx, column=4, value=r['neighbourhood'])
    ws_top.cell(row=row_idx, column=5, value=r['room_type'])
    ws_top.cell(row=row_idx, column=6, value=r['price']).number_format = '$#,##0.00'
    ws_top.cell(row=row_idx, column=7, value=r['service_fee']).number_format = '$#,##0.00'
    ws_top.cell(row=row_idx, column=8, value=int(r['num_reviews'])).number_format = '#,##0'
    ws_top.cell(row=row_idx, column=9, value=r['review_rating']).number_format = '0.0'
    ws_top.cell(row=row_idx, column=10, value=int(r['availability_365'])).number_format = '#,##0'
    ws_top.cell(row=row_idx, column=11, value=str(r['host_verified']).capitalize()).alignment = Alignment(horizontal='center')
    
    for c in range(1, 12):
        cell = ws_top.cell(row=row_idx, column=c)
        cell.font = REG_FONT
        cell.border = THIN_BORDER
        if row_idx % 2 == 0:
            cell.fill = ZEBRA_FILL

# Add Conditional Formatting DataBars on Availability column (J5:J54)
ws_top.conditional_formatting.add("J5:J54", DataBarRule(start_type='num', start_value=0, end_type='num', end_value=365,
                                                         color="638EC6", showValue="None", minLength=None, maxLength=None))
auto_fit_columns(ws_top)

# --- Sheet 2: Neighbourhood Benchmark & Value Score ---
ws_nb = wb3.create_sheet(title="Neighbourhood_Benchmark")
ws_nb.views.sheetView[0].showGridLines = True
ws_nb.cell(row=1, column=1, value="AIRBNB NYC — NEIGHBOURHOOD BENCHMARK & VALUE SCORE").font = TITLE_FONT
ws_nb.cell(row=2, column=1, value="Value Index = (Avg Rating / Avg Price) * 100 — Ranked by best value for guests").font = SUBTITLE_FONT

nb_stats = (df.groupby(['borough', 'neighbourhood'])
              .agg(
                  listings=('id', 'count'),
                  avg_price=('price', 'mean'),
                  avg_rating=('review_rating', 'mean'),
                  avg_reviews=('num_reviews', 'mean'),
                  avg_avail=('availability_365', 'mean')
              )
              .reset_index())
nb_stats = nb_stats[nb_stats['listings'] >= 15].copy()
nb_stats['value_score'] = (nb_stats['avg_rating'] / nb_stats['avg_price']) * 100
nb_stats = nb_stats.sort_values('value_score', ascending=False)

headers_nb = ['Borough', 'Neighbourhood', 'Listings', 'Avg Price ($)', 'Avg Rating', 
              'Avg Reviews', 'Avg Avail (Days)', 'Value Score']

row_idx = 4
for c_idx, h in enumerate(headers_nb, 1):
    cell = ws_nb.cell(row=row_idx, column=c_idx, value=h)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(horizontal='center', vertical='center')

for _, r in nb_stats.iterrows():
    row_idx += 1
    ws_nb.cell(row=row_idx, column=1, value=r['borough'])
    ws_nb.cell(row=row_idx, column=2, value=r['neighbourhood'])
    ws_nb.cell(row=row_idx, column=3, value=int(r['listings'])).number_format = '#,##0'
    ws_nb.cell(row=row_idx, column=4, value=r['avg_price']).number_format = '$#,##0.00'
    ws_nb.cell(row=row_idx, column=5, value=r['avg_rating']).number_format = '0.00'
    ws_nb.cell(row=row_idx, column=6, value=r['avg_reviews']).number_format = '0.0'
    ws_nb.cell(row=row_idx, column=7, value=r['avg_avail']).number_format = '0.0'
    ws_nb.cell(row=row_idx, column=8, value=r['value_score']).number_format = '0.000'
    
    for c in range(1, 9):
        cell = ws_nb.cell(row=row_idx, column=c)
        cell.font = REG_FONT
        cell.border = THIN_BORDER
        if row_idx % 2 == 0:
            cell.fill = ZEBRA_FILL
        if c in [3, 4, 5, 6, 7, 8]:
            cell.alignment = Alignment(horizontal='right')

# Color scale rule on Value Score (Green = High value, Red = Low value)
last_nb_row = row_idx
ws_nb.conditional_formatting.add(
    f"H5:H{last_nb_row}",
    ColorScaleRule(start_type='min', start_color='F8696B',
                   mid_type='percentile', mid_value=50, mid_color='FFEB84',
                   end_type='max', end_color='63BE7B')
)
auto_fit_columns(ws_nb)

# --- Sheet 3: Host Leaderboard ---
ws_host = wb3.create_sheet(title="Host_Leaderboard")
ws_host.views.sheetView[0].showGridLines = True
ws_host.cell(row=1, column=1, value="AIRBNB NYC — TOP 50 HOST LEADERBOARD").font = TITLE_FONT
ws_host.cell(row=2, column=1, value="Ranked by total listings under management").font = SUBTITLE_FONT

host_lead = (df.groupby(['host_id', 'host_name', 'host_verified'])
               .agg(
                   listings=('id', 'count'),
                   avg_price=('price', 'mean'),
                   avg_rating=('review_rating', 'mean'),
                   total_reviews=('num_reviews', 'sum')
               )
               .reset_index()
               .sort_values('listings', ascending=False)
               .head(50))

headers_hl = ['Rank', 'Host ID', 'Host Name', 'Verification Status', 'Total Listings', 
              'Avg Price ($)', 'Avg Rating', 'Total Reviews Accrued']

row_idx = 4
for c_idx, h in enumerate(headers_hl, 1):
    cell = ws_host.cell(row=row_idx, column=c_idx, value=h)
    cell.fill = HEADER_FILL
    cell.font = HEADER_FONT
    cell.alignment = Alignment(horizontal='center', vertical='center')

for rank, (_, r) in enumerate(host_lead.iterrows(), 1):
    row_idx += 1
    ws_host.cell(row=row_idx, column=1, value=rank).alignment = Alignment(horizontal='center')
    ws_host.cell(row=row_idx, column=2, value=int(r['host_id'])).alignment = Alignment(horizontal='center')
    ws_host.cell(row=row_idx, column=3, value=str(r['host_name']))
    ws_host.cell(row=row_idx, column=4, value=str(r['host_verified']).capitalize()).alignment = Alignment(horizontal='center')
    ws_host.cell(row=row_idx, column=5, value=int(r['listings'])).number_format = '#,##0'
    ws_host.cell(row=row_idx, column=6, value=r['avg_price']).number_format = '$#,##0.00'
    ws_host.cell(row=row_idx, column=7, value=r['avg_rating']).number_format = '0.00'
    ws_host.cell(row=row_idx, column=8, value=int(r['total_reviews'])).number_format = '#,##0'
    
    for c in range(1, 9):
        cell = ws_host.cell(row=row_idx, column=c)
        cell.font = REG_FONT
        cell.border = THIN_BORDER
        if row_idx % 2 == 0:
            cell.fill = ZEBRA_FILL
        if c in [5, 6, 7, 8]:
            cell.alignment = Alignment(horizontal='right')

auto_fit_columns(ws_host)
wb3.save(REP_FILE)
print(f"    Saved: {REP_FILE}")

print("\n" + "=" * 60)
print(" EXCEL ANALYSIS WORKBOOKS GENERATED SUCCESSFULLY!")
print("=" * 60)
