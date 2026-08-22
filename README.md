# Hitwicket Data Analyst Challenge — Submission

**Candidate:** Ojaswi Gupta  
**Date:** August 2026  
**Dataset:** `hitwicket_store_purchases.csv` (1,172 transactions, 531 unique buyers, May–Jul 2026)

---

## Executive Summary

![Weekly Trend](./charts/chart_weekly_trend.png)

| Metric | Value |
|:---|---:|
| Total Revenue | $10,803.28 |
| Total Purchases | 1,172 |
| Unique Paying Users | 531 |
| ARPU (Avg Revenue Per User) | $20.35 |
| Avg Transaction Value | $9.22 |
| Date Range | May 1 – Jul 31, 2026 |

**Key Finding:** 10.7% of users ("Super Whales", $50+ lifetime spend) generate **57.9%** of all revenue. Meanwhile, the store's most visible items are low-price cosmetics that drive high volume but minimal revenue. There is a massive monetization gap: high-value items are hidden from discovery, and the store layout fails to upsell during the critical Day 2–7 engagement window.

---

## Section 1: Explore the Data

### 1.1 Item Rankings

![Revenue by Item](./charts/chart_revenue_by_item.png)

#### Ranked by Total Revenue

| Rank | Item | Revenue | Purchases | Rev/Buyer |
|:---:|:---|---:|---:|---:|
| 1 | **Mega Bundle** | $1,849.63 | 37 | **$57.80** |
| 2 | Character Pack A | $1,304.13 | 87 | $25.08 |
| 3 | Character Pack B | $1,299.48 | 52 | $38.22 |
| 4 | Value Bundle | $1,148.85 | 115 | $10.84 |
| 5 | Premium Bundle | $1,139.43 | 57 | $23.74 |
| 6 | Currency Pack - Large | $979.51 | 49 | $22.26 |
| 7 | Starter Bundle | $853.29 | 171 | $5.43 |
| 8 | Monthly Pass | $848.30 | 170 | $5.54 |
| 9 | Currency Pack - Medium | $629.37 | 63 | $10.32 |
| 10 | Cosmetic Skin - Rare | $574.08 | 192 | $3.42 |
| 11 | Cosmetic Skin - Common | $177.21 | 179 | $1.08 |

#### Ranked by Purchase Volume

| Rank | Item | Purchases |
|:---:|:---|---:|
| 1 | Cosmetic Skin - Rare | 192 |
| 2 | Cosmetic Skin - Common | 179 |
| 3 | Starter Bundle | 171 |
| 4 | Monthly Pass | 170 |
| 5 | Value Bundle | 115 |
| 6 | Character Pack A | 87 |
| 7 | Currency Pack - Medium | 63 |
| 8 | Premium Bundle | 57 |
| 9 | Character Pack B | 52 |
| 10 | Currency Pack - Large | 49 |
| 11 | Mega Bundle | 37 |

**Critical Observation — The Revenue-Volume Paradox:** There is a near-perfect *inverse correlation* between purchase volume and revenue per buyer. The Mega Bundle is the #1 revenue generator ($1,849.63) and has the highest Revenue per Buyer ($57.80), yet ranks *dead last* in purchase volume (37 purchases). Conversely, cosmetics dominate in volume but contribute the least revenue. This suggests the store layout is optimized for *transactions*, not *revenue*.

### 1.2 Spending Across Player Lifetime

![Spending Lifecycle](./charts/chart_spending_lifecycle.png)

| Lifetime Bucket | Revenue | % of Total | Purchases | Note |
|:---|---:|---:|---:|:---|
| **0 – 1 days** | $3,128.73 | 29.0% | 327 | New player spending |
| **2 – 7 days** | $3,348.41 | **31.0%** | 359 | 🔥 **Peak spending window** |
| **8 – 30 days** | $2,750.83 | 25.5% | 317 | Engaged players |
| **31 – 60 days** | $1,238.64 | 11.5% | 136 | Declining engagement |
| **60+ days** | $336.67 | 3.1% | 33 | Long-term core |

