# 🏗️ Power BI Data Model Architecture & Implementation Guide

## 1. Data Model Overview (Star Schema)

The dataset is structured as an analytical **Star Schema** centered around the core fact table `airbnb_powerbi_data`, surrounded by 4 dimension tables to deliver maximum performance and intuitive slice-and-dice capabilities.

```
          ┌───────────────────────────┐
          │      dim_borough          │
          │ ───────────────────────── │
          │ borough (PK)              │
          │ listing_count             │
          │ centre_lat                │
          │ centre_long               │
          │ avg_borough_price         │
          └─────────────┬─────────────┘
                        │ 1
                        │
                        │ *
          ┌─────────────┴─────────────┐         ┌───────────────────────────┐
          │   airbnb_powerbi_data     │*       1│      dim_room_type        │
          │ ───────────────────────── │─────────┤ ───────────────────────── │
          │ id (PK)                   │         │ room_type (PK)            │
          │ listing_name              │         │ room_category             │
          │ host_id                   │         │ typical_capacity          │
          │ price                     │         │ privacy_level             │
          │ availability_365          │         └───────────────────────────┘
          │ review_rating             │
          │ last_review               │*
          └─────────────┬─────────────┘
                        │
                        │ 1
          ┌─────────────┴─────────────┐         ┌───────────────────────────┐
          │        dim_date           │         │      dim_price_tier       │
          │ ───────────────────────── │         │ ───────────────────────── │
          │ date (PK)                 │         │ price_category (PK)       │
          │ year                      │         │ tier_order                │
          │ quarter                   │         │ min_price                 │
          │ month_name                │         │ max_price                 │
          │ is_weekend                │         │ tier_description          │
          └───────────────────────────┘         └─────────────┬─────────────┘
                                                              │ 1
                                                              │ * (via price_category)
```

---

## 2. Table Relationships & Cardinality

| From Table (Fact) | Foreign Key | To Table (Dim) | Primary Key | Cardinality | Cross Filter Direction |
|-------------------|-------------|----------------|-------------|-------------|------------------------|
| `airbnb_powerbi_data` | `borough` | `dim_borough` | `borough` | Many to One (`*:1`) | Single (`dim_borough` filters Fact) |
| `airbnb_powerbi_data` | `room_type` | `dim_room_type` | `room_type` | Many to One (`*:1`) | Single (`dim_room_type` filters Fact) |
| `airbnb_powerbi_data` | `last_review` | `dim_date` | `date` | Many to One (`*:1`) | Single (`dim_date` filters Fact) |
| `airbnb_powerbi_data` | `price_category` | `dim_price_tier` | `price_category` | Many to One (`*:1`) | Single (`dim_price_tier` filters Fact) |

---

## 3. Step-by-Step Power BI Setup Instructions

1. **Import Data:**
   - In Power BI Desktop, click **Get Data → Text/CSV**.
   - Select `04_PowerBI_Analysis/airbnb_powerbi_data.csv`.
   - Repeat for `dim_borough.csv`, `dim_room_type.csv`, `dim_date.csv`, and `dim_price_tier.csv`.

2. **Verify Data Types:**
   - `id`, `host_id`: Integer / Text
   - `price`, `service_fee`, `total_cost`: Fixed Decimal Number (`$`)
   - `availability_365`, `num_reviews`, `minimum_nights`: Whole Number
   - `review_rating`: Decimal Number
   - `last_review`: Date

3. **Configure Sort By Columns:**
   - In `dim_date`: Select `month_name` → **Column tools → Sort by column → `month`**.
   - In `dim_date`: Select `day_name` → **Sort by column → `day_of_week`**.
   - In `dim_price_tier`: Select `price_category` → **Sort by column → `tier_order`**.

4. **Mark as Date Table:**
   - Right-click `dim_date` → **Mark as date table** → select `date`.

5. **Create Measures Table:**
   - Click **Enter Data** → name table `_Measures`.
   - Copy DAX measures from `04_PowerBI_Analysis/02_measures/dax_measures.txt`.
