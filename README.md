# Hitwicket DataSet Analysis

> **Mobile Gaming In-App Store Monetization, Player Retention & Experimentation Case Study**

**Author:** Ojaswi Gupta  
**Role Focus:** Data Analyst / Product Analytics  
**Dataset:** `hitwicket_store_purchases - Sheet 1.csv` (1,172 transactions, 531 unique paying users, May–Jul 2026)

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

**Key Finding:** 10.7% of paying users ("Super Whales", $50+ lifetime spend) generate **57.9%** of total revenue. Meanwhile, the store's highest-visibility homepage slots are occupied by low-price cosmetics that drive transaction volume but minimal revenue. This reveals a clear monetization gap: high-LTV anchor items are buried below the fold, and the storefront fails to adapt during the critical Day 2–7 post-install engagement window.

---

## Business Context & Problem Framing

Hitwicket's in-app store sells cosmetic skins, currency packs, character packs, subscriptions, and bundles, with limited prime real estate on the store homepage (front tab vs. second tab vs. one scroll further with no banner). Using 3 months of transaction-level purchase logs, this project evaluates whether current storefront merchandising maximizes player Lifetime Value (LTV) and quantifies the revenue opportunity of re-ranking store placements through cohort, funnel, cross-sell, and A/B experimentation analysis.

---

## 1. Exploratory Data & Cohort Analysis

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

**Critical Observation — The Revenue-Volume Paradox:** There is a near-perfect *inverse correlation* between purchase volume and revenue per buyer. The Mega Bundle is the #1 revenue generator ($1,849.63) and has the highest Revenue per Buyer ($57.80), yet ranks *dead last* in purchase volume (37 purchases). Conversely, cosmetics dominate in volume but contribute the least revenue. This indicates the storefront is currently optimized for *transaction count* rather than *revenue yield*.

### 1.2 Spending Across Player Lifetime

![Spending Lifecycle](./charts/chart_spending_lifecycle.png)

| Lifetime Bucket | Revenue | % of Total | Purchases | Note |
|:---|---:|---:|---:|:---|
| **0 – 1 days** | $3,128.73 | 29.0% | 327 | New player spending |
| **2 – 7 days** | $3,348.41 | **31.0%** | 359 | 🔥 **Peak spending window** |
| **8 – 30 days** | $2,750.83 | 25.5% | 317 | Engaged players |
| **31 – 60 days** | $1,238.64 | 11.5% | 136 | Declining engagement |
| **60+ days** | $336.67 | 3.1% | 33 | Long-term core |

**Insight:** 60% of all revenue ($6,477) occurs within the **first 7 days** post-install. The Day 2–7 window is the single most valuable monetization period. After Day 30, revenue drops steeply (from $2,750 to $1,238), meaning players who have not upgraded to premium items by Day 30 rarely convert later.

### 1.3 Price Point Analysis

| Price | Revenue | Purchases | Items at this Price |
|:---|---:|---:|:---|
| $19.99 | $2,118.94 | 106 | Premium Bundle / Currency Large |
| $49.99 | $1,849.63 | 37 | Mega Bundle |
| $9.99 | $1,778.22 | 178 | Value Bundle / Currency Medium |
| $4.99 | $1,701.59 | 341 | Starter Bundle / Monthly Pass |
| $14.99 | $1,304.13 | 87 | Character Pack A |

**Insight:** The $4.99 price point drives the highest transaction volume (341 purchases), while $19.99 generates the highest revenue ($2,118.94). The $49.99 tier (Mega Bundle alone) earns $1,849.63 from just 37 purchases — an exceptional **$50/transaction** yield.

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

### 1.5 Player Spending Tiers (Pareto Segmentation)

![Player Tiers](./charts/chart_player_tiers.png)

| Tier | Users | % of Users | Revenue | % of Revenue |
|:---|---:|---:|---:|---:|
| Minnow ($0–5) | 226 | 42.6% | $738.61 | 6.8% |
| Dolphin ($5–20) | 197 | 37.1% | $2,179.83 | 20.2% |
| Whale ($20–50) | 51 | 9.6% | $1,628.31 | 15.1% |
| **Super Whale ($50+)** | **57** | **10.7%** | **$6,256.53** | **57.9%** |