**Insight:** 60% of all revenue ($6,477) comes within the **first 7 days**. The Day 2–7 window is the single most valuable monetization period. After 30 days, revenue drops off a cliff (from $2,750 to $1,238), meaning players who haven't upgraded to premium items by then likely never will.

### 1.3 Price Point Analysis

| Price | Revenue | Purchases | Items at this Price |
|:---|---:|---:|:---|
| $19.99 | $2,118.94 | 106 | Premium Bundle / Currency Large |
| $49.99 | $1,849.63 | 37 | Mega Bundle |
| $9.99 | $1,778.22 | 178 | Value Bundle / Currency Medium |
| $4.99 | $1,701.59 | 341 | Starter Bundle / Monthly Pass |
| $14.99 | $1,304.13 | 87 | Character Pack A |

**Insight:** The $4.99 price point drives the highest volume (341 txns), but $19.99 generates the most revenue ($2,118). The $49.99 point (Mega Bundle alone) earns $1,849 from just 37 purchases — an outstanding **$50/txn** yield.

### 1.4 Revenue per Unique Buyer

| Item | Rev/Buyer | Rev/Buyer Rank | Purchase Rank |
|:---|---:|:---:|:---:|
| **Mega Bundle** | **$57.80** | 1 | 11 (Lowest) |
| Character Pack B | $38.22 | 2 | 9 |
| Character Pack A | $25.08 | 3 | 6 |
| Premium Bundle | $23.74 | 4 | 8 |
| Currency Pack - Large | $22.26 | 5 | 10 |
| Value Bundle | $10.84 | 6 | 5 |
| Currency Pack - Medium | $10.32 | 7 | 7 |
| Monthly Pass | $5.54 | 8 | 4 |
| Starter Bundle | $5.43 | 9 | 3 |
| Cosmetic Skin - Rare | $3.42 | 10 | 1 (Highest) |
| Cosmetic Skin - Common | $1.08 | 11 | 2 |

### 1.5 Player Spending Tiers (Advanced)

![Player Tiers](./charts/chart_player_tiers.png)

| Tier | Users | % of Users | Revenue | % of Revenue |
|:---|---:|---:|---:|---:|
| Minnow ($0–5) | 226 | 42.6% | $738.61 | 6.8% |
| Dolphin ($5–20) | 197 | 37.1% | $2,179.83 | 20.2% |
| Whale ($20–50) | 51 | 9.6% | $1,628.31 | 15.1% |
| **Super Whale ($50+)** | **57** | **10.7%** | **$6,256.53** | **57.9%** |

**The Pareto Rule in action:** Just 20.3% of users (Whales + Super Whales = 108 users) drive **73.0% of total revenue**. The game's monetization is heavily dependent on high-value spenders.

### 1.6 First Purchase & Retention Funnel (Advanced)

#### What Players Buy First

![First Purchase](./charts/chart_first_purchase.png)

| Item | First Purchases | % |
|:---|---:|---:|
| Cosmetic Skin - Common | 109 | 20.5% |
| Cosmetic Skin - Rare | 105 | 19.8% |
| Starter Bundle | 95 | 17.9% |
| Monthly Pass | 90 | 16.9% |
| Value Bundle | 45 | 8.5% |
| Character Pack A | 21 | 4.0% |
| Premium Bundle | 17 | 3.2% |

#### Repeat Purchase Rate by First Item

![Repeat Rate](./charts/chart_repeat_rate.png)

