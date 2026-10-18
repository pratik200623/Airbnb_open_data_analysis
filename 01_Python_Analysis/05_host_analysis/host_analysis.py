"""
=============================================================
 Airbnb Open Data — Step 5: Host Analysis
 File   : 01_Python_Analysis/05_host_analysis/host_analysis.py
 Author : Pratik Patil
 Purpose: Host verification, multi-listing analysis, top hosts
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
print(" HOST ANALYSIS")
print("=" * 60)

df = pd.read_csv(DATA_FILE)

# ── 1. Host Verification Status ──────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
vc = df['host_verified'].value_counts()
axes[0].pie(vc.values, labels=vc.index, autopct='%1.1f%%',
            colors=['#00A699', '#FF5A5F', '#FC642D'], startangle=140,
            textprops={'fontsize': 12})
axes[0].set_title('Host Verification Status', fontsize=13, fontweight='bold')

# Avg price by verification
ver_price = df.groupby('host_verified')['price'].mean().sort_values(ascending=False)
colors_v = ['#00A699' if v == 'verified' else '#FF5A5F' for v in ver_price.index]
axes[1].bar(ver_price.index, ver_price.values, color=colors_v, alpha=0.85, edgecolor='white')
for i, val in enumerate(ver_price.values):
    axes[1].text(i, val + 3, f'${val:.0f}', ha='center', va='bottom', fontsize=10, fontweight='bold')
axes[1].set_title('Avg Price by Host Verification', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Verification Status', fontsize=11)
axes[1].set_ylabel('Avg Price (USD)', fontsize=11)
plt.suptitle('Host Verification Analysis', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'host_01_verification.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: host_01_verification.png")

# ── 2. Multi-Listing Host Analysis ──────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
ml_vc = df['is_multi_listing_host'].value_counts()
axes[0].pie(ml_vc.values, labels=['Multi-Listing Host', 'Single-Listing Host'],
            autopct='%1.1f%%', colors=['#484848', '#00A699'], startangle=140,
            textprops={'fontsize': 11})
axes[0].set_title('Single vs Multi-Listing Hosts', fontsize=13, fontweight='bold')

# Distribution of host_listings_count
data_ml = df['host_listings_count'].clip(upper=20)
axes[1].hist(data_ml, bins=20, color='#484848', alpha=0.8, edgecolor='white')
axes[1].set_title('Host Listings Count Distribution', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Number of Listings per Host', fontsize=11)
axes[1].set_ylabel('Number of Hosts', fontsize=11)
plt.suptitle('Host Listing Analysis', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'host_02_multi_listing.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: host_02_multi_listing.png")

# ── 3. Top 15 Hosts by Listings ─────────────────────────────
fig, ax = plt.subplots(figsize=(14, 7))
top_hosts = (df.groupby(['host_id', 'host_name'])
               .agg(listings=('id', 'count'), avg_price=('price', 'mean'))
               .reset_index()
               .sort_values('listings', ascending=False)
               .head(15))
top_hosts['display_name'] = top_hosts['host_name'].fillna('Host') + ' (' + top_hosts['host_id'].astype(str) + ')'
colors_h = sns.color_palette('coolwarm', 15)
ax.barh(top_hosts['display_name'][::-1], top_hosts['listings'][::-1], color=colors_h[::-1], alpha=0.9)
for i, (_, row) in enumerate(top_hosts[::-1].iterrows()):
    ax.text(row['listings'] + 0.3, i, f"{row['listings']} listings | ${row['avg_price']:.0f} avg",
            va='center', fontsize=8)
ax.set_title('Top 15 Hosts by Number of Listings', fontsize=14, fontweight='bold')
ax.set_xlabel('Number of Listings', fontsize=11)
ax.set_ylabel('Host (ID)', fontsize=10)
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'host_03_top_hosts.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: host_03_top_hosts.png")

# ── 4. Cancellation Policy Analysis ─────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
cp_count = df['cancellation_policy'].value_counts()
axes[0].bar(cp_count.index, cp_count.values, color=sns.color_palette('Set2', len(cp_count)),
            alpha=0.9, edgecolor='white')
for i, val in enumerate(cp_count.values):
    axes[0].text(i, val + 200, f'{val:,}', ha='center', va='bottom', fontsize=9)
axes[0].set_title('Listings by Cancellation Policy', fontsize=13, fontweight='bold')
axes[0].set_xlabel('Policy', fontsize=11)
axes[0].set_ylabel('Count', fontsize=11)

cp_price = df.groupby('cancellation_policy')['price'].mean().sort_values(ascending=False)
axes[1].bar(cp_price.index, cp_price.values, color=sns.color_palette('Set2', len(cp_price)), alpha=0.85)
for i, val in enumerate(cp_price.values):
    axes[1].text(i, val + 2, f'${val:.0f}', ha='center', va='bottom', fontsize=9, fontweight='bold')
axes[1].set_title('Avg Price by Cancellation Policy', fontsize=13, fontweight='bold')
axes[1].set_xlabel('Policy', fontsize=11)
axes[1].set_ylabel('Avg Price (USD)', fontsize=11)
plt.suptitle('Cancellation Policy Analysis', fontsize=15, fontweight='bold')
plt.tight_layout()
plt.savefig(os.path.join(CHART_DIR, 'host_04_cancellation_policy.png'), dpi=150, bbox_inches='tight')
plt.close()
print("Saved: host_04_cancellation_policy.png")

# ── Print Summary ────────────────────────────────────────────
print(f"\nHost Summary:")
print(f"  Total unique hosts    : {df['host_id'].nunique():,}")
print(f"  Verified hosts        : {(df['host_verified']=='verified').sum():,}")
print(f"  Multi-listing hosts   : {(df['is_multi_listing_host']=='Yes').sum():,}")
print(f"  Avg listings per host : {df['host_listings_count'].mean():.2f}")
print(f"  Instant bookable      : {(df['instant_bookable']=='Yes').sum():,} ({(df['instant_bookable']=='Yes').mean()*100:.1f}%)")

print("\n" + "=" * 60)
print(" HOST ANALYSIS COMPLETE — 4 charts saved!")
print("=" * 60)
