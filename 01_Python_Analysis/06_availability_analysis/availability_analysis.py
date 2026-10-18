"""
=============================================================
 Airbnb Open Data — Step 6: Availability Analysis
 File   : 01_Python_Analysis/06_availability_analysis/availability_analysis.py
 Author : Pratik Patil
 Purpose: Analyse listing availability (365-day), booking
          patterns, minimum nights, instant bookable impact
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

print("=" * 60)
print(" AVAILABILITY ANALYSIS")
print("=" * 60)

df = pd.read_csv(DATA_FILE)

# ── 1. Availability Distribution ────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
axes[0].hist(df['availability_365'], bins=40, color='#00A699', alpha=0.85, edgecolor='white')
axes[0].axvline(df['availability_365'].mean(), color='red', linestyle='--', lw=2,
                label=f"Mean: {df['availability_365'].mean():.0f} days")
axes[0].set_title('Availability (365 days) Distribution', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Days Available per Year', fontsize=11)
axes[0].set_ylabel('Listings', fontsize=11)
axes[0].legend()

cat_order = ['Rare', 'Occasional', 'Frequent', 'Always']
av_cat = df['availability_category'].value_counts().reindex(cat_order).fillna(0)
colors_av = ['#FF5A5F', '#FC642D', '#00A699', '#484848']
axes[1].bar(av_cat.index, av_cat.values, color=colors_av, alpha=0.9, edgecolor='white')
for i, val in enumerate(av_cat.values):
    axes[1].text(i, val + 100, f'{val:,.0f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
axes[1].set_title('Listings by Availability Category', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Category', fontsize=11)
axes[1].set_ylabel('Count', fontsize=11)
plt.suptitle('Listing Availability Analysis', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'availability_01_distribution.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: availability_01_distribution.png")

# ── 2. Availability by Borough and Room Type ─────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
bor_avail = df.groupby('borough')['availability_365'].mean().sort_values(ascending=False)
colors_b = sns.color_palette('Set2', len(bor_avail))
axes[0].bar(bor_avail.index, bor_avail.values, color=colors_b, alpha=0.9)
for i, val in enumerate(bor_avail.values):
    axes[0].text(i, val + 1, f'{val:.0f}d', ha='center', va='bottom', fontsize=9)
axes[0].set_title('Avg Availability by Borough', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Borough', fontsize=11)
axes[0].set_ylabel('Avg Days Available / Year', fontsize=11)

rt_avail = df.groupby('room_type')['availability_365'].mean().sort_values(ascending=False)
colors_r = sns.color_palette('husl', len(rt_avail))
axes[1].barh(rt_avail.index, rt_avail.values, color=colors_r, alpha=0.9)
for i, val in enumerate(rt_avail.values):
    axes[1].text(val + 1, i, f'{val:.0f} days', va='center', fontsize=9)
axes[1].set_title('Avg Availability by Room Type', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Avg Days Available / Year', fontsize=11)
plt.suptitle('Availability by Segment', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'availability_02_by_segment.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: availability_02_by_segment.png")

# ── 3. Minimum Nights Analysis ───────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
min_nights = df['minimum_nights'].clip(upper=30)
axes[0].hist(min_nights, bins=30, color='#FC642D', alpha=0.85, edgecolor='white')
axes[0].axvline(min_nights.median(), color='black', linestyle='--', lw=2,
                label=f'Median: {min_nights.median():.0f} nights')
axes[0].set_title('Minimum Nights Distribution (capped at 30)', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Minimum Nights', fontsize=11)
axes[0].set_ylabel('Count', fontsize=11)
axes[0].legend()

mn_rt = df.groupby('room_type')['minimum_nights'].median().sort_values(ascending=True)
axes[1].barh(mn_rt.index, mn_rt.values, color=sns.color_palette('husl', len(mn_rt)), alpha=0.9)
for i, val in enumerate(mn_rt.values):
    axes[1].text(val + 0.1, i, f'{val:.0f}', va='center', fontsize=9)
axes[1].set_title('Median Minimum Nights by Room Type', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Median Minimum Nights', fontsize=11)
plt.suptitle('Minimum Stay Requirements', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'availability_03_minimum_nights.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: availability_03_minimum_nights.png")

# ── 4. Instant Bookable Impact ───────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(18, 6))
ib_price = df.groupby('instant_bookable')['price'].mean()
axes[0].bar(ib_price.index, ib_price.values, color=['#FF5A5F', '#00A699'], alpha=0.9, edgecolor='white')
for i, val in enumerate(ib_price.values):
    axes[0].text(i, val + 2, f'${val:.0f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
axes[0].set_title('Avg Price', fontsize=12, fontweight='bold')
axes[0].set_xlabel('Instant Bookable', fontsize=10)
axes[0].set_ylabel('USD', fontsize=10)

ib_avail = df.groupby('instant_bookable')['availability_365'].mean()
axes[1].bar(ib_avail.index, ib_avail.values, color=['#FF5A5F', '#00A699'], alpha=0.9, edgecolor='white')
for i, val in enumerate(ib_avail.values):
    axes[1].text(i, val + 1, f'{val:.0f}d', ha='center', va='bottom', fontsize=11, fontweight='bold')
axes[1].set_title('Avg Availability (Days)', fontsize=12, fontweight='bold')
axes[1].set_xlabel('Instant Bookable', fontsize=10)

ib_reviews = df.groupby('instant_bookable')['num_reviews'].mean()
axes[2].bar(ib_reviews.index, ib_reviews.values, color=['#FF5A5F', '#00A699'], alpha=0.9, edgecolor='white')
for i, val in enumerate(ib_reviews.values):
    axes[2].text(i, val + 0.5, f'{val:.0f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
axes[2].set_title('Avg Number of Reviews', fontsize=12, fontweight='bold')
axes[2].set_xlabel('Instant Bookable', fontsize=10)
plt.suptitle('Instant Bookable vs Non-Instant Bookable Comparison', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'availability_04_instant_bookable.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: availability_04_instant_bookable.png")

print(f"\nAvailability Summary:")
print(f"  Avg availability        : {df['availability_365'].mean():.1f} days/year")
print(f"  Median availability     : {df['availability_365'].median():.0f} days/year")
print(f"  Fully available (365d)  : {(df['availability_365']==365).sum():,} listings")
print(f"  Zero availability       : {(df['availability_365']==0).sum():,} listings")

print("\n" + "=" * 60)
print(" AVAILABILITY ANALYSIS COMPLETE — 4 charts saved!")
print("=" * 60)