| First Purchase Item | Repeat Rate | Conversion to 2nd Purchase |
|:---|---:|:---|
| **Character Pack B** | **100.0%** (7/7) | Every buyer came back |
| **Premium Bundle** | **88.2%** (15/17) | Extremely sticky |
| **Mega Bundle** | **85.7%** (6/7) | High-value = high retention |
| Character Pack A | 81.0% (17/21) | Strong retention |
| Currency Pack - Large | 69.2% (9/13) | Above average |
| Currency Pack - Medium | 68.2% (15/22) | Above average |
| Value Bundle | 57.8% (26/45) | Average |
| Starter Bundle | 53.7% (51/95) | Average |
| Monthly Pass | 51.1% (46/90) | Average |
| Cosmetic Skin - Common | 45.9% (50/109) | Below average |
| **Cosmetic Skin - Rare** | **36.2%** (38/105) | **Lowest retention** |

**Critical Insight:** Players who start with premium items have 2–3x higher retention rates (81–100%) versus those who start with cosmetics (36–46%). However, **75% of first-time buyers choose low-price items** (cosmetics, starter bundle, monthly pass). The store is capturing first-timers with cheap items but losing them — they never see or engage with the premium products that would lock them in long-term.

### 1.7 Cross-Sell Patterns (Advanced)

| Buyers of… | Also Bought |
|:---|:---|
| **Mega Bundle** (32 buyers) | Character Pack A (50%), Value Bundle (50%), Character Pack B (44%) |
| **Character Pack A** (52 buyers) | Currency Pack Large (50%), Monthly Pass (42%), Value Bundle (42%) |
| **Character Pack B** (34 buyers) | Character Pack A (59%), Currency Pack Large (53%), Mega Bundle (41%) |
| **Premium Bundle** (48 buyers) | Monthly Pass (50%), Value Bundle (46%), Character Pack A (44%) |

**Insight:** High-value buyers are **cross-buyers**. Mega Bundle purchasers buy an average of 4+ other products. This confirms that high-value items act as **anchors** — once a player invests in one, they invest in many. This is a flywheel that the current store layout does nothing to activate.

### 1.8 Geographic & Platform Breakdown

| Country | Users | Revenue | ARPU |
|:---|---:|---:|---:|
| Australia | 51 | $1,147.83 | $22.51 |
| Canada | 40 | $865.12 | $21.63 |
| UK | 47 | $1,007.96 | $21.45 |
| USA | 96 | $1,943.83 | $20.25 |
| UAE | 61 | $1,205.55 | $19.76 |
| India | 236 | $4,632.99 | $19.63 |

| Platform | Users | Revenue | % Rev | ARPU |
|:---|---:|---:|---:|---:|
| Android | 386 | $7,344.66 | 68.0% | $19.03 |
| iOS | 145 | $3,458.62 | 32.0% | **$23.85** |

**Insight:** iOS users have **25% higher ARPU** ($23.85 vs $19.03) despite being only 27% of the user base. iOS users in Canada ($41.14 ARPU) and Australia ($38.81 ARPU) are the highest-value segments. India drives the highest *absolute* revenue ($4,632, 42.9%) due to sheer volume.

---

## Section 2: Build Your Hypotheses

Based on the comprehensive data analysis above, I propose three data-backed hypotheses:

### Hypothesis 1: "The Hidden Revenue Machine"
> **High-value items are severely constrained by store visibility, not by demand.**

**Evidence:**
- The Mega Bundle generates **$57.80 per buyer** but is hidden "one scroll further" with no banner
- It achieved #1 in total revenue ($1,849) with only 37 purchases — the *lowest* in the store
- Only **1.3% of users** make the Mega Bundle their first purchase, despite it having an **85.7% repeat rate**
- The 32 Mega Bundle buyers also bought 4+ other items on average (cross-sell flywheel)

**Implication:** The Mega Bundle's current buyers are highly motivated "whales" who actively hunt for it. There is a massive untapped pool of mid-tier players ($5–20 lifetime spend, 197 users) who would likely purchase if exposed to it during their peak spending window.

### Hypothesis 2: "Cheap First Impressions Kill LTV (Life Time Value)"
> **The store's front-page emphasis on low-price cosmetics ($0.99–$2.99) creates a low-ceiling first impression that suppresses long-term monetization.**

