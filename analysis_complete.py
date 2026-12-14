#!/usr/bin/env python3.11
"""
Hitwicket Store Purchase Data — Complete Analysis Script
========================================================
This script performs a comprehensive monetization, cohort, retention, and
cross-sell analysis of Hitwicket in-app store purchase data.

Author: Ojaswi Gupta
"""

import csv
import os
from collections import defaultdict, Counter
from datetime import datetime

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
CSV_FILE = "hitwicket_store_purchases - Sheet 1.csv"

# ---------------------------------------------------------------------------
# Load Data
# ---------------------------------------------------------------------------
def load_data(filepath):
    """Load CSV data and return list of dicts with typed fields."""
    rows = []
    with open(filepath, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                row["price_usd"] = float(row["price_usd"])
                row["days_since_install"] = int(row["days_since_install"])
            except (ValueError, KeyError):
                continue
            rows.append(row)
    return rows


def lifetime_bucket(days):
    """Map days_since_install to a human-readable bucket."""
    if days <= 1:
        return "0 - 1"
    elif days <= 7:
        return "2 - 7"
    elif days <= 30:
        return "8 - 30"
    elif days <= 60:
        return "31 - 60"
    else:
        return "60+"


def spending_tier(total_spend):
    """Classify a user's total spend into a tier."""
    if total_spend <= 5:
        return "Minnow ($0-5)"
    elif total_spend <= 20:
        return "Dolphin ($5-20)"
    elif total_spend <= 50:
        return "Whale ($20-50)"
    else:
        return "Super Whale ($50+)"


# ---------------------------------------------------------------------------
# Analysis Functions
# ---------------------------------------------------------------------------
def overview(rows):
    """Print high-level summary stats."""
    users = set(r["user_id"] for r in rows)
    total_rev = sum(r["price_usd"] for r in rows)
    dates = sorted(set(r["purchase_date"] for r in rows))

    print("=" * 65)
    print("  HITWICKET STORE — DATA ANALYSIS REPORT")
    print("=" * 65)
    print(f"\n  Data Range        : {dates[0]} to {dates[-1]}")
    print(f"  Total Transactions: {len(rows):,}")
    print(f"  Unique Buyers     : {len(users):,}")
    print(f"  Total Revenue     : ${total_rev:,.2f}")
    print(f"  ARPU              : ${total_rev / len(users):.2f}")
    print(f"  Avg Txn Value     : ${total_rev / len(rows):.2f}")
    print()


def item_rankings(rows):
    """Section 1 — Item Rankings by Revenue and Purchases."""
    stats = defaultdict(lambda: {"revenue": 0.0, "purchases": 0, "buyers": set()})
    for r in rows:
        stats[r["item_name"]]["revenue"] += r["price_usd"]
        stats[r["item_name"]]["purchases"] += 1
        stats[r["item_name"]]["buyers"].add(r["user_id"])

    items = []
    for name, s in stats.items():
        items.append({
            "item": name,
            "revenue": s["revenue"],
            "purchases": s["purchases"],
            "unique_buyers": len(s["buyers"]),
            "rev_per_buyer": s["revenue"] / len(s["buyers"]) if s["buyers"] else 0,
        })

    print("-" * 65)
    print("  SECTION 1: ITEM RANKINGS")
    print("-" * 65)

    # By Revenue
    items.sort(key=lambda x: x["revenue"], reverse=True)
    print("\n  Ranked by Total Revenue:")
    for i, it in enumerate(items, 1):
        print(f"    {i:>2}. {it['item']:<25s}  ${it['revenue']:>9,.2f}  ({it['purchases']} purchases)")

    # By Purchases
    items.sort(key=lambda x: x["purchases"], reverse=True)
    print("\n  Ranked by Purchase Volume:")
    for i, it in enumerate(items, 1):
        print(f"    {i:>2}. {it['item']:<25s}  {it['purchases']:>4} purchases")

    # Revenue per Buyer
    items.sort(key=lambda x: x["rev_per_buyer"], reverse=True)
    print("\n  Revenue per Unique Buyer:")
    print(f"    {'Item':<25s} {'Rev/Buyer':>10s} {'Buyers':>7s}")
    print("    " + "-" * 44)
    for it in items:
        print(f"    {it['item']:<25s} ${it['rev_per_buyer']:>8,.2f} {it['unique_buyers']:>7}")
    print()
    return items


def lifetime_analysis(rows):
    """Section 2 — Spending across player lifetime."""
    buckets = defaultdict(lambda: {"revenue": 0.0, "purchases": 0})
    for r in rows:
        b = lifetime_bucket(r["days_since_install"])
        buckets[b]["revenue"] += r["price_usd"]
        buckets[b]["purchases"] += 1

    print("-" * 65)
    print("  SECTION 2: SPENDING ACROSS PLAYER LIFETIME")
    print("-" * 65)
    order = ["0 - 1", "2 - 7", "8 - 30", "31 - 60", "60+"]
    total_rev = sum(d["revenue"] for d in buckets.values())
    for b in order:
        d = buckets[b]
        pct = d["revenue"] / total_rev * 100
        bar = "█" * int(pct / 2)
        peak = " ← Peak" if b == "2 - 7" else ""
        print(f"    {b:>8s} days: ${d['revenue']:>9,.2f}  ({d['purchases']:>3} txns)  {bar} {pct:.1f}%{peak}")
    print()


def price_analysis(rows):
    """Section 3 — Price point analysis."""
    stats = defaultdict(lambda: {"revenue": 0.0, "purchases": 0})
    for r in rows:
        stats[r["price_usd"]]["revenue"] += r["price_usd"]
        stats[r["price_usd"]]["purchases"] += 1

    print("-" * 65)
    print("  SECTION 3: PRICE POINT ANALYSIS")
    print("-" * 65)

    items = [{"price": p, **s} for p, s in stats.items()]

    items.sort(key=lambda x: x["revenue"], reverse=True)
    print("\n  Top Price Points by Revenue:")
    for it in items[:5]:
        print(f"    ${it['price']:>6.2f}: ${it['revenue']:>9,.2f}  ({it['purchases']} txns)")

    items.sort(key=lambda x: x["purchases"], reverse=True)
    print("\n  Top Price Points by Volume:")
    for it in items[:5]:
        print(f"    ${it['price']:>6.2f}: {it['purchases']:>4} txns  (${it['revenue']:>9,.2f})")
    print()


def player_tiers(rows):
    """Player spending tier breakdown."""
    user_spend = defaultdict(float)
    for r in rows:
        user_spend[r["user_id"]] += r["price_usd"]

    tiers = defaultdict(lambda: {"users": 0, "revenue": 0.0})
    for uid, spend in user_spend.items():
        t = spending_tier(spend)
        tiers[t]["users"] += 1
        tiers[t]["revenue"] += spend

    total_users = len(user_spend)
    total_rev = sum(d["revenue"] for d in tiers.values())

    print("-" * 65)
    print("  PLAYER SPENDING TIERS")
    print("-" * 65)
    order = ["Minnow ($0-5)", "Dolphin ($5-20)", "Whale ($20-50)", "Super Whale ($50+)"]
    for t in order:
        d = tiers[t]
        user_pct = d["users"] / total_users * 100
        rev_pct = d["revenue"] / total_rev * 100
        print(f"    {t:<20s}: {d['users']:>4} users ({user_pct:>5.1f}%)  |  ${d['revenue']:>9,.2f} ({rev_pct:>5.1f}% of rev)")
    print()


def cross_sell(rows):
    """Cross-sell / basket analysis."""
    user_items = defaultdict(set)
    for r in rows:
        user_items[r["user_id"]].add(r["item_name"])

    print("-" * 65)
    print("  CROSS-SELL ANALYSIS")
    print("-" * 65)
    targets = ["Mega Bundle", "Character Pack A", "Character Pack B", "Premium Bundle"]
    for target in targets:
        buyers = [uid for uid, items in user_items.items() if target in items]
        if not buyers:
            continue
        also = Counter()
        for uid in buyers:
            for item in user_items[uid]:
                if item != target:
                    also[item] += 1
        print(f"\n    {target} buyers ({len(buyers)}) also bought:")
        for item, count in also.most_common(3):
            print(f"      → {item}: {count} ({count / len(buyers) * 100:.0f}%)")
    print()


def first_purchase_analysis(rows):
    """First purchase and repeat rate analysis."""
    user_first = {}
    for r in sorted(rows, key=lambda x: (x["user_id"], x["days_since_install"])):
        uid = r["user_id"]
        if uid not in user_first:
            user_first[uid] = r

    user_counts = Counter(r["user_id"] for r in rows)

    print("-" * 65)
    print("  FIRST PURCHASE & REPEAT RATE ANALYSIS")
    print("-" * 65)

    # First purchase distribution
    first_dist = Counter(r["item_name"] for r in user_first.values())
    print("\n  First Purchase Distribution:")
    for item, count in first_dist.most_common():
        pct = count / len(user_first) * 100
        bar = "█" * int(pct)
        print(f"    {item:<25s}: {count:>4} ({pct:>5.1f}%)  {bar}")

    # Repeat rate by first item
    repeat_by_item = defaultdict(lambda: {"total": 0, "repeat": 0})
    for uid, first_r in user_first.items():
        item = first_r["item_name"]
        repeat_by_item[item]["total"] += 1
        if user_counts[uid] > 1:
            repeat_by_item[item]["repeat"] += 1

    print("\n  Repeat Purchase Rate (by first item bought):")
    sorted_items = sorted(repeat_by_item.keys(),
                          key=lambda x: -repeat_by_item[x]["repeat"] / max(repeat_by_item[x]["total"], 1))
    for item in sorted_items:
        d = repeat_by_item[item]
        rate = d["repeat"] / d["total"] * 100 if d["total"] else 0
        bar = "█" * int(rate / 5)
        print(f"    {item:<25s}: {d['repeat']:>3}/{d['total']:<3} ({rate:>5.1f}%)  {bar}")
    print()


def geo_platform(rows):
    """Geographic and Platform breakdown."""
    country_data = defaultdict(lambda: {"revenue": 0.0, "users": set()})
    platform_data = defaultdict(lambda: {"revenue": 0.0, "users": set()})
    for r in rows:
        country_data[r["country"]]["revenue"] += r["price_usd"]
        country_data[r["country"]]["users"].add(r["user_id"])
        platform_data[r["platform"]]["revenue"] += r["price_usd"]
        platform_data[r["platform"]]["users"].add(r["user_id"])

    print("-" * 65)
    print("  GEOGRAPHIC & PLATFORM BREAKDOWN")
    print("-" * 65)

    print("\n  Revenue by Country (sorted by ARPU):")
    sorted_countries = sorted(country_data.keys(),
                              key=lambda c: -country_data[c]["revenue"] / len(country_data[c]["users"]))
    for c in sorted_countries:
        d = country_data[c]
        arpu = d["revenue"] / len(d["users"])
        print(f"    {c:<12s}: {len(d['users']):>4} users  |  ${d['revenue']:>9,.2f}  |  ARPU ${arpu:>6.2f}")

    print("\n  Revenue by Platform:")
    for p in sorted(platform_data.keys(), key=lambda x: -platform_data[x]["revenue"]):
        d = platform_data[p]
        arpu = d["revenue"] / len(d["users"])
        total_rev = sum(dd["revenue"] for dd in platform_data.values())
        pct = d["revenue"] / total_rev * 100
        print(f"    {p:<10s}: {len(d['users']):>4} users  |  ${d['revenue']:>9,.2f} ({pct:.1f}%)  |  ARPU ${arpu:.2f}")
    print()


def category_analysis(rows):
    """Category-level performance."""
    stats = defaultdict(lambda: {"revenue": 0.0, "purchases": 0, "users": set()})
    for r in rows:
        stats[r["item_category"]]["revenue"] += r["price_usd"]
        stats[r["item_category"]]["purchases"] += 1
        stats[r["item_category"]]["users"].add(r["user_id"])

    print("-" * 65)
    print("  CATEGORY PERFORMANCE")
    print("-" * 65)
    total_rev = sum(d["revenue"] for d in stats.values())
    for cat in sorted(stats.keys(), key=lambda c: -stats[c]["revenue"]):
        d = stats[cat]
        arpu = d["revenue"] / len(d["users"])
        pct = d["revenue"] / total_rev * 100
        print(f"    {cat:<18s}: ${d['revenue']:>9,.2f} ({pct:>5.1f}%)  |  {d['purchases']:>4} txns  |  ARPU ${arpu:.2f}")
    print()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    rows = load_data(CSV_FILE)
    overview(rows)
    item_rankings(rows)
    lifetime_analysis(rows)
    price_analysis(rows)
    player_tiers(rows)
    cross_sell(rows)
    first_purchase_analysis(rows)
    geo_platform(rows)
    category_analysis(rows)

    print("=" * 65)
    print("  Analysis complete. See README.md for the full")
    print("  analytical report, methodology, and architecture.")
    print("=" * 65)


if __name__ == "__main__":
    main()
