#!/usr/bin/env python3.11
"""
Generate data visualizations for Hitwicket In-App Store Monetization & Retention Analysis.
"""
import matplotlib
matplotlib.use('Agg')

import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
import seaborn as sns
import os
from collections import defaultdict, Counter

# ---------------------------------------------------------------------------
# Setup
# ---------------------------------------------------------------------------
sns.set_theme(style="whitegrid", font_scale=1.05)
PALETTE = sns.color_palette("viridis", 11)
CHARTS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "charts")
os.makedirs(CHARTS_DIR, exist_ok=True)

CSV_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "hitwicket_store_purchases - Sheet 1.csv")
df = pd.read_csv(CSV_FILE)
df['price_usd'] = df['price_usd'].astype(float)
df['days_since_install'] = df['days_since_install'].astype(int)
df['purchase_date'] = pd.to_datetime(df['purchase_date'])

print(f"Loaded {len(df)} rows. Generating charts...")

# ---------------------------------------------------------------------------
# Chart 1: Total Revenue by Store Item
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6))
rev_by_item = df.groupby('item_name')['price_usd'].sum().sort_values(ascending=True)
colors = sns.color_palette("viridis", len(rev_by_item))
bars = ax.barh(rev_by_item.index, rev_by_item.values, color=colors)
for bar, val in zip(bars, rev_by_item.values):
    ax.text(val + 15, bar.get_y() + bar.get_height()/2, f'${val:,.0f}',
            va='center', fontsize=10, fontweight='bold')
ax.set_xlabel('Total Revenue (USD)', fontsize=12)
ax.set_title('Total Revenue by Store Item', fontsize=14, fontweight='bold')
ax.set_xlim(0, rev_by_item.max() * 1.15)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, 'chart_revenue_by_item.png'), dpi=150)
plt.close()
print("  ✓ chart_revenue_by_item.png")

# ---------------------------------------------------------------------------
# Chart 2: Spending Across Player Lifetime
# ---------------------------------------------------------------------------
def bucket(d):
    if d <= 1: return '0-1'
    elif d <= 7: return '2-7'
    elif d <= 30: return '8-30'
    elif d <= 60: return '31-60'
    else: return '60+'

df['lifetime_bucket'] = df['days_since_install'].apply(bucket)
bucket_order = ['0-1', '2-7', '8-30', '31-60', '60+']

fig, ax1 = plt.subplots(figsize=(10, 6))
rev_data = df.groupby('lifetime_bucket')['price_usd'].sum().reindex(bucket_order)
count_data = df.groupby('lifetime_bucket').size().reindex(bucket_order)

color1 = '#2ecc71'
color2 = '#3498db'
x = range(len(bucket_order))
width = 0.35

bars1 = ax1.bar([i - width/2 for i in x], rev_data.values, width, label='Revenue ($)',
                color=color1, alpha=0.85)
ax1.set_ylabel('Revenue (USD)', color=color1, fontsize=12)
ax1.tick_params(axis='y', labelcolor=color1)

ax2 = ax1.twinx()
bars2 = ax2.bar([i + width/2 for i in x], count_data.values, width, label='Purchases',
                color=color2, alpha=0.85)
ax2.set_ylabel('Purchase Count', color=color2, fontsize=12)
ax2.tick_params(axis='y', labelcolor=color2)

ax1.set_xticks(list(x))
ax1.set_xticklabels([f'{b} days' for b in bucket_order])
ax1.set_xlabel('Days Since Install', fontsize=12)
ax1.set_title('Spending Across Player Lifetime', fontsize=14, fontweight='bold')

# Add value labels
for bar, val in zip(bars1, rev_data.values):
    ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 50,
             f'${val:,.0f}', ha='center', fontsize=9, color=color1, fontweight='bold')
for bar, val in zip(bars2, count_data.values):
    ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
             str(val), ha='center', fontsize=9, color=color2, fontweight='bold')

fig.legend(loc='upper right', bbox_to_anchor=(0.95, 0.95))
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, 'chart_spending_lifecycle.png'), dpi=150)
plt.close()
print("  ✓ chart_spending_lifecycle.png")

# ---------------------------------------------------------------------------
# Chart 3: Player Spending Tiers - Users vs Revenue
# ---------------------------------------------------------------------------
def tier(spend):
    if spend <= 5: return 'Minnow\n($0-5)'
    elif spend <= 20: return 'Dolphin\n($5-20)'
    elif spend <= 50: return 'Whale\n($20-50)'
    else: return 'Super Whale\n($50+)'

user_spend = df.groupby('user_id')['price_usd'].sum()
user_tiers = user_spend.apply(tier)
tier_order = ['Minnow\n($0-5)', 'Dolphin\n($5-20)', 'Whale\n($20-50)', 'Super Whale\n($50+)']
tier_colors = ['#3498db', '#2ecc71', '#f39c12', '#e74c3c']

tier_user_counts = user_tiers.value_counts().reindex(tier_order).fillna(0)
tier_rev = user_spend.groupby(user_tiers).sum().reindex(tier_order).fillna(0)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Users pie
wedges1, texts1, autotexts1 = ax1.pie(tier_user_counts.values, labels=tier_order,
    autopct='%1.1f%%', colors=tier_colors, startangle=90,
    wedgeprops=dict(width=0.6, edgecolor='white', linewidth=2))