**Evidence:**
- 40.3% of all first purchases are Cosmetic Skins ($0.99 or $2.99)
- Cosmetic Skin first-buyers have the **lowest repeat purchase rates** (36–46%)
- Players who first buy premium items retain at **81–100%** rates
- Cosmetics contribute only **7.0% of total revenue** despite being **31.7% of all transactions**

**Implication:** The current store layout is optimized for easy first conversions (low-price items), but this comes at the cost of long-term player value. Players anchored to $0.99 items are psychologically less likely to upgrade to $19.99+ bundles.

### Hypothesis 3: "The 2–7 Day Golden Window is Untapped"
> **The Day 2–7 post-install window is the highest-value monetization period, but the store doesn't adapt to capture this cohort.**

**Evidence:**
- Days 2–7 generate **$3,348** (31% of total revenue) — the single highest spending period
- Median time to second purchase is **4 days** (right in this window)
- After Day 30, revenue drops by **55%** (from $2,750 to $1,238)
- Players in this window are "hooked" but the store shows them the same layout as Day 0 players

**Implication:** A time-triggered promotional banner showing premium bundles to Day 2–7 users could capture this peak-engagement window before it closes.

---

## Section 3: Make the Call

### Recommendation: Give the Mega Bundle ($49.99) front-page visibility, with a time-targeted promotional banner during the Day 2–7 window.

**Specifically, I recommend:**
1. **Replace one cosmetic slot** on the front tab with the Mega Bundle
2. **Add a "Limited Time" banner** that displays to players in their Day 2–7 post-install window, featuring the Mega Bundle or Premium Bundle
3. **Create a "Recommended for You" section** that surfaces Character Packs and bundles after a user's first purchase

**Quantified Business Case:**

| Scenario | Calculation | Impact |
|:---|:---|---:|
| **Current state** | 37 purchases × $49.99 = $1,849 | Baseline |
| **Conservative (+30% volume)** | 48 purchases × $49.99 = $2,400 | **+$551/quarter** |
| **Moderate (+60% volume)** | 59 purchases × $49.99 = $2,949 | **+$1,100/quarter** |
| **Aggressive (+100% volume)** | 74 purchases × $49.99 = $3,699 | **+$1,850/quarter** |

Even a **conservative 30% increase** in Mega Bundle volume (+11 sales) would add $551, which is more than the *total revenue* from all 179 Cosmetic Skin - Common purchases ($177.21). Replacing one cosmetic slot with the Mega Bundle is a clear positive-EV trade.

**Supporting Evidence:**
- Mega Bundle buyers are the store's best customers: $57.80 Rev/Buyer, 85.7% repeat rate, 50% cross-buy rate
- iOS users (ARPU $23.85) and specific geographies (Australia/Canada, ARPU $22–$41) represent high-value segments to target
- The "Bundle" category already drives 46.2% of revenue — expanding its visibility amplifies the store's strongest category

---

## Section 4: Stress-Test Your Recommendation

### The Missing Data / Experiment

**Before full rollout, we need to run an A/B test measuring:**

1. **Impression-to-Conversion Rate (CTR)** of the Mega Bundle when placed on the front page vs. its current hidden position
2. **New player conversion rate (Day 0–1)** to check for sticker shock — are Day 0 users less likely to make *any* purchase when they see a $49.99 item prominently?
3. **Cannibalisation rate** — does Mega Bundle front-page placement reduce Cosmetic Skin purchases, or does it create *incremental* revenue?

### Test Design

| Group | Front Tab Layout | Metric |
|:---|:---|:---|
| **Control** (50%) | Current layout (cosmetics prominent) | Overall conv rate, ARPU, Day 0-1 conv |
| **Treatment** (50%) | Mega Bundle replaces one cosmetic slot | Overall conv rate, ARPU, Day 0-1 conv |

