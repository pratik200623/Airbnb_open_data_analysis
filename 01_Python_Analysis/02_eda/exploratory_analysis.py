"""
=============================================================
 Airbnb Open Data — Step 2: Exploratory Data Analysis (EDA)
 File   : 01_Python_Analysis/02_eda/exploratory_analysis.py
 Author : Pratik Patil
 Purpose: Statistical summaries, missing value heatmap,
          distribution plots for all key numeric columns
=============================================================
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use('Agg')
import seaborn as sns
import os
import warnings
warnings.filterwarnings('ignore')

# ── Paths ────────────────────────────────────────────────────
BASE_DIR   = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_FILE  = os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'cleaned_data.csv')
CHART_DIR  = os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'charts')
os.makedirs(CHART_DIR, exist_ok=True)

# ── Style ────────────────────────────────────────────────────
sns.set_theme(style='darkgrid', palette='husl')
COLORS = ['#FF5A5F', '#00A699', '#FC642D', '#484848', '#767676']

print("=" * 60)
print(" EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# ── Load ─────────────────────────────────────────────────────
print("\n[1] Loading cleaned data ...")
df = pd.read_csv(DATA_FILE, parse_dates=['last_review'])
print(f"    Shape: {df.shape[0]:,} rows × {df.shape[1]} columns")

# ── 2. Basic Stats ───────────────────────────────────────────
print("\n[2] Dataset Info:")
print(df.dtypes.to_string())
print("\n[3] Descriptive Statistics (numeric):")
desc = df.describe().round(2)
print(desc.to_string())
desc.to_csv(os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'descriptive_stats.csv'))

# ── 3. Missing Value Heatmap ─────────────────────────────────
print("\n[4] Plotting missing value heatmap ...")
fig, ax = plt.subplots(figsize=(14, 6))
missing_pct = (df.isnull().mean() * 100).sort_values(ascending=False)
missing_pct = missing_pct[missing_pct > 0]
if not missing_pct.empty:
    bars = ax.bar(missing_pct.index, missing_pct.values, color='#FF5A5F', alpha=0.8)
    for bar, val in zip(bars, missing_pct.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f'{val:.1f}%', ha='center', va='bottom', fontsize=9)
    ax.set_title('Missing Values by Column (%)', fontsize=14, fontweight='bold', pad=15)
    ax.set_xlabel('Column', fontsize=11)
    ax.set_ylabel('Missing %', fontsize=11)
    plt.xticks(rotation=45, ha='right')
else:
    ax.text(0.5, 0.5, 'No missing values!', ha='center', va='center',
            transform=ax.transAxes, fontsize=16, color='green')
    ax.set_title('Missing Values Heatmap', fontsize=14)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'eda_01_missing_values.png'), dpi=150, bbox_inches='tight')
plt.close()
print("    Saved: eda_01_missing_values.png")

# ── 4. Numeric Distributions ─────────────────────────────────
print("\n[5] Plotting numeric distributions ...")
num_cols = ['price', 'service_fee', 'minimum_nights', 'num_reviews',
            'reviews_per_month', 'review_rating', 'availability_365']
fig, axes = plt.subplots(3, 3, figsize=(16, 12))
axes = axes.flatten()
for i, col in enumerate(num_cols):
    if col in df.columns:
        data = df[col].dropna()
        axes[i].hist(data, bins=40, color=COLORS[i % len(COLORS)], alpha=0.8, edgecolor='white')
        axes[i].set_title(f'Distribution: {col}', fontsize=10, fontweight='bold')
        axes[i].set_xlabel(col, fontsize=9)
        axes[i].set_ylabel('Count', fontsize=9)
        axes[i].axvline(data.median(), color='black', linestyle='--', linewidth=1.2, label=f'Median: {data.median():.1f}')
        axes[i].legend(fontsize=8)
for j in range(len(num_cols), len(axes)):
    axes[j].set_visible(False)
plt.suptitle('Distributions of Key Numeric Features', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'eda_02_numeric_distributions.png'), dpi=150, bbox_inches='tight')
plt.close()
print("    Saved: eda_02_numeric_distributions.png")

# ── 5. Categorical Distributions ────────────────────────────
print("\n[6] Plotting categorical distributions ...")
cat_cols = ['borough', 'room_type', 'cancellation_policy', 'host_verified', 'instant_bookable']
fig, axes = plt.subplots(2, 3, figsize=(16, 9))
axes = axes.flatten()
for i, col in enumerate(cat_cols):
    if col in df.columns:
        vc = df[col].value_counts()
        axes[i].bar(vc.index, vc.values, color=COLORS[i % len(COLORS)], alpha=0.85)
        axes[i].set_title(f'{col}', fontsize=10, fontweight='bold')
        axes[i].set_xlabel(col, fontsize=9)
        axes[i].set_ylabel('Count', fontsize=9)
        for bar, val in zip(axes[i].patches, vc.values):
            axes[i].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
                         f'{val:,}', ha='center', va='bottom', fontsize=7)
        plt.setp(axes[i].get_xticklabels(), rotation=30, ha='right', fontsize=8)
for j in range(len(cat_cols), len(axes)):
    axes[j].set_visible(False)
plt.suptitle('Categorical Feature Distributions', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'eda_03_categorical_distributions.png'), dpi=150, bbox_inches='tight')
plt.close()
print("    Saved: eda_03_categorical_distributions.png")

# ── 6. Correlation Heatmap ───────────────────────────────────
print("\n[7] Plotting correlation heatmap ...")
corr_cols = ['price', 'service_fee', 'minimum_nights', 'num_reviews',
             'reviews_per_month', 'review_rating', 'availability_365',
             'host_listings_count', 'construction_year']
corr_df = df[corr_cols].dropna().corr().round(2)
fig, ax = plt.subplots(figsize=(11, 9))
mask = np.triu(np.ones_like(corr_df, dtype=bool))
sns.heatmap(corr_df, mask=mask, annot=True, fmt='.2f', cmap='RdYlGn',
            center=0, ax=ax, linewidths=0.5, square=True, cbar_kws={'shrink': 0.8})
ax.set_title('Correlation Heatmap — Numeric Features', fontsize=14, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'eda_04_correlation_heatmap.png'), dpi=150, bbox_inches='tight')
plt.close()
print("    Saved: eda_04_correlation_heatmap.png")

# ── 7. Summary Table ─────────────────────────────────────────
print("\n[8] Dataset Summary:")
summary = {
    'Total Listings'           : f"{len(df):,}",
    'Unique Hosts'             : f"{df['host_id'].nunique():,}",
    'Boroughs'                 : df['borough'].nunique(),
    'Neighbourhoods'           : df['neighbourhood'].nunique(),
    'Room Types'               : df['room_type'].nunique(),
    'Avg Price'                : f"${df['price'].mean():.2f}",
    'Median Price'             : f"${df['price'].median():.2f}",
    'Avg Availability (days)'  : f"{df['availability_365'].mean():.1f}",
    'Avg Review Rating'        : f"{df['review_rating'].mean():.2f}",
    'Instant Bookable %'       : f"{(df['instant_bookable']=='Yes').mean()*100:.1f}%",
}
for k, v in summary.items():
    print(f"    {k:<30}: {v}")

print("\n" + "=" * 60)
print(" EDA COMPLETE — 4 charts saved!")
print("=" * 60)
