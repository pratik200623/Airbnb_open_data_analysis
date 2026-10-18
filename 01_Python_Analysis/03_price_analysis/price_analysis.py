"""
=============================================================
 Airbnb Open Data — Step 3: Price Analysis
 File   : 01_Python_Analysis/03_price_analysis/price_analysis.py
 Author : Pratik Patil
 Purpose: Deep-dive into pricing: distribution, room type,
          borough, construction year, service fee analysis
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

BASE_DIR  = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATA_FILE = os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'cleaned_data.csv')
CHART_DIR = os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'charts')
sns.set_theme(style='whitegrid')
AIRBNB_RED  = '#FF5A5F'
AIRBNB_TEAL = '#00A699'
AIRBNB_DARK = '#484848'

print("=" * 60)
print(" PRICE ANALYSIS")
print("=" * 60)

df = pd.read_csv(DATA_FILE)
print(f"Loaded {len(df):,} rows")

# ── 1. Price Distribution ────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
# Histogram
axes[0].hist(df['price'].clip(upper=1000), bins=60, color=AIRBNB_RED, alpha=0.85, edgecolor='white')
axes[0].axvline(df['price'].mean(), color=AIRBNB_DARK, linestyle='--', lw=2, label=f"Mean: ${df['price'].mean():.0f}")
axes[0].axvline(df['price'].median(), color=AIRBNB_TEAL, linestyle='--', lw=2, label=f"Median: ${df['price'].median():.0f}")
axes[0].set_title('Price Distribution (capped at $1,000)', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Price (USD)', fontsize=11)
axes[0].set_ylabel('Count', fontsize=11)
axes[0].legend(fontsize=10)
# Box plot per price category
cat_order = ['Budget', 'Economy', 'Standard', 'Premium', 'Luxury']
cat_colors = ['#4CAF50', '#2196F3', '#FF9800', '#9C27B0', '#F44336']
df_cat = df[df['price_category'].notna()]
for i, cat in enumerate(cat_order):
    subset = df_cat[df_cat['price_category'] == cat]['price']
    axes[1].boxplot(subset.clip(upper=2000), positions=[i], widths=0.5,
                    patch_artist=True,
                    boxprops=dict(facecolor=cat_colors[i], alpha=0.7),
                    medianprops=dict(color='black', linewidth=2))
axes[1].set_xticks(range(len(cat_order)))
axes[1].set_xticklabels(cat_order, fontsize=10)
axes[1].set_title('Price Box Plots by Category', fontsize=13, fontweight='bold')
axes[1].set_ylabel('Price (USD)', fontsize=11)
plt.suptitle('Airbnb Price Analysis', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'price_01_distribution.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: price_01_distribution.png")

# ── 2. Price by Room Type ────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
room_stats = df.groupby('room_type')['price'].agg(['mean', 'median', 'count']).sort_values('mean', ascending=False)
x = range(len(room_stats))
axes[0].bar(x, room_stats['mean'], color=AIRBNB_RED, alpha=0.85, label='Mean')
axes[0].bar(x, room_stats['median'], color=AIRBNB_TEAL, alpha=0.85, label='Median', width=0.4)
axes[0].set_xticks(x)
axes[0].set_xticklabels(room_stats.index, rotation=20, ha='right', fontsize=9)
axes[0].set_title('Avg Price by Room Type', fontsize=13, fontweight='bold')
axes[0].set_ylabel('Price (USD)', fontsize=11)
axes[0].legend()
for i, (idx, row) in enumerate(room_stats.iterrows()):
    axes[0].text(i, row['mean'] + 5, f"${row['mean']:.0f}", ha='center', va='bottom', fontsize=9, fontweight='bold')
# Pie — share of listings per room type
axes[1].pie(room_stats['count'], labels=room_stats.index, autopct='%1.1f%%',
            colors=['#FF5A5F', '#00A699', '#FC642D', '#484848'], startangle=140,
            textprops={'fontsize': 10})
axes[1].set_title('Share of Listings by Room Type', fontsize=13, fontweight='bold')
plt.suptitle('Room Type Price & Share Analysis', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'price_02_room_type.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: price_02_room_type.png")

# ── 3. Price by Borough ──────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
bor_stats = df.groupby('borough')['price'].agg(['mean', 'median', 'count']).sort_values('mean', ascending=True)
colors_bor = sns.color_palette('Set2', len(bor_stats))
axes[0].barh(bor_stats.index, bor_stats['mean'], color=colors_bor, alpha=0.9)
for i, (idx, row) in enumerate(bor_stats.iterrows()):
    axes[0].text(row['mean'] + 3, i, f"${row['mean']:.0f}", va='center', fontsize=9)
axes[0].set_title('Average Price by Borough', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Average Price (USD)', fontsize=11)
# Violin plot
bor_order = df.groupby('borough')['price'].median().sort_values(ascending=False).index.tolist()
df_plot = df[df['price'] <= 1500]
sns.violinplot(data=df_plot, x='borough', y='price', order=bor_order,
               palette='Set2', ax=axes[1], inner='quartile')
axes[1].set_title('Price Distribution by Borough (Violin)', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Borough', fontsize=11)
axes[1].set_ylabel('Price (USD)', fontsize=11)
plt.xticks(rotation=20)
plt.suptitle('Borough Price Analysis', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'price_03_borough.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: price_03_borough.png")

# ── 4. Price vs Construction Year ───────────────────────────
fig, ax = plt.subplots(figsize=(14, 6))
yr_price = df.groupby('construction_year')['price'].agg(['mean', 'count']).reset_index()
yr_price = yr_price[yr_price['count'] >= 50]
ax.plot(yr_price['construction_year'], yr_price['mean'], color=AIRBNB_RED, lw=2.5, marker='o', markersize=5)
ax.fill_between(yr_price['construction_year'], yr_price['mean'], alpha=0.2, color=AIRBNB_RED)
ax.set_title('Average Listing Price by Construction Year', fontsize=14, fontweight='bold')
ax.set_xlabel('Construction Year', fontsize=11)
ax.set_ylabel('Average Price (USD)', fontsize=11)
ax.grid(axis='y', alpha=0.4)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'price_04_construction_year.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: price_04_construction_year.png")

# ── 5. Price vs Service Fee Scatter ─────────────────────────
fig, ax = plt.subplots(figsize=(10, 7))
sample = df.dropna(subset=['price', 'service_fee', 'review_rating']).query('price <= 2000')
if len(sample) > 5000:
    sample = sample.sample(5000, random_state=42)
scatter = ax.scatter(sample['price'], sample['service_fee'],
                     c=sample['review_rating'], cmap='RdYlGn',
                     alpha=0.5, s=20, edgecolors='none')
plt.colorbar(scatter, ax=ax, label='Review Rating')
ax.set_title('Price vs Service Fee (coloured by Review Rating)', fontsize=13, fontweight='bold')
ax.set_xlabel('Nightly Price (USD)', fontsize=11)
ax.set_ylabel('Service Fee (USD)', fontsize=11)
# Trend line
z = np.polyfit(sample['price'], sample['service_fee'], 1)
p = np.poly1d(z)
x_sorted = np.sort(sample['price'].values)
ax.plot(x_sorted, p(x_sorted), 'r--', lw=1.5, label='Trend Line')
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'price_05_vs_service_fee.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: price_05_vs_service_fee.png")

# ── Print Summary ────────────────────────────────────────────
print(f"\nPrice Summary:")
print(f"  Overall Mean   : ${df['price'].mean():.2f}")
print(f"  Overall Median : ${df['price'].median():.2f}")
print(f"  Std Dev        : ${df['price'].std():.2f}")
print(f"  Min            : ${df['price'].min():.2f}")
print(f"  Max            : ${df['price'].max():.2f}")
print(f"\nMost Expensive Borough: {df.groupby('borough')['price'].mean().idxmax()}")
print(f"Cheapest Borough      : {df.groupby('borough')['price'].mean().idxmin()}")

print("\n" + "=" * 60)
print(" PRICE ANALYSIS COMPLETE — 5 charts saved!")
print("=" * 60)