**The Pareto Rule in action:** Just 20.3% of users (Whales + Super Whales = 108 users) drive **73.0% of total revenue**, highlighting heavy revenue concentration among high-value spenders.

### 1.6 First Purchase & Retention Funnel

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

**Critical Insight:** Players who start with premium items exhibit 2–3x higher repeat purchase rates (81–100%) than those who start with cosmetics (36–46%). However, **75% of first-time buyers choose low-price items** (cosmetics, starter bundle, monthly pass). The store converts first-timers on low-margin items without surfacing the premium anchor products that drive long-term retention.

### 1.7 Cross-Sell Patterns (Basket Affinity)

| Buyers of… | Also Bought |
|:---|:---|
| **Mega Bundle** (32 buyers) | Character Pack A (50%), Value Bundle (50%), Character Pack B (44%) |
| **Character Pack A** (52 buyers) | Currency Pack Large (50%), Monthly Pass (42%), Value Bundle (42%) |
| **Character Pack B** (34 buyers) | Character Pack A (59%), Currency Pack Large (53%), Mega Bundle (41%) |
| **Premium Bundle** (48 buyers) | Monthly Pass (50%), Value Bundle (46%), Character Pack A (44%) |

**Insight:** High-value buyers are strong **cross-buyers**. Mega Bundle purchasers buy multiple complementary products across categories, confirming that high-value items act as **monetization anchors** that trigger a multi-purchase flywheel.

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

**Insight:** iOS users deliver **25% higher ARPU** ($23.85 vs. $19.03) despite representing 27% of paying users, with Tier-1 iOS markets (Australia and Canada) yielding the highest per-user value. India drives the highest *absolute* revenue ($4,632.99, 42.9%) via user volume.

---

## 2. Behavioral Hypotheses

### Hypothesis 1: "The Hidden Revenue Machine"
> **High-value items are severely constrained by store visibility, not by demand.**

**Evidence:**
- The Mega Bundle generates **$57.80 per buyer** but sits below the fold ("one scroll further") with no banner.
- It ranked #1 in total revenue ($1,849.63) from only 37 purchases — the *lowest* volume in the store.
- Only **1.3% of users** buy the Mega Bundle first, despite an **85.7% repeat purchase rate**.
- Its 32 unique buyers show strong cross-sell affinity across Character Packs and Value Bundles.

**Implication:** Current Mega Bundle buyers are dedicated whales willing to hunt for it. Surfacing it earlier can unlock latent demand among mid-tier Dolphins ($5–$20 spend, 197 users) during peak engagement.

### Hypothesis 2: "Cheap First Impressions Kill LTV (Lifetime Value)"
> **Front-page emphasis on low-price cosmetics ($0.99–$2.99) creates a low-ceiling price anchor that suppresses long-term monetization.**

**Evidence:**
- 40.3% of all first purchases are Cosmetic Skins ($0.99 or $2.99).
- Cosmetic Skin first-buyers have the **lowest repeat purchase rates** (36.2%–45.9%).
- Players who first purchase premium items retain at **81.0%–100.0%**.
- Cosmetics contribute only **7.0% of total revenue** despite accounting for **31.7% of all transactions**.

**Implication:** Optimizing the front tab for low-friction $0.99 conversions anchors players to micro-purchases and misses long-term LTV expansion.

### Hypothesis 3: "The Day 2–7 Golden Window is Untapped"
> **The Day 2–7 post-install window is the highest-value monetization period, yet storefront merchandising remains static.**

**Evidence:**
- Days 2–7 generate **$3,348.41** (31.0% of total revenue) — the single highest-spending lifecycle cohort.
- Combined Days 0–7 account for **60.0%** of all revenue, whereas revenue drops **55%** after Day 30 ($2,750.83 to $1,238.64).
- Engaged Day 2–7 users see the exact same static layout as Day 0 installs.

**Implication:** Time-triggered merchandising targeting Day 2–7 players with mid-to-high-tier bundles captures peak purchase intent before retention decay sets in.

---

## 3. Strategic Monetization Recommendation & Business Case

