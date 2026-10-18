"""
=============================================================
 Airbnb Open Data — Step 7: Review Analysis
 File   : 01_Python_Analysis/07_review_analysis/review_analysis.py
 Author : Pratik Patil
 Purpose: Review count trends, rating distributions,
          reviews per month patterns, review vs price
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
print(" REVIEW ANALYSIS")
print("=" * 60)

df = pd.read_csv(DATA_FILE, parse_dates=['last_review'])

# ── 1. Review Rating Distribution ───────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
rating_vc = df['review_rating'].value_counts().sort_index()
colors_r = ['#FF5A5F' if v < 3 else '#FC642D' if v < 4 else '#00A699' for v in rating_vc.index]
axes[0].bar(rating_vc.index.astype(str), rating_vc.values, color=colors_r, alpha=0.9, edgecolor='white')
for i, val in enumerate(rating_vc.values):
    axes[0].text(i, val + 100, f'{val:,}', ha='center', va='bottom', fontsize=9)
axes[0].set_title('Review Rating Distribution', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Rating Score (1–5)', fontsize=11)
axes[0].set_ylabel('Number of Listings', fontsize=11)

# Avg rating by borough
bor_rating = df.groupby('borough')['review_rating'].mean().sort_values(ascending=False)
axes[1].bar(bor_rating.index, bor_rating.values, color=sns.color_palette('Set2', len(bor_rating)), alpha=0.9)
for i, val in enumerate(bor_rating.values):
    axes[1].text(i, val + 0.01, f'{val:.2f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
axes[1].set_title('Avg Review Rating by Borough', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Borough', fontsize=11)
axes[1].set_ylabel('Average Rating', fontsize=11)
axes[1].set_ylim(0, 5.5)
plt.suptitle('Review Ratings Analysis', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'review_01_rating_distribution.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: review_01_rating_distribution.png")

# ── 2. Number of Reviews Distribution ───────────────────────
fig, axes = plt.subplots(1, 2, figsize=(16, 6))
axes[0].hist(df['num_reviews'].clip(upper=200), bins=50, color='#484848', alpha=0.85, edgecolor='white')
axes[0].axvline(df['num_reviews'].median(), color='#FF5A5F', linestyle='--', lw=2,
                label=f'Median: {df["num_reviews"].median():.0f}')
axes[0].set_title('Number of Reviews per Listing (capped 200)', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Number of Reviews', fontsize=11)
axes[0].set_ylabel('Listing Count', fontsize=11)
axes[0].legend()

# Reviews per month distribution
axes[1].hist(df[df['reviews_per_month'] > 0]['reviews_per_month'].clip(upper=10), bins=40,
             color='#00A699', alpha=0.85, edgecolor='white')
axes[1].set_title('Reviews per Month Distribution', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Reviews per Month', fontsize=11)
axes[1].set_ylabel('Count', fontsize=11)
plt.suptitle('Review Volume Analysis', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'review_02_volume.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: review_02_volume.png")

# ── 3. Reviews Over Time (by year) ───────────────────────────
fig, ax = plt.subplots(figsize=(14, 6))
df_dated = df.dropna(subset=['last_review'])
yearly = df_dated.groupby('review_year').agg(
    total_reviews=('num_reviews', 'sum'),
    listing_count=('id', 'count')
).reset_index()
yearly = yearly[yearly['review_year'].between(2010, 2023)]
ax2 = ax.twinx()
bars = ax.bar(yearly['review_year'], yearly['listing_count'], color='#00A699', alpha=0.6, label='Listings reviewed')
line = ax2.plot(yearly['review_year'], yearly['total_reviews'], color='#FF5A5F', lw=2.5, marker='o', label='Total reviews')
ax.set_title('Listings Reviewed & Total Reviews per Year', fontsize=14, fontweight='bold')
ax.set_xlabel('Year', fontsize=11)
ax.set_ylabel('Listing Count (bars)', fontsize=11, color='#00A699')
ax2.set_ylabel('Total Reviews (line)', fontsize=11, color='#FF5A5F')
lines1, labels1 = ax.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax.legend(lines1 + lines2, labels1 + labels2, loc='upper left')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'review_03_over_time.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: review_03_over_time.png")

# ── 4. Review Rating vs Price Scatter ───────────────────────
fig, ax = plt.subplots(figsize=(12, 7))
sample = df[(df['price'] <= 1000) & (df['num_reviews'] > 0)].sample(min(8000, len(df)), random_state=42)
scatter = ax.scatter(sample['review_rating'], sample['price'],
                     c=sample['availability_365'], cmap='RdYlGn',
                     alpha=0.4, s=15)
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Availability (days/year)', fontsize=10)
ax.set_title('Review Rating vs Nightly Price', fontsize=14, fontweight='bold')
ax.set_xlabel('Review Rating (1–5)', fontsize=11)
ax.set_ylabel('Nightly Price (USD)', fontsize=11)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'review_04_rating_vs_price.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: review_04_rating_vs_price.png")

print(f"\nReview Summary:")
print(f"  Listings with reviews   : {(df['num_reviews']>0).sum():,} ({(df['num_reviews']>0).mean()*100:.1f}%)")
print(f"  Avg review rating       : {df['review_rating'].mean():.2f} / 5.0")
print(f"  Avg reviews per listing : {df['num_reviews'].mean():.1f}")
print(f"  Max reviews on listing  : {df['num_reviews'].max():,}")

print("\n" + "=" * 60)
print(" REVIEW ANALYSIS COMPLETE — 4 charts saved!")
print("=" * 60)
