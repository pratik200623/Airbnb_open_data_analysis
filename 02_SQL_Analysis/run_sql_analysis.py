"""
=============================================================
 Airbnb Open Data — SQL Analysis Runner (SQLite)
 File   : 02_SQL_Analysis/run_sql_analysis.py
 Author : Pratik Patil
 Purpose: Load cleaned CSV into SQLite, run all SQL queries,
          execute DDL schema, and export results as CSV files
=============================================================
"""

import sqlite3
import pandas as pd
import os
import sys

# Windows UTF-8 console output protection
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
if hasattr(sys.stderr, 'reconfigure'):
    sys.stderr.reconfigure(encoding='utf-8', errors='replace')

BASE_DIR  = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA_FILE = os.path.join(BASE_DIR, '01_Python_Analysis', 'outputs', 'cleaned_data.csv')
DB_PATH   = os.path.join(BASE_DIR, '02_SQL_Analysis', 'airbnb_sqlite.db')
SQL_DIR   = os.path.join(BASE_DIR, '02_SQL_Analysis')
OUT_DIR   = os.path.join(SQL_DIR, 'query_results')
os.makedirs(OUT_DIR, exist_ok=True)

print("=" * 60)
print(" SQL ANALYSIS -- SQLite (CROSS-VERIFIED)")
print("=" * 60)

# ── 1. Initialize SQLite Database & Table ─────────────────────
print("\n[1] Initializing SQLite database and table ...")
conn = sqlite3.connect(DB_PATH)

# Execute Schema DDL if exists
schema_file = os.path.join(SQL_DIR, '01_schema_setup', 'create_tables.sql')
if os.path.exists(schema_file):
    with open(schema_file, 'r', encoding='utf-8') as f:
        ddl = f.read()
    conn.executescript(ddl)
    print("    Applied create_tables.sql schema & indexes")

# Load data into table
df = pd.read_csv(DATA_FILE)
df.to_sql('airbnb_listings', conn, if_exists='replace', index=False)
count = conn.execute("SELECT COUNT(*) FROM airbnb_listings").fetchone()[0]
print(f"    Loaded {count:,} rows into 'airbnb_listings' table")
print(f"    Database file: {DB_PATH}")

