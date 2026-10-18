"""
=============================================================
 Airbnb Open Data — Step 4: Neighbourhood Analysis
 File   : 01_Python_Analysis/04_neighbourhood_analysis/neighbourhood_analysis.py
 Author : Pratik Patil
 Purpose: Borough & neighbourhood deep-dive: listing counts,
          avg price, review scores, availability heatmaps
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
PALETTE = 'Set2'

print("=" * 60)
print(" NEIGHBOURHOOD ANALYSIS")
print("=" * 60)

df = pd.read_csv(DATA_FILE)

# ── 1. Listings per Borough ──────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
bor_count = df['borough'].value_counts()
colors = sns.color_palette(PALETTE, len(bor_count))
axes[0].bar(bor_count.index, bor_count.values, color=colors, alpha=0.9, edgecolor='white')
for i, (name, val) in enumerate(zip(bor_count.index, bor_count.values)):
    axes[0].text(i, val + 200, f'{val:,}', ha='center', va='bottom', fontsize=9, fontweight='bold')
axes[0].set_title('Number of Listings per Borough', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Borough', fontsize=11)
axes[0].set_ylabel('Listing Count', fontsize=11)

# Pie chart
axes[1].pie(bor_count.values, labels=bor_count.index, autopct='%1.1f%%',
            colors=colors, startangle=140, textprops={'fontsize': 11})
axes[1].set_title('Listing Share by Borough (%)', fontsize=13, fontweight='bold')
plt.suptitle('Borough Listing Distribution', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'neighbourhood_01_borough_listings.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: neighbourhood_01_borough_listings.png")

# ── 2. Top 20 Neighbourhoods by Listing Count ───────────────
fig, ax = plt.subplots(figsize=(14, 8))
top_n = df['neighbourhood'].value_counts().head(20)
colors_n = sns.color_palette('husl', 20)
ax.barh(top_n.index[::-1], top_n.values[::-1], color=colors_n[::-1], alpha=0.9)
for i, val in enumerate(top_n.values[::-1]):
    ax.text(val + 50, i, f'{val:,}', va='center', fontsize=8)
ax.set_title('Top 20 Neighbourhoods by Number of Listings', fontsize=14, fontweight='bold')
ax.set_xlabel('Listing Count', fontsize=11)
ax.set_ylabel('Neighbourhood', fontsize=10)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'neighbourhood_02_top20_listings.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: neighbourhood_02_top20_listings.png")

# ── 3. Avg Price per Borough — Room Type Heatmap ────────────
fig, ax = plt.subplots(figsize=(13, 6))
pivot = df.pivot_table(values='price', index='borough', columns='room_type', aggfunc='mean').round(0)
sns.heatmap(pivot, annot=True, fmt='.0f', cmap='YlOrRd', linewidths=0.5,
            ax=ax, cbar_kws={'label': 'Avg Price (USD)'})
ax.set_title('Average Price Heatmap: Borough × Room Type', fontsize=14, fontweight='bold')
ax.set_xlabel('Room Type', fontsize=11)
ax.set_ylabel('Borough', fontsize=11)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'neighbourhood_03_price_heatmap.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: neighbourhood_03_price_heatmap.png")

# ── 4. Top 15 Most Expensive Neighbourhoods ─────────────────
fig, ax = plt.subplots(figsize=(14, 7))
nh_price = (df.groupby('neighbourhood')['price']
              .agg(['mean', 'count'])
              .query('count >= 20')
              .sort_values('mean', ascending=False)
              .head(15))
colors_e = sns.color_palette('Reds_r', 15)
ax.bar(nh_price.index, nh_price['mean'], color=colors_e, alpha=0.9, edgecolor='white')
for i, (idx, row) in enumerate(nh_price.iterrows()):
    ax.text(i, row['mean'] + 5, f"${row['mean']:.0f}", ha='center', va='bottom', fontsize=8, fontweight='bold')
ax.set_title('Top 15 Most Expensive Neighbourhoods (min 20 listings)', fontsize=13, fontweight='bold')
ax.set_xlabel('Neighbourhood', fontsize=10)
ax.set_ylabel('Average Price (USD)', fontsize=11)
plt.xticks(rotation=40, ha='right', fontsize=8)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'neighbourhood_04_expensive_neighbourhoods.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: neighbourhood_04_expensive_neighbourhoods.png")

# ── 5. Geo Scatter (Lat/Long coloured by Price) ─────────────
fig, ax = plt.subplots(figsize=(12, 10))
sample = df[df['price'] <= 1500].dropna(subset=['lat', 'long']).sample(min(10000, len(df)), random_state=42)
sc = ax.scatter(sample['long'], sample['lat'],
                c=sample['price'], cmap='hot_r', alpha=0.35, s=3)
cbar = plt.colorbar(sc, ax=ax, shrink=0.7)
cbar.set_label('Nightly Price (USD)', fontsize=10)
ax.set_title('Airbnb Listings Geo Map (NYC) — Colour = Price', fontsize=14, fontweight='bold')
ax.set_xlabel('Longitude', fontsize=10)
ax.set_ylabel('Latitude', fontsize=10)
ax.set_facecolor('#1a1a2e')
fig.patch.set_facecolor('#1a1a2e')
ax.tick_params(colors='white')
ax.title.set_color('white')
ax.xaxis.label.set_color('white')
ax.yaxis.label.set_color('white')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'neighbourhood_05_geo_map.png'), dpi=150, bbox_inches='tight',
            facecolor=fig.get_facecolor())
plt.close()
print("Saved: neighbourhood_05_geo_map.png")

# ── Print Summary ────────────────────────────────────────────
print(f"\nBorough Stats:")
bor_summary = df.groupby('borough').agg(
    listings=('id', 'count'),
    avg_price=('price', 'mean'),
    avg_rating=('review_rating', 'mean'),
    avg_availability=('availability_365', 'mean')
).round(2)
print(bor_summary.to_string())
bor_summary.to_csv(os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'borough_summary.csv'))

print("\n" + "=" * 60)
print(" NEIGHBOURHOOD ANALYSIS COMPLETE — 5 charts saved!")
print("=" * 60)
