"""
=============================================================
 Airbnb Open Data — Step 1: Data Cleaning
 File   : 01_Python_Analysis/01_data_cleaning/data_cleaning.py
 Author : Pratik Patil
 Dataset: Airbnb_Open_Data.xlsx (102,599 rows × 26 columns)
 Purpose: Load raw data, clean all columns, standardize values,
          fix anomalies, engineer derived features, export CSV
=============================================================
"""

import pandas as pd
import numpy as np
import os
import sys

# ── Paths ────────────────────────────────────────────────────
BASE_DIR    = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
RAW_FILE    = os.path.join(BASE_DIR, '..', 'Airbnb_Open_Data.xlsx')
OUTPUT_DIR  = os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs')
OUTPUT_CSV  = os.path.join(OUTPUT_DIR, 'cleaned_data.csv')
os.makedirs(OUTPUT_DIR, exist_ok=True)

print("=" * 60)
print(" AIRBNB DATA CLEANING (RIGOROUS & CROSS-VERIFIED)")
print("=" * 60)

# ── 1. Load Raw Data ─────────────────────────────────────────
print("\n[1] Loading raw data ...")
if not os.path.exists(RAW_FILE):
    # Fallback to local EXCEL folder
    ALT_FILE = os.path.join(BASE_DIR, 'Airbnb_Open_Data.xlsx')
    if os.path.exists(ALT_FILE):
        RAW_FILE = ALT_FILE
    else:
        raise FileNotFoundError(f"Cannot find Airbnb_Open_Data.xlsx at {RAW_FILE} or {ALT_FILE}")

print(f"    Source file   : {RAW_FILE}")
df = pd.read_excel(RAW_FILE)
print(f"    Shape loaded  : {df.shape[0]:,} rows × {df.shape[1]} columns")

# ── 2. Rename Columns (snake_case) ───────────────────────────
print("\n[2] Renaming columns to snake_case ...")
df.columns = [c.strip().lower().replace(' ', '_') for c in df.columns]
df.rename(columns={
    'name'                          : 'listing_name',
    'host_id'                       : 'host_id',
    'host_identity_verified'        : 'host_verified',
    'host_name'                     : 'host_name',
    'neighbourhood_group'           : 'borough',
    'neighbourhood'                 : 'neighbourhood',
    'construction_year'             : 'construction_year',
    'room_type'                     : 'room_type',
    'minimum_nights'                : 'minimum_nights',
    'number_of_reviews'             : 'num_reviews',
    'last_review'                   : 'last_review',
    'reviews_per_month'             : 'reviews_per_month',
    'review_rate_number'            : 'review_rating',
    'calculated_host_listings_count': 'host_listings_count',
    'availability_365'              : 'availability_365',
    'instant_bookable'              : 'instant_bookable',
    'cancellation_policy'           : 'cancellation_policy',
    'house_rules'                   : 'house_rules',
    'country_code'                  : 'country_code',
    'service_fee'                   : 'service_fee',
}, inplace=True)
print(f"    Columns now   : {list(df.columns)}")

# ── 3. Clean Price & Service Fee ─────────────────────────────
print("\n[3] Cleaning price & service_fee columns ...")
def clean_currency(series):
    return (series.astype(str)
                  .str.replace(r'[\$,\s]', '', regex=True)
                  .replace('nan', np.nan)
                  .pipe(pd.to_numeric, errors='coerce'))

df['price']       = clean_currency(df['price'])
df['service_fee'] = clean_currency(df['service_fee'])

# ── 4. Remove Outliers (price > $10,000 or price <= 0) ───────
print("\n[4] Removing price outliers & invalid rows ...")
before = len(df)
df = df[(df['price'] > 0) & (df['price'] <= 10000)].copy()
print(f"    Rows before   : {before:,}")
print(f"    Rows after    : {len(df):,}  (removed {before - len(df):,} invalid price rows)")

# ── 5. Standardize Categorical Typos & Missing Boroughs ──────
print("\n[5] Standardizing categorical data & fixing typos ...")
# Standardize borough typos ('brookln' -> 'Brooklyn', 'manhatan' -> 'Manhattan')
borough_mapping = {
    'brookln': 'Brooklyn',
    'manhatan': 'Manhattan',
    'bronx': 'Bronx',
    'queens': 'Queens',
    'staten island': 'Staten Island'
}
df['borough'] = df['borough'].astype(str).str.strip()
df['borough'] = df['borough'].replace(borough_mapping)
df['borough'] = df['borough'].replace({'nan': 'Unknown', 'None': 'Unknown'})

# Infer borough for 'Unknown' if neighbourhood is known
neighbourhood_to_borough = (
    df[df['borough'] != 'Unknown']
    .groupby('neighbourhood')['borough']
    .agg(lambda x: x.mode()[0] if not x.empty else 'Unknown')
    .to_dict()
)
df.loc[df['borough'] == 'Unknown', 'borough'] = df.loc[df['borough'] == 'Unknown', 'neighbourhood'].map(neighbourhood_to_borough).fillna('Unknown')

print(f"    Boroughs after cleaning: {df['borough'].value_counts().to_dict()}")