**Duration:** 4 weeks minimum (to capture full Day 2–7 and Day 8–30 cohorts)  
**Sample size:** ~500 users per group (based on current acquisition rates)

### Why This Moves My Confidence

The data strongly supports the recommendation, but we don't yet know the **causal mechanism**. Two competing explanations exist:

1. **Supply-constrained demand (bullish):** Mega Bundle buyers *would have bought sooner* if they could find it → front-page placement unlocks latent demand → revenue increases
2. **Self-selecting whales (bearish):** Only pre-committed "whales" buy the Mega Bundle, and they'll dig through any store to find it → front-page placement adds impressions but no conversions → wasted real estate

The A/B test directly distinguishes between these two explanations.

### What Could Make the Recommendation Backfire

1. **"Sticker Shock" for New Players (HIGH RISK):** Placing a $49.99 item directly on the homepage could intimidate Day 0 players who haven't yet experienced the game's value. If new users see an aggressive price and churn before buying the $4.99 Starter Bundle, we'd *lose* the early-game conversion pipeline — which currently generates 29% of revenue. **Mitigation:** Only show the Mega Bundle banner to Day 2+ users, not first-time store visitors.

2. **Cosmetic Revenue Cannibalisation (MEDIUM RISK):** Removing a cosmetic slot might reduce impulse cosmetic purchases. However, even a complete loss of Cosmetic Skin - Common sales ($177 total) is dwarfed by even a marginal increase in Mega Bundle volume. **Mitigation:** Monitor cosmetic purchase rates in the A/B test.

3. **Perception of "Pay-to-Win" (LOW RISK):** Featuring expensive competitive bundles (Character Packs, Mega Bundle) may signal to free players that the game is unfair. **Mitigation:** Frame the Mega Bundle as "value" ("Save 60% vs buying items separately!") rather than competitive advantage.

---

## Appendix: Technical Methodology

### Data Quality
- **1,172 rows** loaded from `hitwicket_store_purchases.csv`
- **0 rows** dropped due to data quality issues (no nulls, no invalid values)
- All price values in USD; no currency conversion needed
- Date range: May 1 – Jul 31, 2026 (3 full months)

### Analysis Performed
1. Item-level revenue and volume rankings
2. Player lifetime spending analysis (bucketed by days since install)
3. Price point analysis
4. Revenue per unique buyer calculation
5. Player spending tier segmentation (Minnow/Dolphin/Whale/Super Whale)
6. First-purchase distribution and repeat purchase rate analysis
7. Cross-sell / basket analysis for high-value items
8. Geographic and platform ARPU breakdown
9. Category-level performance analysis
10. Weekly revenue trend analysis

### Tools Used
- Python 3 (csv, collections modules) for data processing
- matplotlib & seaborn for visualization (see `charts/` directory)

### Files Included in Submission
| File | Description |
|:---|:---|
| `Hitwicket_Data_Project.md` | This submission document |
| `analysis_complete.py` | Complete analysis script (runnable) |
| `generate_charts.py` | Chart generation script |
| `charts/` | Directory with 6 data visualizations |
| `hitwicket_store_purchases - Sheet 1.csv` | Original dataset |

---

## 🛠️ How to Run the Code Locally

If you'd like to clone this repository and run the analysis yourself, follow these steps:

### Prerequisites
Make sure you have Python 3.9+ installed. The project relies on the following Python libraries:
* `pandas`
* `matplotlib`
* `seaborn`

### Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Ojaswi-Gupta/hit_wicket_assessment.git
   cd hit_wicket_assessment
   ```

2. **Install the required dependencies:**
   ```bash
   pip install pandas matplotlib seaborn
   ```

3. **Run the Data Analysis Script:**
   This will process the CSV and print the formatted metric reports to your terminal.
   ```bash
   python analysis_complete.py
   ```

4. **Generate the Charts:**
   This will recreate all 6 data visualizations and save them in the `charts/` directory.
   ```bash
   python generate_charts.py
   ```
