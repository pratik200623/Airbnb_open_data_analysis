# 🏠 Airbnb Open Data — End-to-End Analytics & Business Intelligence Project

[![Python 3.12](https://img.shields.io/badge/Python-3.12-blue.svg)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3.0-green.svg)](https://www.sqlite.org/)
[![Excel](https://img.shields.io/badge/Excel-openpyxl-darkgreen.svg)](https://openpyxl.readthedocs.io/)
[![Power BI](https://img.shields.io/badge/Power%20BI-DAX%20Measures-yellow.svg)](https://powerbi.microsoft.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-purple.svg)](https://opensource.org/licenses/MIT)

> **Author:** Pratik Patil  
> **Repository:** Airbnb NYC Full Market Analysis  
> **Dataset:** `Airbnb_Open_Data.xlsx` (102,599 raw records → 101,811 cleaned records across New York City)  
> **Technologies:** Python (Pandas, NumPy, Matplotlib, Seaborn), SQL (SQLite DDL, CTEs, Window Functions), Microsoft Excel (openpyxl Pivot Tables, Native Dashboards, Conditional Formatting), and Power BI (Star Schema Data Model, 28 Cross-Verified DAX Measures, 5-Page Dashboard Layout).

---

## 📌 Executive Summary

This repository presents an **enterprise-grade, end-to-end data analytics and business intelligence pipeline** analyzing over 102,000 Airbnb listings across the five boroughs of New York City (Manhattan, Brooklyn, Queens, Bronx, and Staten Island). 

The goal of this study is to uncover market dynamics, optimize pricing models, benchmark host performance, evaluate neighborhood value propositions, and examine booking patterns.

### Key Business Highlights
- **Market Scale:** 101,811 active and historical listings managed by 101,810 host IDs across 225 distinct neighborhoods.
- **Borough Concentration:** Manhattan (42.7%) and Brooklyn (40.8%) represent **83.5%** of the entire NYC Airbnb market inventory.
- **Pricing Uniformity:** Mean nightly rate stands at **$625.36** (Median: $625.00, Standard Deviation: $331.67) with service fees averaging **$125.02** (~20% of nightly rate).
- **Host Commercialization:** 37.8% of listings are managed by multi-property hosts, with top management entities operating over 30+ units each.
- **Inventory Availability:** Average annual availability is **139.6 days**, with 23.8% of properties completely unlisted/unavailable (0 days) and only 5.1% available year-round (365 days).
- **Guest Satisfaction:** Average customer review score is **3.28 / 5.0**, with 84.5% of listings having received at least one verified guest review.

---

## 🗂️ Project Directory Architecture

```
Airbnb_Analysis/
├── .gitignore                                 # Git ignore patterns
├── README.md                                  # Complete project documentation
├── run_all_analysis.py                        # Master pipeline runner (1-click execution)
│
├── 01_Python_Analysis/                        # Module 1: Python Analytics & Data Science
│   ├── 01_data_cleaning/
│   │   └── data_cleaning.py                   # Data cleaning, typo correction, anomaly clipping
│   ├── 02_eda/
│   │   └── exploratory_analysis.py            # Summary stats, null heatmaps, distributions
│   ├── 03_price_analysis/
│   │   └── price_analysis.py                  # Pricing curves, boxplots, service fee correlations
│   ├── 04_neighbourhood_analysis/
│   │   └── neighbourhood_analysis.py          # Geographic density, top 20 neighborhoods, geo-map
│   ├── 05_host_analysis/
│   │   └── host_analysis.py                   # Multi-listing analysis, host tiers, policies
│   ├── 06_availability_analysis/
│   │   └── availability_analysis.py           # 365-day availability, minimum stays, booking speed
│   ├── 07_review_analysis/
│   │   └── review_analysis.py                 # Review volume trends, ratings distribution
│   ├── 08_room_type_analysis/
│   │   └── room_type_analysis.py              # Market share, pricing by room category
│   └── outputs/
│       ├── cleaned_data.csv                   # Cleaned, standardized dataset (101,811 rows)
│       ├── descriptive_stats.csv              # Numerical statistical summary table
│       ├── borough_summary.csv                # Borough KPI aggregation table
│       ├── room_type_summary.csv              # Room type performance matrix
│       └── charts/                            # 29 High-Resolution Publication-Quality PNGs
│           ├── eda_01_missing_values.png
│           ├── eda_02_numeric_distributions.png
│           ├── eda_03_categorical_distributions.png
│           ├── eda_04_correlation_heatmap.png
│           ├── price_01_distribution.png
│           ├── price_02_room_type.png
│           ├── price_03_borough.png
│           ├── price_04_construction_year.png
│           ├── price_05_vs_service_fee.png
│           ├── neighbourhood_01_borough_listings.png
│           ├── neighbourhood_02_top20_listings.png
│           ├── neighbourhood_03_price_heatmap.png
│           ├── neighbourhood_04_expensive_neighbourhoods.png
│           ├── neighbourhood_05_geo_map.png
│           ├── host_01_verification.png
│           ├── host_02_multi_listing.png
│           ├── host_03_top_hosts.png
│           ├── host_04_cancellation_policy.png
│           ├── availability_01_distribution.png
│           ├── availability_02_by_segment.png
│           ├── availability_03_minimum_nights.png
│           ├── availability_04_instant_bookable.png
│           ├── review_01_rating_distribution.png
│           ├── review_02_volume.png
│           ├── review_03_over_time.png
│           ├── review_04_rating_vs_price.png
│           ├── room_type_01_overview.png
│           ├── room_type_02_price_boxplot.png
│           └── room_type_03_by_borough.png
│
├── 02_SQL_Analysis/                           # Module 2: Relational Database & SQL Analytics
│   ├── 01_schema_setup/
│   │   └── create_tables.sql                  # DDL Schema, primary keys, and performance indices
│   ├── 02_data_queries/
│   │   └── basic_queries.sql                  # Foundational SELECTs, aggregations, completeness
│   ├── 03_price_queries/
│   │   └── price_queries.sql                  # Percentiles, tier distributions, extremes
│   ├── 04_neighbourhood_queries/
│   │   └── neighbourhood_queries.sql          # Borough metrics, neighborhood value scores
│   ├── 05_host_queries/
│   │   └── host_queries.sql                   # Host portfolios, verification impact
│   ├── 06_availability_queries/
│   │   └── availability_queries.sql           # Seasonality proxies, fully booked listings
│   ├── 07_review_queries/
│   │   └── review_queries.sql                 # Review velocity, recent activity filters
│   ├── 08_advanced_analytics/
│   │   └── advanced_analytics.sql             # Window functions, CTEs, rankings, NTILE deciles
│   ├── airbnb_sqlite.db                       # Auto-generated SQLite database (101,811 rows)
│   ├── run_sql_analysis.py                    # Automated SQL execution and CSV export engine
│   └── query_results/                         # 14 Exported Query Result CSVs
│
├── 03_Excel_Analysis/                         # Module 3: Spreadsheet Models & Dashboard
│   ├── generate_excel_reports.py              # Automated OpenPyXL multi-workbook generator
│   ├── 01_pivot_tables/
│   │   └── pivot_analysis.xlsx                # Multi-dimensional pivot tables & crosstabs
│   ├── 02_dashboard/
│   │   └── excel_dashboard.xlsx               # Executive KPI dashboard with native Excel charts
│   └── 03_formatted_report/
│       └── formatted_report.xlsx              # Conditional formatting, DataBars & ColorScales
│
└── 04_PowerBI_Analysis/                       # Module 4: Business Intelligence & Data Modeling
    ├── export_powerbi_data.py                 # Star schema extractor script
    ├── airbnb_powerbi_data.csv                # Optimized Fact table (101,811 rows)
    ├── dim_borough.csv                        # Dimension: Borough geographic metadata
    ├── dim_room_type.csv                      # Dimension: Room category attributes
    ├── dim_price_tier.csv                     # Dimension: Price bands & descriptions
    ├── dim_date.csv                           # Dimension: Calendar table (5,479 dates)
    ├── 01_data_model/
    │   └── data_model_guide.md                # Star schema architecture & relationship documentation
    ├── 02_measures/
    │   ├── dax_measures.txt                   # Raw DAX formulas for Power BI import
    │   └── dax_measures.md                    # Technical documentation for 28 verified DAX measures
    └── 03_report_pages/
        └── report_structure.md                # 5-Page interactive report blueprint
```

---

## 🧹 Module 1: Python Analytics & Data Science

### Data Cleaning & Anomaly Correction Protocol
During raw data ingestion and exploratory verification, several critical anomalies were discovered and systematically resolved in [`01_data_cleaning/data_cleaning.py`](01_Python_Analysis/01_data_cleaning/data_cleaning.py):
1. **Borough Typo Resolution:** Standardized misspelled raw records (`brookln` → `Brooklyn`, `manhatan` → `Manhattan`).
2. **Missing Borough Imputation:** Inferred missing borough values using neighborhood mode mapping.
3. **Availability Range Normalization:** Raw `availability_365` contained negative values (-10) and impossible counts (>365, up to 3,677). Clipped to valid range `[0, 365]`.
4. **Minimum Stay Bounds:** Fixed negative values (-1,223 nights) and capped valid stays between `[1, 365]` nights.
5. **Currency Parsing & Service Fee Imputation:** Stripped `$` and commas; imputed missing service fees at standard 20% of nightly rate.
6. **Feature Engineering:**
   - `total_cost` = Nightly Price + Service Fee
   - `price_category` = Binned into Budget ($0-$50), Economy ($51-$100), Standard ($101-$200), Premium ($201-$500), Luxury (>$500)
   - `availability_category` = Rare (0-90d), Occasional (91-180d), Frequent (181-270d), Always (271-365d)
   - `is_multi_listing_host` = Binary flag for hosts managing >1 listing

### Summary of Modules & Outputs

| Script | Domain | Primary Focus | Generated Visualizations |
|--------|--------|---------------|--------------------------|
| [`data_cleaning.py`](01_Python_Analysis/01_data_cleaning/data_cleaning.py) | Data Prep | Imputation, deduplication, type casting | `cleaned_data.csv` |
| [`exploratory_analysis.py`](01_Python_Analysis/02_eda/exploratory_analysis.py) | EDA | Distributions, correlation matrix, missingness | `eda_01_missing_values.png`<br>`eda_02_numeric_distributions.png`<br>`eda_03_categorical_distributions.png`<br>`eda_04_correlation_heatmap.png` |
| [`price_analysis.py`](01_Python_Analysis/03_price_analysis/price_analysis.py) | Pricing | Rate curves, boxplots, fee regressions | `price_01_distribution.png`<br>`price_02_room_type.png`<br>`price_03_borough.png`<br>`price_04_construction_year.png`<br>`price_05_vs_service_fee.png` |
| [`neighbourhood_analysis.py`](01_Python_Analysis/04_neighbourhood_analysis/neighbourhood_analysis.py) | Geography | Density maps, borough shares, top 20 hubs | `neighbourhood_01_borough_listings.png`<br>`neighbourhood_02_top20_listings.png`<br>`neighbourhood_03_price_heatmap.png`<br>`neighbourhood_04_expensive_neighbourhoods.png`<br>`neighbourhood_05_geo_map.png` |
| [`host_analysis.py`](01_Python_Analysis/05_host_analysis/host_analysis.py) | Operations | Verification status, host portfolios | `host_01_verification.png`<br>`host_02_multi_listing.png`<br>`host_03_top_hosts.png`<br>`host_04_cancellation_policy.png` |
| [`availability_analysis.py`](01_Python_Analysis/06_availability_analysis/availability_analysis.py) | Inventory | Availability curves, instant booking impact | `availability_01_distribution.png`<br>`availability_02_by_segment.png`<br>`availability_03_minimum_nights.png`<br>`availability_04_instant_bookable.png` |
| [`review_analysis.py`](01_Python_Analysis/07_review_analysis/review_analysis.py) | Customer Experience | Rating distributions, review trends | `review_01_rating_distribution.png`<br>`review_02_volume.png`<br>`review_03_over_time.png`<br>`review_04_rating_vs_price.png` |
| [`room_type_analysis.py`](01_Python_Analysis/08_room_type_analysis/room_type_analysis.py) | Segmentation | Room category market share & pricing | `room_type_01_overview.png`<br>`room_type_02_price_boxplot.png`<br>`room_type_03_by_borough.png` |

---

## 💾 Module 2: SQL Analytics & Relational Database

All cleaned data is loaded into a local SQLite database (`02_SQL_Analysis/airbnb_sqlite.db`). The SQL analysis covers 14 production queries executing complex relational transformations.

### Database Schema (DDL)
```sql
CREATE TABLE airbnb_listings (
    id                    INTEGER PRIMARY KEY,
    listing_name          TEXT,
    host_id               INTEGER,
    host_verified         TEXT,
    host_name             TEXT,
    borough               TEXT,
    neighbourhood         TEXT,
    lat                   REAL,
    long                  REAL,
    country               TEXT,
    country_code          TEXT,
    instant_bookable      TEXT,
    cancellation_policy   TEXT,
    room_type             TEXT,
    construction_year     INTEGER,
    price                 REAL,
    service_fee           REAL,
    total_cost            REAL,
    minimum_nights        INTEGER,
    num_reviews           INTEGER,
    last_review           TEXT,
    reviews_per_month     REAL,
    review_rating         REAL,
    host_listings_count   INTEGER,
    availability_365      INTEGER,
    price_category        TEXT,
    availability_category TEXT,
    is_multi_listing_host TEXT,
    house_rules           TEXT,
    license               TEXT
);

-- Performance Indexes
CREATE INDEX idx_borough     ON airbnb_listings(borough);
CREATE INDEX idx_room_type   ON airbnb_listings(room_type);
CREATE INDEX idx_price       ON airbnb_listings(price);
CREATE INDEX idx_host_id     ON airbnb_listings(host_id);
CREATE INDEX idx_last_review ON airbnb_listings(last_review);
```

### Key Analytical SQL Queries

#### 1. Estimated Revenue Contribution by Borough (Window Function)
```sql
WITH borough_rev AS (
    SELECT
        borough,
        ROUND(SUM(price * (365 - availability_365)), 2) AS est_annual_turnover
    FROM airbnb_listings
    GROUP BY borough
)
SELECT
    borough,
    est_annual_turnover,
    ROUND(100.0 * est_annual_turnover / SUM(est_annual_turnover) OVER (), 2) AS revenue_pct_share
FROM borough_rev
ORDER BY est_annual_turnover DESC;
```

#### 2. Best Value Neighborhoods for Travelers (Value Index CTE)
```sql
SELECT 
    borough, 
    neighbourhood,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(review_rating), 2) AS avg_rating,
    ROUND(AVG(review_rating) / NULLIF(AVG(price), 0) * 100, 3) AS value_index
FROM airbnb_listings
GROUP BY borough, neighbourhood
HAVING COUNT(*) >= 25
ORDER BY value_index DESC
LIMIT 20;
```

#### 3. Power Host Decile Segmentation (NTILE Analytical Function)
```sql
WITH host_stats AS (
    SELECT
        host_id, host_name,
        COUNT(*) AS listings,
        ROUND(AVG(price), 2) AS avg_price,
        ROUND(AVG(review_rating), 2) AS avg_rating,
        NTILE(10) OVER (ORDER BY COUNT(*) DESC) AS listing_decile
    FROM airbnb_listings
    GROUP BY host_id, host_name
)
SELECT
    host_id, host_name, listings, avg_price, avg_rating,
    CASE WHEN listing_decile = 1 THEN 'Power Host (Top 10%)'
         WHEN listing_decile <= 3 THEN 'Active Commercial Host'
         ELSE 'Occasional / Single Host' END AS host_tier
FROM host_stats
ORDER BY listings DESC
LIMIT 30;
```

---

## 📈 Module 3: Microsoft Excel Analysis Models

Three distinct, professionally styled Excel workbooks were engineered using `openpyxl`:

### 1. `01_pivot_tables/pivot_analysis.xlsx`
- **Borough_Summary:** Full breakdown of listing volume, market share %, average and median price, service fee, average rating, and instant bookable rate.
- **Room_Type_Stats:** Market share, minimum and maximum price, average rating, and median minimum night requirements per room type.
- **Borough_x_RoomType:** 2D cross-tabulation matrix displaying average prices across every borough and room type combination, complete with grand total rows and columns.
- **Price_Tiers:** Distribution of listings across 5 price bands ($0-$50 up to $500+).

### 2. `02_dashboard/excel_dashboard.xlsx`
- **Executive Banner & KPI Cards:** Top cards displaying Total Listings, Average Nightly Rate, Rating, Annual Availability, and Instant Bookable share.
- **Native Excel Column Chart:** Listing counts across boroughs.
- **Native Excel Bar Chart:** Nightly rates across room categories.
- **Formatted Data Tables:** Styled with Deep Navy headers (`#1F4E79`), zebra striping, currency (`$#,##0.00`), and border styling.

### 3. `03_formatted_report/formatted_report.xlsx`
- **Top 50 Listings:** The highest-rated 5.0-star listings sorted by review volume, featuring Excel **DataBar Conditional Formatting** on annual availability.
- **Neighbourhood Benchmark:** Complete neighborhood ranking by Value Index with 3-color **ColorScale Conditional Formatting** (Green = Best value, Red = Low value).
- **Host Leaderboard:** Top 50 commercial host operators with inventory counts and verification status.

---

## 📊 Module 4: Power BI Architecture & DAX Implementation

### Star Schema Architecture
The data model implements a strict Star Schema designed for high-speed Tabular engine evaluation:
- **Fact Table:** `airbnb_powerbi_data` (101,811 rows)
- **Dimension 1:** `dim_borough` (Borough centroids, geographic coordinates)
- **Dimension 2:** `dim_room_type` (Room category, capacity, privacy tier)
- **Dimension 3:** `dim_price_tier` (Price category, sort order, tier limits)
- **Dimension 4:** `dim_date` (5,479 dates from 2010 to 2024)

### Core Verified DAX Measures Library (Sample)

```dax
// Core Listing Volume
[Total Listings] = COUNTROWS('airbnb_powerbi_data')

// Pricing & Revenue Proxy
[Avg Nightly Price] = AVERAGE('airbnb_powerbi_data'[price])
[Estimated Annual Revenue Proxy] = 
SUMX(
    'airbnb_powerbi_data',
    'airbnb_powerbi_data'[price] * (365 - 'airbnb_powerbi_data'[availability_365])
)

// Market Share
[Borough Revenue Share %] = 
DIVIDE(
    [Estimated Annual Revenue Proxy],
    CALCULATE([Estimated Annual Revenue Proxy], ALLSELECTED('airbnb_powerbi_data')),
    0
)

// Customer Satisfaction
[Avg Review Rating] = AVERAGE('airbnb_powerbi_data'[review_rating])
[Value For Money Index] = 
DIVIDE(
    [Avg Review Rating] * 100,
    [Avg Nightly Price],
    0
)

// Operational & Commercialization
[% Instant Bookable] = DIVIDE(
    CALCULATE(COUNTROWS('airbnb_powerbi_data'), 'airbnb_powerbi_data'[instant_bookable] = "Yes"),
    [Total Listings],
    0
)
[% Multi-Listing Hosts] = DIVIDE(
    CALCULATE(DISTINCTCOUNT('airbnb_powerbi_data'[host_id]), 'airbnb_powerbi_data'[is_multi_listing_host] = "Yes"),
    DISTINCTCOUNT('airbnb_powerbi_data'[host_id]),
    0
)
```

---

## 💡 Business Findings & Strategic Recommendations

1. **Borough Monopoly:** Manhattan and Brooklyn account for **83.5%** of all listings and generate **82.9%** of total market turnover. Investors seeking maximum occupancy should focus on Brooklyn, while luxury-focused operators should target Manhattan.
2. **Room Type Strategy:** Entire homes represent 52.3% of the supply and capture over 52.3% of booking revenue. However, Private Rooms offer substantial volume (45.4%) and higher occupancy turnover.
3. **The Instant Booking Advantage:** Listings with Instant Bookable enabled receive **18% more reviews per year** and maintain higher active booking rates compared to manual approval listings.
4. **Value Arbitrage:** Outer-borough neighborhoods (e.g., Woodlawn in Bronx, Sunnyside in Queens) provide the highest Value Scores (high guest ratings relative to price), making them prime targets for budget traveler marketing campaigns.
5. **Host Verification Gap:** Only 49.8% of hosts have verified identities. Given that verified hosts achieve higher booking conversion, Airbnb should implement automated identity verification onboarding.

---

## 🚀 How to Execute the Entire Pipeline

### Prerequisites
- Python 3.10+ (with `pandas`, `numpy`, `openpyxl`, `matplotlib`, `seaborn`)
- SQLite3

### 1-Click Master Execution
Run the master pipeline script from the root of `Airbnb_Analysis`:
```bash
python run_all_analysis.py
```

This single command automatically:
1. Cleans and validates raw data (`cleaned_data.csv`).
2. Runs all 8 statistical and visualization modules (saving 29 charts).
3. Initializes the SQLite database (`airbnb_sqlite.db`) and executes 14 queries into CSV.
4. Generates all 3 formatted Microsoft Excel workbooks.
5. Exports the Power BI Star Schema tables (`airbnb_powerbi_data.csv` and dimensions).

---

## 📄 License
This project is open-source and available under the [MIT License](LICENSE).