# ── 6. Clean Availability & Minimum Nights Anomalies ─────────
print("\n[6] Cleaning numerical anomalies (availability & minimum nights) ...")
# availability_365: clip between 0 and 365
df['availability_365'] = df['availability_365'].fillna(0).clip(lower=0, upper=365).astype(int)

# minimum_nights: take absolute value, clip lower=1, upper=365
df['minimum_nights'] = df['minimum_nights'].fillna(1).abs().clip(lower=1, upper=365).astype(int)

# service_fee: fill missing with 20% of price
df['service_fee'] = df['service_fee'].fillna((df['price'] * 0.20).round(0))
df['total_cost']  = (df['price'] + df['service_fee']).round(2)

print(f"    Availability range: {df['availability_365'].min()} – {df['availability_365'].max()} days")
print(f"    Minimum nights range: {df['minimum_nights'].min()} – {df['minimum_nights'].max()} nights")
print(f"    Service fee nulls remaining: {df['service_fee'].isnull().sum()}")

# ── 7. Parse Dates & Impute Remaining Nulls ──────────────────
print("\n[7] Parsing dates and imputing missing values ...")
df['last_review'] = pd.to_datetime(df['last_review'], errors='coerce')

df['listing_name']       = df['listing_name'].fillna('Unnamed Listing')
df['host_name']          = df['host_name'].fillna('Unknown Host')
df['host_verified']      = df['host_verified'].fillna('unconfirmed').str.strip().str.lower()
df['host_verified']      = df['host_verified'].replace({'nan': 'unconfirmed', '': 'unconfirmed'})
df['neighbourhood']      = df['neighbourhood'].fillna('Unknown')
df['cancellation_policy']= df['cancellation_policy'].fillna('flexible').str.strip().str.lower()
df['house_rules']        = df['house_rules'].fillna('No rules specified')
df['license']            = df['license'].fillna('Not provided')
df['country']            = df['country'].fillna('United States')
df['country_code']       = df['country_code'].fillna('US')

# Median imputation for reviews and construction year
df['reviews_per_month']  = df['reviews_per_month'].fillna(0)
df['num_reviews']        = df['num_reviews'].fillna(0).astype(int)
df['construction_year']  = df['construction_year'].fillna(df['construction_year'].median()).astype(int)
df['review_rating']      = df['review_rating'].fillna(df['review_rating'].median()).round(1)
df['host_listings_count']= df['host_listings_count'].fillna(1).astype(int)

# Instant bookable standardization
df['instant_bookable']   = df['instant_bookable'].map({True: 'Yes', False: 'No', 'TRUE': 'Yes', 'FALSE': 'No', 'True': 'Yes', 'False': 'No'}).fillna('No')

# Geo imputation: fill missing lat/long with median of borough
for bor in df['borough'].unique():
    mask = df['borough'] == bor
    med_lat = df.loc[mask, 'lat'].median()
    med_lon = df.loc[mask, 'long'].median()
    df.loc[mask & df['lat'].isnull(), 'lat'] = med_lat
    df.loc[mask & df['long'].isnull(), 'long'] = med_lon

# ── 8. Remove Duplicates ─────────────────────────────────────
print("\n[8] Removing duplicate rows ...")
before_dup = len(df)
df.drop_duplicates(subset=['id'], keep='first', inplace=True)
print(f"    Removed duplicates: {before_dup - len(df):,}")

# Fix IDs to clean integer
df['id']      = df['id'].astype('Int64')
df['host_id'] = df['host_id'].astype('Int64')

# ── 9. Add Derived Columns ───────────────────────────────────
print("\n[9] Adding derived features ...")
df['price_category'] = pd.cut(
    df['price'],
    bins=[0, 50, 100, 200, 500, 10000],
    labels=['Budget', 'Economy', 'Standard', 'Premium', 'Luxury'],
    include_lowest=True
)

df['availability_category'] = pd.cut(
    df['availability_365'],
    bins=[-1, 90, 180, 270, 365],
    labels=['Rare', 'Occasional', 'Frequent', 'Always'],
    include_lowest=True
)

df['is_multi_listing_host'] = (df['host_listings_count'] > 1).map({True: 'Yes', False: 'No'})
df['review_year']          = df['last_review'].dt.year.fillna(0).astype(int)
df['review_month']         = df['last_review'].dt.month.fillna(0).astype(int)

# ── 10. Export ───────────────────────────────────────────────
print(f"\n[10] Exporting cleaned data ...")
df.to_csv(OUTPUT_CSV, index=False)
print(f"     Saved to : {OUTPUT_CSV}")
print(f"     Final shape: {df.shape[0]:,} rows × {df.shape[1]} columns")

# Verification check
print("\n[Verification Check]:")
print(f"  Null counts across all columns: {df.isnull().sum().to_dict()}")
print(f"  Borough value counts:\n{df['borough'].value_counts()}")
print(f"  Price range: ${df['price'].min():,.0f} - ${df['price'].max():,.0f}")
print(f"  Availability range: {df['availability_365'].min()} - {df['availability_365'].max()} days")

print("\n" + "=" * 60)
print(" DATA CLEANING COMPLETE & VERIFIED!")
print("=" * 60)
