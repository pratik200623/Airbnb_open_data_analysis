"""
=============================================================
 Airbnb Open Data — Step 11: Power BI Data & Model Exporter
 File   : 04_PowerBI_Analysis/export_powerbi_data.py
 Author : Pratik Patil
 Purpose: Export clean, star-schema structured tables for Power BI:
          1. airbnb_powerbi_data.csv (Fact Table)
          2. dim_borough.csv (Dimension Borough)
          3. dim_room_type.csv (Dimension Room Type)
          4. dim_date.csv (Dimension Calendar)
          5. dim_price_tier.csv (Dimension Price Tiers)
=============================================================
"""

import os
import pandas as pd
import numpy as np

BASE_DIR   = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA_FILE  = os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'cleaned_data.csv')
PBI_DIR    = os.path.join(BASE_DIR, '04_PowerBI_Analysis')
FACT_FILE  = os.path.join(PBI_DIR, 'airbnb_powerbi_data.csv')

print("=" * 60)
print(" EXPORTING POWER BI STAR SCHEMA DATASETS")
print("=" * 60)

# Load cleaned dataset
print("\n[1] Reading cleaned dataset ...")
df = pd.read_csv(DATA_FILE)
print(f"    Loaded: {len(df):,} rows × {len(df.columns)} columns")

# ── 1. Fact Table: airbnb_powerbi_data.csv ────────────────────
print("\n[2] Creating Fact Table: airbnb_powerbi_data.csv ...")
fact_cols = [
    'id', 'listing_name', 'host_id', 'host_name', 'host_verified',
    'borough', 'neighbourhood', 'lat', 'long', 'room_type',
    'construction_year', 'price', 'service_fee', 'total_cost',
    'minimum_nights', 'num_reviews', 'last_review', 'reviews_per_month',
    'review_rating', 'host_listings_count', 'availability_365',
    'instant_bookable', 'cancellation_policy', 'price_category',
    'availability_category', 'is_multi_listing_host', 'review_year', 'review_month'
]
df_fact = df[fact_cols].copy()
df_fact.to_csv(FACT_FILE, index=False)
print(f"    Saved Fact Table: {FACT_FILE} ({len(df_fact):,} rows)")

# ── 2. Dimension Table: dim_borough.csv ────────────────────────
print("\n[3] Creating Dimension Table: dim_borough.csv ...")
dim_borough = df.groupby('borough').agg(
    listing_count=('id', 'count'),
    centre_lat=('lat', 'mean'),
    centre_long=('long', 'mean'),
    avg_borough_price=('price', 'mean')
).reset_index()
dim_borough['avg_borough_price'] = dim_borough['avg_borough_price'].round(2)
dim_borough['centre_lat'] = dim_borough['centre_lat'].round(5)
dim_borough['centre_long'] = dim_borough['centre_long'].round(5)
borough_file = os.path.join(PBI_DIR, 'dim_borough.csv')
dim_borough.to_csv(borough_file, index=False)
print(f"    Saved: {borough_file}")

# ── 3. Dimension Table: dim_room_type.csv ──────────────────────
print("\n[4] Creating Dimension Table: dim_room_type.csv ...")
dim_room_type = pd.DataFrame({
    'room_type': ['Entire home/apt', 'Private room', 'Shared room', 'Hotel room'],
    'room_category': ['Entire Property', 'Private Unit', 'Shared Unit', 'Commercial Hospitality'],
    'typical_capacity': ['2-6 Guests', '1-2 Guests', '1 Guest', '1-4 Guests'],
    'privacy_level': ['Full', 'High', 'Low', 'Full']
})
room_file = os.path.join(PBI_DIR, 'dim_room_type.csv')
dim_room_type.to_csv(room_file, index=False)
print(f"    Saved: {room_file}")

# ── 4. Dimension Table: dim_price_tier.csv ─────────────────────
print("\n[5] Creating Dimension Table: dim_price_tier.csv ...")
dim_price_tier = pd.DataFrame({
    'price_category': ['Budget', 'Economy', 'Standard', 'Premium', 'Luxury'],
    'tier_order': [1, 2, 3, 4, 5],
    'min_price': [0, 51, 101, 201, 501],
    'max_price': [50, 100, 200, 500, 10000],
    'tier_description': [
        'Ultra-budget options under $50/night',
        'Affordable accommodation $51-$100/night',
        'Mid-tier standard lodging $101-$200/night',
        'Upscale properties $201-$500/night',
        'High-end luxury suites above $500/night'
    ]
})
tier_file = os.path.join(PBI_DIR, 'dim_price_tier.csv')
dim_price_tier.to_csv(tier_file, index=False)
print(f"    Saved: {tier_file}")

# ── 5. Dimension Table: dim_date.csv (Calendar) ───────────────
print("\n[6] Creating Dimension Table: dim_date.csv ...")
dates = pd.date_range(start='2010-01-01', end='2024-12-31', freq='D')
dim_date = pd.DataFrame({'date': dates})
dim_date['date_key'] = dim_date['date'].dt.strftime('%Y%m%d').astype(int)
dim_date['year'] = dim_date['date'].dt.year
dim_date['quarter'] = 'Q' + dim_date['date'].dt.quarter.astype(str)
dim_date['year_quarter'] = dim_date['year'].astype(str) + '-' + dim_date['quarter']
dim_date['month'] = dim_date['date'].dt.month
dim_date['month_name'] = dim_date['date'].dt.strftime('%B')
dim_date['month_short'] = dim_date['date'].dt.strftime('%b')
dim_date['year_month'] = dim_date['date'].dt.strftime('%Y-%m')
dim_date['day_of_month'] = dim_date['date'].dt.day
dim_date['day_of_week'] = dim_date['date'].dt.dayofweek + 1
dim_date['day_name'] = dim_date['date'].dt.strftime('%A')
dim_date['is_weekend'] = dim_date['day_of_week'].isin([6, 7]).map({True: 'Weekend', False: 'Weekday'})

date_file = os.path.join(PBI_DIR, 'dim_date.csv')
dim_date.to_csv(date_file, index=False)
print(f"    Saved Calendar Table: {date_file} ({len(dim_date):,} dates)")

print("\n" + "=" * 60)
print(" POWER BI DATA EXPORT COMPLETE — ALL STAR SCHEMA FILES READY!")
print("=" * 60)