### Recommendation: Promote the Mega Bundle ($49.99) to front-page visibility via a Day 2–7 lifecycle-targeted banner.

**Action Plan:**
1. **Reallocate one cosmetic slot** on the front tab to feature high-LTV bundles.
2. **Deploy a time-targeted "Limited Time" banner** for players in the Day 2–7 post-install window, highlighting the Mega Bundle or Premium Bundle.
3. **Add a post-purchase "Recommended for You" shelf** surfacing Character Packs and bundles immediately after a user's first transaction to trigger the cross-sell flywheel.

**Quantified Business Case:**

| Scenario | Calculation | Quarterly Impact |
|:---|:---|---:|
| **Baseline** | 37 purchases × $49.99 = $1,849.63 | Baseline |
| **Conservative (+30% volume)** | 48 purchases × $49.99 = $2,399.52 | **+$549.89/quarter** |
| **Moderate (+60% volume)** | 59 purchases × $49.99 = $2,949.41 | **+$1,099.78/quarter** |
| **Aggressive (+100% volume)** | 74 purchases × $49.99 = $3,699.26 | **+$1,849.63/quarter** |

Even a **conservative +30% lift** (+11 Mega Bundle sales) adds ~$550, exceeding the *entire* quarterly revenue of all 179 Cosmetic Skin - Common purchases ($177.21) by over 3× — making the slot swap strongly positive-EV.

**Supporting Evidence:**
- Mega Bundle buyers exhibit the store's highest value ($57.80 Rev/Buyer, 85.7% repeat rate, 50% cross-buy rate).
- iOS users ($23.85 ARPU) and Tier-1 geos (Australia $22.51 ARPU, Canada $21.63 ARPU) provide high-intent segments for targeted rollout.
- The "Bundle" category already generates 46.2% of revenue — expanding bundle visibility compounds the store's strongest growth engine.

---

## 4. Experimentation & Risk Assessment (A/B Test Design)

### Experiment Objectives

Before full rollout, a controlled A/B test should isolate:
1. **Impression-to-Conversion Rate (CTR → Purchase)** of the Mega Bundle on the front tab vs. below the fold.
2. **Day 0–1 New-Player Conversion Rate (Guardrail Metric)** to detect sticker shock among newly installed users.
3. **Category Cannibalization vs. Incremental Lift** — verifying whether front-tab placement grows net ARPU rather than merely shifting existing spend.

### Test Design

| Variant | Storefront Treatment | Key Metrics |
|:---|:---|:---|
| **Control (50%)** | Existing layout (cosmetics prominent on front tab) | Overall conversion rate, ARPU, Day 0–1 conversion |
| **Treatment (50%)** | Mega Bundle / Day 2+ targeted banner replaces one cosmetic slot | Overall conversion rate, ARPU, Day 0–1 conversion |

- **Duration:** 4 weeks minimum (captures full Day 2–7 and Day 8–30 cohorts)
- **Sample Size:** ~500 paying/active users per arm (aligned with observed quarterly acquisition rate)

### Causal Mechanism Validation

Observational data alone cannot distinguish between two competing causal explanations:
1. **Supply-Constrained Demand (Bullish):** Players would buy the Mega Bundle earlier if discoverable → front-page visibility unlocks latent demand and lifts net revenue.
2. **Self-Selecting Whales (Bearish):** Only pre-committed whales buy $49.99 bundles and will scroll to find them regardless → front-page placement adds impressions without incremental conversions.

The controlled A/B test directly resolves this ambiguity.

### Risk Matrix & Mitigations

| Risk | Severity | Failure Mode | Mitigation |
|:---|:---:|:---|:---|
| **Day 0 "Sticker Shock"** | High | Seeing a $49.99 offer on Day 0 intimidates new players and hurts the $4.99 Starter Bundle pipeline (29% of revenue). | Gate the Mega Bundle banner to **Day 2+ users** only; keep Day 0–1 focused on Starter/Value bundles. |
| **Cosmetic Cannibalization** | Medium | Removing a cosmetic slot reduces impulse micro-transactions. | Even 100% loss of Common Skins ($177.21) is outweighed by +4 Mega Bundle sales; monitor net ARPU in-test. |
| **Pay-to-Win Perception** | Low | Prominent high-price packs signal unfair progression to free-to-play users. | Frame bundles around **value savings** ("Save 60% vs. individual items") rather than competitive power. |

