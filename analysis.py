import csv
from collections import defaultdict

print("=== SECTION 1: DATA EXPLORATION ===")

# Data structures
item_stats = defaultdict(lambda: {'revenue': 0.0, 'purchases': 0, 'unique_buyers': set()})
lifetime_stats = {'0 - 1': {'revenue': 0.0, 'purchases': 0},
                  '2 - 7': {'revenue': 0.0, 'purchases': 0},
                  '8 - 30': {'revenue': 0.0, 'purchases': 0},
                  '31 - 60': {'revenue': 0.0, 'purchases': 0},
                  '60+': {'revenue': 0.0, 'purchases': 0}}
price_stats = defaultdict(lambda: {'revenue': 0.0, 'purchases': 0})

with open('hitwicket_store_purchases - Sheet 1.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            price = float(row['price_usd'])
            days = int(row['days_since_install'])
        except ValueError:
            continue # skip bad rows if any
        
        item = row['item_name']
        user = row['user_id']
        
        # Item stats
        item_stats[item]['revenue'] += price
        item_stats[item]['purchases'] += 1
        item_stats[item]['unique_buyers'].add(user)
        
        # Price stats
        price_stats[price]['revenue'] += price
        price_stats[price]['purchases'] += 1
        
        # Lifetime stats
        if days <= 1:
            bucket = '0 - 1'
        elif days <= 7:
            bucket = '2 - 7'
        elif days <= 30:
            bucket = '8 - 30'
        elif days <= 60:
            bucket = '31 - 60'
        else:
            bucket = '60+'
        
        lifetime_stats[bucket]['revenue'] += price
        lifetime_stats[bucket]['purchases'] += 1

# 1. Item Rankings
print("\n--- 1. Item Rankings ---")
items_list = []
for item, stats in item_stats.items():
    items_list.append({
        'item': item,
        'revenue': stats['revenue'],
        'purchases': stats['purchases'],
        'unique_buyers': len(stats['unique_buyers'])
    })

# Rank by revenue
items_list.sort(key=lambda x: x['revenue'], reverse=True)
for i, item in enumerate(items_list):
    item['revenue_rank'] = i + 1

print("\nBy Revenue:")
for it in items_list:
    print(f"Rank {it['revenue_rank']}: {it['item']} - Revenue: ${it['revenue']:.2f}, Purchases: {it['purchases']}")

# Rank by purchases
items_list.sort(key=lambda x: x['purchases'], reverse=True)
for i, item in enumerate(items_list):
    item['purchase_rank'] = i + 1

print("\nBy Purchases:")
for it in items_list:
    print(f"Rank {it['purchase_rank']}: {it['item']} - Purchases: {it['purchases']}, Revenue: ${it['revenue']:.2f}")

# 2. Lifetime Spending
print("\n--- 2. Spending Across Player Lifetime ---")
for bucket in ['0 - 1', '2 - 7', '8 - 30', '31 - 60', '60+']:
    print(f"{bucket} days: Revenue ${lifetime_stats[bucket]['revenue']:.2f}, Purchases: {lifetime_stats[bucket]['purchases']}")

# 3. Price Point Analysis
print("\n--- 3. Price Point Analysis ---")
price_list = [{'price': p, 'revenue': s['revenue'], 'purchases': s['purchases']} for p, s in price_stats.items()]

price_list.sort(key=lambda x: x['revenue'], reverse=True)
print("\nTop Price Points by Revenue:")
for p in price_list:
    print(f"${p['price']:.2f}: Revenue ${p['revenue']:.2f}, Purchases: {p['purchases']}")

price_list.sort(key=lambda x: x['purchases'], reverse=True)
print("\nTop Price Points by Purchases:")
for p in price_list:
    print(f"${p['price']:.2f}: Purchases {p['purchases']}, Revenue ${p['revenue']:.2f}")

# 4. Revenue per unique buyer
print("\n--- 4. Revenue per Unique Buyer ---")
for it in items_list:
    it['rev_per_buyer'] = it['revenue'] / it['unique_buyers'] if it['unique_buyers'] > 0 else 0

items_list.sort(key=lambda x: x['rev_per_buyer'], reverse=True)
for i, it in enumerate(items_list):
    it['rev_per_buyer_rank'] = i + 1

print(f"{'Item':<25} | {'Rev/Buyer':<10} | {'Rev/Buy Rank':<12} | {'Purch Rank':<10}")
print("-" * 65)
for it in items_list:
    print(f"{it['item']:<25} | ${it['rev_per_buyer']:<9.2f} | {it['rev_per_buyer_rank']:<12} | {it['purchase_rank']:<10}")
