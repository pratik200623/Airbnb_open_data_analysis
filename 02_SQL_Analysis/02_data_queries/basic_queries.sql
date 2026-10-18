-- ============================================================
--  Airbnb Open Data — Basic Data Queries
--  File   : 02_SQL_Analysis/02_data_queries/basic_queries.sql
--  Author : Pratik Patil
--  Purpose: Fundamental SELECT queries, row counts, samples
-- ============================================================

-- 1. Total number of listings
SELECT COUNT(*) AS total_listings
FROM airbnb_listings;

-- 2. Preview first 10 listings
SELECT id, listing_name, borough, room_type, price, review_rating
FROM airbnb_listings
LIMIT 10;

-- 3. Dataset completeness — count NULLs per column
SELECT
    SUM(CASE WHEN price IS NULL THEN 1 ELSE 0 END)             AS null_price,
    SUM(CASE WHEN host_verified IS NULL THEN 1 ELSE 0 END)     AS null_host_verified,
    SUM(CASE WHEN num_reviews IS NULL THEN 1 ELSE 0 END)       AS null_num_reviews,
    SUM(CASE WHEN review_rating IS NULL THEN 1 ELSE 0 END)     AS null_review_rating,
    SUM(CASE WHEN availability_365 IS NULL THEN 1 ELSE 0 END)  AS null_availability
FROM airbnb_listings;

-- 4. Listing counts per borough
SELECT
    borough,
    COUNT(*) AS listing_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM airbnb_listings), 2) AS pct_share
FROM airbnb_listings
GROUP BY borough
ORDER BY listing_count DESC;

-- 5. Room type breakdown
SELECT
    room_type,
    COUNT(*) AS count,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(MIN(price), 2) AS min_price,
    ROUND(MAX(price), 2) AS max_price
FROM airbnb_listings
GROUP BY room_type
ORDER BY avg_price DESC;

-- 6. Instant bookable breakdown
SELECT
    instant_bookable,
    COUNT(*) AS count,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(availability_365), 1) AS avg_availability
FROM airbnb_listings
GROUP BY instant_bookable;

-- 7. Cancellation policy distribution
SELECT
    cancellation_policy,
    COUNT(*) AS count,
    ROUND(AVG(price), 2) AS avg_price
FROM airbnb_listings
GROUP BY cancellation_policy
ORDER BY count DESC;

-- 8. Price category distribution
SELECT
    price_category,
    COUNT(*) AS count,
    ROUND(AVG(price), 2) AS avg_price
FROM airbnb_listings
WHERE price_category IS NOT NULL
GROUP BY price_category
ORDER BY avg_price;