ax1.set_title('% of Users', fontsize=13, fontweight='bold')

# Revenue pie
wedges2, texts2, autotexts2 = ax2.pie(tier_rev.values, labels=tier_order,
    autopct='%1.1f%%', colors=tier_colors, startangle=90,
    wedgeprops=dict(width=0.6, edgecolor='white', linewidth=2))
ax2.set_title('% of Revenue', fontsize=13, fontweight='bold')

for t in autotexts1 + autotexts2:
    t.set_fontsize(11)
    t.set_fontweight('bold')

fig.suptitle('Player Spending Tiers: Users vs Revenue', fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, 'chart_player_tiers.png'), dpi=150, bbox_inches='tight')
plt.close()
print("  ✓ chart_player_tiers.png")

# ---------------------------------------------------------------------------
# Chart 4: Weekly Revenue Trend
# ---------------------------------------------------------------------------
df['week'] = df['purchase_date'].dt.isocalendar().week.astype(int)
df['year_week'] = df['purchase_date'].dt.strftime('%Y-W%V')
weekly_rev = df.groupby('year_week')['price_usd'].sum().sort_index()

fig, ax = plt.subplots(figsize=(12, 5))
x = range(len(weekly_rev))
ax.plot(x, weekly_rev.values, 'o-', color='#2980b9', linewidth=2.5, markersize=7, label='Weekly Revenue')
# Trendline
import numpy as np
z = np.polyfit(list(x), weekly_rev.values, 1)
p = np.poly1d(z)
ax.plot(x, p(list(x)), '--', color='#e74c3c', linewidth=2, alpha=0.8,
        label=f'Trend (+${z[0]:.0f}/week)')
ax.set_xticks(list(x))
ax.set_xticklabels(weekly_rev.index, rotation=45, ha='right', fontsize=9)
ax.set_xlabel('Week', fontsize=12)
ax.set_ylabel('Revenue (USD)', fontsize=12)
ax.set_title('Weekly Revenue Trend (May–Jul 2026)', fontsize=14, fontweight='bold')
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
ax.legend(fontsize=11)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, 'chart_weekly_trend.png'), dpi=150)
plt.close()
print("  ✓ chart_weekly_trend.png")

# ---------------------------------------------------------------------------
# Chart 5: First Purchase Distribution
# ---------------------------------------------------------------------------
first_purchases = df.sort_values(['user_id', 'days_since_install']).groupby('user_id').first()
first_dist = first_purchases['item_name'].value_counts()

fig, ax = plt.subplots(figsize=(10, 6))
colors = sns.color_palette("viridis", len(first_dist))
bars = ax.barh(first_dist.index[::-1], first_dist.values[::-1], color=colors)
for bar, val in zip(bars, first_dist.values[::-1]):
    pct = val / len(first_purchases) * 100
    ax.text(val + 1, bar.get_y() + bar.get_height()/2,
            f'{val} ({pct:.1f}%)', va='center', fontsize=10, fontweight='bold')
ax.set_xlabel('Number of Users', fontsize=12)
ax.set_title('First Purchase Distribution by Item', fontsize=14, fontweight='bold')
ax.set_xlim(0, first_dist.max() * 1.2)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, 'chart_first_purchase.png'), dpi=150)
plt.close()
print("  ✓ chart_first_purchase.png")

# ---------------------------------------------------------------------------
# Chart 6: Repeat Purchase Rate by First Purchase Item
# ---------------------------------------------------------------------------
user_counts = df.groupby('user_id').size()
first_purchases['is_repeat'] = first_purchases.index.map(lambda u: user_counts.get(u, 0) > 1)

repeat_rates = first_purchases.groupby('item_name')['is_repeat'].agg(['sum', 'count'])
repeat_rates['rate'] = repeat_rates['sum'] / repeat_rates['count'] * 100
repeat_rates = repeat_rates.sort_values('rate', ascending=True)

fig, ax = plt.subplots(figsize=(10, 6))
# Color by rate
norm = plt.Normalize(repeat_rates['rate'].min(), repeat_rates['rate'].max())
cmap = plt.cm.RdYlGn
colors = [cmap(norm(r)) for r in repeat_rates['rate']]

bars = ax.barh(repeat_rates.index, repeat_rates['rate'].values, color=colors)
for bar, val, s, c in zip(bars, repeat_rates['rate'], repeat_rates['sum'], repeat_rates['count']):
    ax.text(val + 1, bar.get_y() + bar.get_height()/2,
            f'{val:.0f}% ({int(s)}/{int(c)})', va='center', fontsize=10, fontweight='bold')

ax.set_xlabel('Repeat Purchase Rate (%)', fontsize=12)
ax.set_title('Repeat Purchase Rate by First Purchase Item', fontsize=14, fontweight='bold')
ax.set_xlim(0, 115)
ax.axvline(x=50, color='gray', linestyle='--', alpha=0.5, label='50% baseline')
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(CHARTS_DIR, 'chart_repeat_rate.png'), dpi=150)
plt.close()
print("  ✓ chart_repeat_rate.png")

print(f"\nAll 6 charts saved to {CHARTS_DIR}/")
