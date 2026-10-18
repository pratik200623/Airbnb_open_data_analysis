-- ============================================================
--  Airbnb Open Data — Neighbourhood Queries
--  File   : 02_SQL_Analysis/04_neighbourhood_queries/neighbourhood_queries.sql
--  Author : Pratik Patil
--  Purpose: Borough and neighbourhood-level analysis
-- ============================================================

-- 1. Full borough summary
SELECT
    borough,
    COUNT(*)                          AS total_listings,
    COUNT(DISTINCT neighbourhood)     AS total_neighbourhoods,
    ROUND(AVG(price), 2)             AS avg_price,
    ROUND(AVG(availability_365), 1)  AS avg_availability,
    ROUND(AVG(review_rating), 2)     AS avg_rating,
    SUM(CASE WHEN instant_bookable = 'Yes' THEN 1 ELSE 0 END) AS instant_bookable_count
FROM airbnb_listings
GROUP BY borough
ORDER BY total_listings DESC;

-- 2. Top 30 neighbourhoods by listing count
SELECT
    borough,
    neighbourhood,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(review_rating), 2) AS avg_rating
FROM airbnb_listings
GROUP BY borough, neighbourhood
ORDER BY listings DESC
LIMIT 30;

-- 3. Borough × Room type price heatmap
SELECT
    borough,
    room_type,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price
FROM airbnb_listings
GROUP BY borough, room_type
ORDER BY borough, avg_price DESC;

-- 4. Neighbourhood with best value (high rating, low price)
SELECT
    borough,
    neighbourhood,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(review_rating), 2) AS avg_rating,
    ROUND(AVG(review_rating) / NULLIF(AVG(price), 0) * 100, 4) AS value_score
FROM airbnb_listings
GROUP BY borough, neighbourhood
HAVING COUNT(*) >= 20
ORDER BY value_score DESC
LIMIT 20;

-- 5. Geographic density (listings per borough)
SELECT
    borough,
    COUNT(*) AS listings,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS pct
FROM airbnb_listings
GROUP BY borough
ORDER BY listings DESC;

-- 6. Neighbourhood instant bookable rate
SELECT
    neighbourhood,
    COUNT(*) AS total,
    SUM(CASE WHEN instant_bookable = 'Yes' THEN 1 ELSE 0 END) AS instant_count,
    ROUND(100.0 * SUM(CASE WHEN instant_bookable = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) AS instant_pct
FROM airbnb_listings
GROUP BY neighbourhood
HAVING COUNT(*) >= 30
ORDER BY instant_pct DESC
LIMIT 20;