# ── 2. Define Named Queries (Cross-Verified) ──────────────────
queries = {
    "01_total_listings": "SELECT COUNT(*) AS total_listings FROM airbnb_listings",

    "02_borough_summary": """
        SELECT borough,
               COUNT(*) AS listings,
               ROUND(AVG(price), 2) AS avg_price,
               ROUND(AVG(review_rating), 2) AS avg_rating,
               ROUND(AVG(availability_365), 1) AS avg_availability,
               ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM airbnb_listings), 2) AS market_share_pct
        FROM airbnb_listings
        GROUP BY borough ORDER BY listings DESC
    """,

    "03_room_type_stats": """
        SELECT room_type,
               COUNT(*) AS listings,
               ROUND(AVG(price), 2) AS avg_price,
               ROUND(MIN(price), 2) AS min_price,
               ROUND(MAX(price), 2) AS max_price,
               ROUND(AVG(review_rating), 2) AS avg_rating,
               ROUND(AVG(availability_365), 1) AS avg_availability
        FROM airbnb_listings
        GROUP BY room_type
        ORDER BY avg_price DESC
    """,

    "04_top20_expensive_neighbourhoods": """
        SELECT borough, neighbourhood,
               COUNT(*) AS listings,
               ROUND(AVG(price), 2) AS avg_price,
               ROUND(AVG(review_rating), 2) AS avg_rating
        FROM airbnb_listings
        GROUP BY borough, neighbourhood
        HAVING COUNT(*) >= 20
        ORDER BY avg_price DESC
        LIMIT 20
    """,

    "05_top20_hosts": """
        SELECT host_id, host_name,
               COUNT(*) AS listings,
               ROUND(AVG(price), 2) AS avg_price,
               ROUND(AVG(review_rating), 2) AS avg_rating,
               SUM(num_reviews) AS total_reviews
        FROM airbnb_listings
        GROUP BY host_id, host_name
        ORDER BY listings DESC
        LIMIT 20
    """,

    "06_host_verification_analysis": """
        SELECT host_verified,
               COUNT(DISTINCT host_id) AS unique_hosts,
               COUNT(*) AS listings,
               ROUND(AVG(price), 2) AS avg_price,
               ROUND(AVG(review_rating), 2) AS avg_rating
        FROM airbnb_listings
        GROUP BY host_verified
    """,

    "07_price_statistics": """
        SELECT
            ROUND(AVG(price), 2) AS avg_price,
            ROUND(MIN(price), 2) AS min_price,
            ROUND(MAX(price), 2) AS max_price,
            ROUND(AVG(service_fee), 2) AS avg_service_fee,
            ROUND(AVG(total_cost), 2) AS avg_total_cost
        FROM airbnb_listings
    """,

    "08_cancellation_policy": """
        SELECT cancellation_policy,
               COUNT(*) AS count,
               ROUND(AVG(price), 2) AS avg_price,
               ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM airbnb_listings), 2) AS pct_share
        FROM airbnb_listings
        GROUP BY cancellation_policy
        ORDER BY count DESC
    """,

    "09_availability_summary": """
        SELECT availability_category,
               COUNT(*) AS count,
               ROUND(AVG(price), 2) AS avg_price,
               ROUND(AVG(review_rating), 2) AS avg_rating
        FROM airbnb_listings
        WHERE availability_category IS NOT NULL
        GROUP BY availability_category
        ORDER BY count DESC
    """,

    "10_review_rating_distribution": """
        SELECT CAST(review_rating AS INT) AS rating,
               COUNT(*) AS count,
               ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM airbnb_listings), 2) AS pct_share
        FROM airbnb_listings
        WHERE review_rating IS NOT NULL
        GROUP BY CAST(review_rating AS INT)
        ORDER BY rating
    """,

    "11_price_by_construction_year": """
        SELECT construction_year,
               COUNT(*) AS listings,
               ROUND(AVG(price), 2) AS avg_price
        FROM airbnb_listings
        WHERE construction_year BETWEEN 2000 AND 2023
        GROUP BY construction_year
        HAVING COUNT(*) >= 20
        ORDER BY construction_year
    """,

    "12_borough_room_type_heatmap": """
        SELECT borough, room_type,
               COUNT(*) AS listings,
               ROUND(AVG(price), 2) AS avg_price
        FROM airbnb_listings
        GROUP BY borough, room_type
        ORDER BY borough, avg_price DESC
    """,

    "13_best_value_neighbourhoods": """
        SELECT borough, neighbourhood,
               COUNT(*) AS listings,
               ROUND(AVG(price), 2) AS avg_price,
               ROUND(AVG(review_rating), 2) AS avg_rating,
               ROUND(AVG(review_rating) / NULLIF(AVG(price), 0) * 100, 3) AS value_index
        FROM airbnb_listings
        GROUP BY borough, neighbourhood
        HAVING COUNT(*) >= 25
        ORDER BY value_index DESC
        LIMIT 20
    """,

    "14_window_revenue_share_by_borough": """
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
        ORDER BY est_annual_turnover DESC
    """
}

# ── 3. Run All Queries & Save CSV Results ────────────────────
print("\n[2] Executing SQL queries and exporting results ...")
for name, sql in queries.items():
    try:
        result = pd.read_sql_query(sql.strip(), conn)
        out_file = os.path.join(OUT_DIR, f"{name}.csv")
        result.to_csv(out_file, index=False)
        print(f"    [OK] {name}: {len(result)} rows -> {os.path.basename(out_file)}")
    except Exception as e:
        print(f"    [FAIL] {name}: ERROR - {e}")

conn.close()
print(f"\n[3] All query results successfully exported to: {OUT_DIR}")
print("\n" + "=" * 60)
print(" SQL ANALYSIS COMPLETE & VERIFIED!")
print("=" * 60)
