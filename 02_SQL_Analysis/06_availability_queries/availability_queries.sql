-- ============================================================
--  Airbnb Open Data — Availability Queries
--  File   : 02_SQL_Analysis/06_availability_queries/availability_queries.sql
--  Author : Pratik Patil
-- ============================================================

-- 1. Availability summary statistics
SELECT
    ROUND(AVG(availability_365), 1)   AS avg_availability,
    MIN(availability_365)              AS min_availability,
    MAX(availability_365)              AS max_availability,
    SUM(CASE WHEN availability_365 = 0   THEN 1 ELSE 0 END) AS fully_booked,
    SUM(CASE WHEN availability_365 = 365 THEN 1 ELSE 0 END) AS always_available,
    SUM(CASE WHEN availability_365 >= 180 THEN 1 ELSE 0 END) AS available_half_year
FROM airbnb_listings;

-- 2. Availability by borough
SELECT
    borough,
    ROUND(AVG(availability_365), 1) AS avg_days,
    SUM(CASE WHEN availability_365 = 0 THEN 1 ELSE 0 END) AS fully_booked_count
FROM airbnb_listings
GROUP BY borough
ORDER BY avg_days DESC;

-- 3. Availability by room type
SELECT
    room_type,
    ROUND(AVG(availability_365), 1) AS avg_days,
    ROUND(AVG(minimum_nights), 1) AS avg_min_nights,
    COUNT(*) AS listings
FROM airbnb_listings
GROUP BY room_type
ORDER BY avg_days DESC;

-- 4. Availability category breakdown
SELECT
    availability_category,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(review_rating), 2) AS avg_rating
FROM airbnb_listings
WHERE availability_category IS NOT NULL
GROUP BY availability_category
ORDER BY CASE
    WHEN availability_category = 'Rare' THEN 1
    WHEN availability_category = 'Occasional' THEN 2
    WHEN availability_category = 'Frequent' THEN 3
    WHEN availability_category = 'Always' THEN 4
END;

-- 5. High-availability listings (good for long-stay)
SELECT
    id, listing_name, borough, room_type, price,
    availability_365, minimum_nights, review_rating
FROM airbnb_listings
WHERE availability_365 >= 300 AND minimum_nights <= 3 AND price <= 200
ORDER BY review_rating DESC, price ASC
LIMIT 20;

-- 6. Minimum nights policy by borough
SELECT
    borough,
    ROUND(AVG(minimum_nights), 1) AS avg_min_nights,
    MIN(minimum_nights) AS min_stay,
    MAX(minimum_nights) AS max_stay
FROM airbnb_listings
GROUP BY borough
ORDER BY avg_min_nights;
