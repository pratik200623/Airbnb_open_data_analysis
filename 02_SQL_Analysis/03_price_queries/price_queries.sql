-- ============================================================
--  Airbnb Open Data — Price Queries
--  File   : 02_SQL_Analysis/03_price_queries/price_queries.sql
--  Author : Pratik Patil
--  Purpose: Detailed price analysis — stats, ranges, rankings
-- ============================================================

-- 1. Global price statistics
SELECT
    ROUND(AVG(price), 2)                         AS avg_price,
    ROUND(MIN(price), 2)                         AS min_price,
    ROUND(MAX(price), 2)                         AS max_price,
    ROUND(AVG(service_fee), 2)                   AS avg_service_fee,
    ROUND(AVG(total_cost), 2)                    AS avg_total_cost
FROM airbnb_listings;

-- 2. Average price per borough (sorted highest → lowest)
SELECT
    borough,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(MIN(price), 2) AS min_price,
    ROUND(MAX(price), 2) AS max_price
FROM airbnb_listings
GROUP BY borough
ORDER BY avg_price DESC;

-- 3. Average price per room type
SELECT
    room_type,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(service_fee), 2) AS avg_fee,
    ROUND(AVG(total_cost), 2) AS avg_total
FROM airbnb_listings
GROUP BY room_type
ORDER BY avg_price DESC;

-- 4. Price percentiles (approximated in SQLite)
SELECT
    MIN(price) AS p0,
    (SELECT price FROM airbnb_listings ORDER BY price LIMIT 1 OFFSET (SELECT COUNT(*)/4 FROM airbnb_listings))   AS p25,
    (SELECT price FROM airbnb_listings ORDER BY price LIMIT 1 OFFSET (SELECT COUNT(*)/2 FROM airbnb_listings))   AS p50_median,
    (SELECT price FROM airbnb_listings ORDER BY price LIMIT 1 OFFSET (SELECT COUNT()*3/4 FROM airbnb_listings))  AS p75,
    MAX(price) AS p100
FROM airbnb_listings;

-- 5. Most expensive neighbourhoods (min 20 listings)
SELECT
    borough,
    neighbourhood,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price
FROM airbnb_listings
GROUP BY borough, neighbourhood
HAVING COUNT(*) >= 20
ORDER BY avg_price DESC
LIMIT 20;

-- 6. Cheapest neighbourhoods (min 20 listings)
SELECT
    borough,
    neighbourhood,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price
FROM airbnb_listings
GROUP BY borough, neighbourhood
HAVING COUNT(*) >= 20
ORDER BY avg_price ASC
LIMIT 20;

-- 7. Price by construction year (trend)
SELECT
    construction_year,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price
FROM airbnb_listings
WHERE construction_year BETWEEN 1900 AND 2023
GROUP BY construction_year
HAVING COUNT(*) >= 30
ORDER BY construction_year;

-- 8. High-value listings (price > $500)
SELECT
    id, listing_name, borough, room_type, price, service_fee,
    review_rating, availability_365
FROM airbnb_listings
WHERE price > 500
ORDER BY price DESC
LIMIT 25;