---

## 5. System & Pipeline Architecture

```mermaid
flowchart LR
    A["Raw CSV Logs<br/>(1,172 IAP rows)"] --> B["Ingestion & Validation<br/>csv.DictReader + Type Casting"]
    B --> C["Core Analytics Engine<br/>(analysis_complete.py)"]
    B --> D["Visualization Pipeline<br/>(generate_charts.py)"]
    C --> C1["Item & Price Rankings"]
    C --> C2["Lifecycle & Tier Segmentation"]
    C --> C3["First-Purchase Funnel & Cross-Sell"]
    C --> C4["Geo & Platform ARPU"]
    D --> D1["Pandas GroupBy &<br/>ISO Week Resampling"]
    D1 --> D2["NumPy OLS Trendline &<br/>Matplotlib / Seaborn (Agg)"]
    D2 --> E["6 Static PNG Charts<br/>(charts/*.png)"]
    C1 & C2 & C3 & C4 --> F["Executive Report &<br/>Experimentation Spec (README.md)"]
    E --> F
```

The project follows a **decoupled two-pipeline architecture**:
1. **Deterministic Core Analytics Engine (`analysis_complete.py`):** Processes raw transaction logs using Python's standard library (`csv`, `collections`) with zero third-party runtime dependencies, printing audited metric tables to stdout.
2. **Vectorized Visualization Pipeline (`generate_charts.py`):** Uses `pandas`, `numpy`, `matplotlib`, and `seaborn` in headless mode (`Agg`) to compute cohort aggregations, linear regression trendlines, and export publication-grade PNG charts at 150 DPI.

---

## 6. Tech Stack & Tooling Rationale

| Layer | Technology | Purpose & Engineering Rationale |
|:---|:---|:---|
| **Language** | Python 3.11 | Reproducible scripting across both core ETL logic and statistical plotting. |
| **Core Data Processing** | `csv.DictReader`, `collections.defaultdict`, `collections.Counter`, `set` | Schema-safe streaming ingestion by column name; O(1) dictionary aggregation; exact distinct-user tracking via `set()` without external dependency overhead. |
| **Tabular & Time-Series** | `pandas`, `numpy` | Vectorized `groupby()`, `reindex()` cohort ordering, ISO week resampling (`isocalendar` / `%Y-W%V`), and OLS trend fitting (`np.polyfit`). |
| **Visualization** | `matplotlib` (`Agg`), `seaborn` | Clean `whitegrid` styling, dual-axis (`twinx()`) plots, donut charts (`wedgeprops`), and continuous `RdYlGn` color mapping; `Agg` enables headless execution in servers/CI. |
| **Version Control** | Git & GitHub | Reproducible commit history, embedded visual reporting in `README.md`. |

---

## 7. Data Schema & Engineered Features

### Input Dataset (`hitwicket_store_purchases - Sheet 1.csv`)
- **Row count:** 1,172 purchase events (0 nulls or malformed rows dropped during ingestion).
- **Granularity:** One row per completed in-app purchase (USD).

| Column | Type | Description |
|:---|:---|:---|
| `purchase_id` | `string` | Unique transaction identifier (e.g., `PU100787`) |
| `user_id` | `string` | Unique player identifier (e.g., `U0591`, 531 distinct users) |
| `install_date` | `date` | Player app install date (`YYYY-MM-DD`) |
| `purchase_date` | `date` | Transaction date (`2026-05-01` to `2026-07-31`) |
| `days_since_install` | `int` | Player age in days at time of purchase |
| `item_name` | `string` | Store SKU name (11 distinct items) |
| `item_category` | `string` | Store category (`Bundle`, `Character Pack`, `Currency`, `Subscription`, `Cosmetic`) |
| `price_usd` | `float` | Transaction price in USD |
| `country` | `string` | Player country (India, USA, UAE, Australia, UK, Canada) |
| `platform` | `string` | Client OS (`Android`, `iOS`) |

