"""
=============================================================
 Airbnb Open Data — Step 8: Room Type Analysis
 File   : 01_Python_Analysis/08_room_type_analysis/room_type_analysis.py
 Author : Pratik Patil
 Purpose: Room type market share, pricing, reviews,
          availability comparison across all room types
=============================================================
"""

import pandas as pd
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
COLORS = ['#FF5A5F', '#00A699', '#FC642D', '#484848']

print("=" * 60)
print(" ROOM TYPE ANALYSIS")
print("=" * 60)

df = pd.read_csv(DATA_FILE)
room_types = df['room_type'].unique()
print(f"Room types found: {list(room_types)}")

# ── 1. Room Type Overview Dashboard ─────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# a) Market share
rt_count = df['room_type'].value_counts()
axes[0, 0].pie(rt_count.values, labels=rt_count.index, autopct='%1.1f%%',
               colors=COLORS[:len(rt_count)], startangle=140,
               textprops={'fontsize': 11}, pctdistance=0.85)
axes[0, 0].set_title('Market Share by Room Type', fontsize=13, fontweight='bold')

# b) Average price
rt_price = df.groupby('room_type')['price'].mean().sort_values(ascending=False)
bars = axes[0, 1].bar(rt_price.index, rt_price.values, color=COLORS[:len(rt_price)], alpha=0.9, edgecolor='white')
for bar, val in zip(bars, rt_price.values):
    axes[0, 1].text(bar.get_x() + bar.get_width()/2, val + 3, f'${val:.0f}',
                    ha='center', va='bottom', fontsize=10, fontweight='bold')
axes[0, 1].set_title('Average Price by Room Type', fontsize=13, fontweight='bold')
axes[0, 1].set_ylabel('Price (USD)', fontsize=11)
plt.setp(axes[0, 1].get_xticklabels(), rotation=20, ha='right')

# c) Avg availability
rt_avail = df.groupby('room_type')['availability_365'].mean().sort_values(ascending=False)
axes[1, 0].bar(rt_avail.index, rt_avail.values, color=COLORS[:len(rt_avail)], alpha=0.85, edgecolor='white')
for i, val in enumerate(rt_avail.values):
    axes[1, 0].text(i, val + 1, f'{val:.0f}d', ha='center', va='bottom', fontsize=9, fontweight='bold')
axes[1, 0].set_title('Average Availability by Room Type', fontsize=13, fontweight='bold')
axes[1, 0].set_ylabel('Avg Days Available / Year', fontsize=11)
plt.setp(axes[1, 0].get_xticklabels(), rotation=20, ha='right')

# d) Avg rating
rt_rating = df.groupby('room_type')['review_rating'].mean().sort_values(ascending=False)
axes[1, 1].bar(rt_rating.index, rt_rating.values, color=COLORS[:len(rt_rating)], alpha=0.85, edgecolor='white')
for i, val in enumerate(rt_rating.values):
    axes[1, 1].text(i, val + 0.05, f'{val:.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
axes[1, 1].set_title('Average Review Rating by Room Type', fontsize=13, fontweight='bold')
axes[1, 1].set_ylabel('Avg Rating (1–5)', fontsize=11)
axes[1, 1].set_ylim(0, 5.5)
plt.setp(axes[1, 1].get_xticklabels(), rotation=20, ha='right')

plt.suptitle('Room Type — Comprehensive Overview', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'room_type_01_overview.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: room_type_01_overview.png")

# ── 2. Price Box Plot by Room Type ──────────────────────────
fig, ax = plt.subplots(figsize=(12, 7))
df_plot = df[df['price'] <= 1500]
rt_order = df.groupby('room_type')['price'].median().sort_values(ascending=False).index.tolist()
sns.boxplot(data=df_plot, x='room_type', y='price', order=rt_order,
            palette=COLORS[:len(rt_order)], ax=ax, width=0.5)
ax.set_title('Price Distribution by Room Type (Box Plot)', fontsize=14, fontweight='bold')
ax.set_xlabel('Room Type', fontsize=11)
ax.set_ylabel('Nightly Price (USD)', fontsize=11)
plt.xticks(rotation=15, ha='right')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'room_type_02_price_boxplot.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: room_type_02_price_boxplot.png")

# ── 3. Room Type by Borough Stacked Bar ─────────────────────
fig, ax = plt.subplots(figsize=(14, 7))
pivot = df.groupby(['borough', 'room_type']).size().unstack(fill_value=0)
pivot.plot(kind='bar', ax=ax, color=COLORS[:len(pivot.columns)], alpha=0.9, edgecolor='white', width=0.7)
ax.set_title('Room Type Distribution per Borough', fontsize=14, fontweight='bold')
ax.set_xlabel('Borough', fontsize=11)
ax.set_ylabel('Listing Count', fontsize=11)
ax.legend(title='Room Type', bbox_to_anchor=(1, 1))
plt.xticks(rotation=30, ha='right')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'room_type_03_by_borough.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: room_type_03_by_borough.png")

# ── Print Summary Table ──────────────────────────────────────
print("\nRoom Type Summary:")
rt_summary = df.groupby('room_type').agg(
    count=('id', 'count'),
    avg_price=('price', 'mean'),
    median_price=('price', 'median'),
    avg_rating=('review_rating', 'mean'),
    avg_availability=('availability_365', 'mean'),
    avg_reviews=('num_reviews', 'mean')
).round(2)
print(rt_summary.to_string())
rt_summary.to_csv(os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'room_type_summary.csv'))

print("\n" + "=" * 60)
print(" ROOM TYPE ANALYSIS COMPLETE — 3 charts saved!")
print("=" * 60)
