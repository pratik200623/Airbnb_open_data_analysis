-- ============================================================
--  Airbnb Open Data — SQL Schema Setup
--  File   : 02_SQL_Analysis/01_schema_setup/create_tables.sql
--  Author : Pratik Patil
--  Purpose: DDL for the airbnb_listings table (SQLite syntax)
--  DB     : airbnb_sqlite.db
-- ============================================================

-- Drop existing table (clean re-run)
DROP TABLE IF EXISTS airbnb_listings;

-- Main listings table
CREATE TABLE airbnb_listings (
    id                        INTEGER PRIMARY KEY,
    listing_name              TEXT,
    host_id                   INTEGER,
    host_verified             TEXT,
    host_name                 TEXT,
    borough                   TEXT,
    neighbourhood             TEXT,
    lat                       REAL,
    long                      REAL,
    country                   TEXT,
    country_code              TEXT,
    instant_bookable          TEXT,
    cancellation_policy       TEXT,
    room_type                 TEXT,
    construction_year         INTEGER,
    price                     REAL,
    service_fee               REAL,
    total_cost                REAL,
    minimum_nights            INTEGER,
    num_reviews               INTEGER,
    last_review               TEXT,
    reviews_per_month         REAL,
    review_rating             REAL,
    host_listings_count       INTEGER,
    availability_365          INTEGER,
    price_category            TEXT,
    availability_category     TEXT,
    is_multi_listing_host     TEXT,
    house_rules               TEXT,
    license                   TEXT
);

-- Index for performance
CREATE INDEX IF NOT EXISTS idx_borough     ON airbnb_listings(borough);
CREATE INDEX IF NOT EXISTS idx_room_type   ON airbnb_listings(room_type);
CREATE INDEX IF NOT EXISTS idx_price       ON airbnb_listings(price);
CREATE INDEX IF NOT EXISTS idx_host_id     ON airbnb_listings(host_id);
CREATE INDEX IF NOT EXISTS idx_last_review ON airbnb_listings(last_review);