### Engineered Analytical Features
- **`lifetime_bucket`:** Maps `days_since_install` into 5 lifecycle cohorts (`0-1`, `2-7`, `8-30`, `31-60`, `60+` days) to capture monetization decay.
- **`spending_tier`:** Aggregates user-level lifetime spend into `Minnow ($0-5)`, `Dolphin ($5-20)`, `Whale ($20-50)`, and `Super Whale ($50+)` to measure Pareto concentration.
- **`rev_per_buyer`:** Computes `sum(price_usd) / count(distinct user_id)` per SKU to expose high-yield items masked by low purchase counts.
- **`is_repeat`:** Flags whether a user's total transaction count `> 1`, keyed to their chronological first purchase (`sort_values(['user_id', 'days_since_install'])`).
- **`year_week`:** Converts `purchase_date` to ISO year-week (`%Y-W%V`) for time-series trend regression.

---

## 8. Key Engineering & Analytical Design Decisions

1. **Pure-Python Engine vs. Pandas Separation:** Implementing the core metric engine (`analysis_complete.py`) strictly with Python's standard library proves algorithmic fluency with hash maps, sets, and sorting keys while ensuring the audit script runs in any bare Python 3 environment; `pandas` is reserved for `generate_charts.py` where vectorized resampling and Matplotlib integration add leverage.
2. **Distinct Buyer Deduplication (`set()`):** Calculating `Rev/Buyer` using `len(set(user_ids))` instead of transaction count prevents repeat purchasers from artificially depressing per-buyer yield—critical for separating high-volume/low-ARPU cosmetics from anchor bundles.
3. **Dual-Axis Lifecycle Plot (`ax1.twinx()`):** Revenue ($337–$3,348) and purchase counts (33–359) differ by an order of magnitude; pairing them on synchronized twin Y-axes reveals how Day 2–7 outperforms Day 0–1 on *both* volume and revenue simultaneously.
4. **Pareto Donut Contrast (`wedgeprops(width=0.6)`):** Rendering `% of Users` and `% of Revenue` side by side as donut charts visually highlights the 10.7% vs. 57.9% Super Whale skew far more effectively than stacked tables alone.
5. **Linear Trend Estimation (`np.polyfit`) & Semantic Colormaps (`RdYlGn`):** Overlaying a degree-1 polynomial trendline quantifies steady weekly revenue growth, while normalizing repeat-purchase rates across a red-to-green gradient instantly flags retention-driving SKUs vs. churn-prone cosmetics.
6. **Chronological Tie-Breaking for First Purchase:** Sorting transactions by `(user_id, days_since_install)` ensures each player's true entry SKU is identified before computing repeat-purchase conversion and cross-sell basket co-occurrence.

---

## 9. Repository Structure

```text
hit_wicket_dataset_analysis/
├── README.md                               # Full analytical report, architecture & documentation
├── analysis_complete.py                    # Core Python analytics engine (10-dimension audit)
├── analysis.py                             # Initial exploratory script (Section 1 baseline)
├── generate_charts.py                      # Headless Matplotlib/Seaborn visualization pipeline
├── requirements.txt                        # Python visualization dependencies
├── hitwicket_store_purchases - Sheet 1.csv # Raw 3-month IAP transaction dataset (1,172 rows)
└── charts/                                 # Exported 150-DPI visual artifacts
    ├── chart_weekly_trend.png
    ├── chart_revenue_by_item.png
    ├── chart_spending_lifecycle.png
    ├── chart_player_tiers.png
    ├── chart_first_purchase.png
    └── chart_repeat_rate.png
```

---

## 10. How to Run Locally

### Prerequisites
- Python 3.9+ (developed and verified on Python 3.11)

### Setup & Execution

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Ojaswi-Gupta/hit_wicket_dataset_analysis.git
   cd hit_wicket_dataset_analysis
   ```

2. **Install dependencies (required only for chart generation):**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Core Data Analysis Script:**
   Processes the CSV using Python's standard library and prints all metric tables to the terminal.
   ```bash
   python3 analysis_complete.py
   ```

4. **Regenerate All Visualizations:**
   Rebuilds all 6 PNG charts into `charts/` using the headless `Agg` backend.
   ```bash
   python3 generate_charts.py
   ```
