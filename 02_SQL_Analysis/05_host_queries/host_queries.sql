-- ============================================================
--  Airbnb Open Data — Host Queries
--  File   : 02_SQL_Analysis/05_host_queries/host_queries.sql
--  Author : Pratik Patil
-- ============================================================

-- 1. Top 20 hosts by listing count
SELECT
    host_id, host_name,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(review_rating), 2) AS avg_rating,
    host_verified
FROM airbnb_listings
GROUP BY host_id, host_name
ORDER BY listings DESC
LIMIT 20;

-- 2. Verified vs Unverified host comparison
SELECT
    host_verified,
    COUNT(DISTINCT host_id) AS unique_hosts,
    COUNT(*) AS total_listings,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(review_rating), 2) AS avg_rating,
    ROUND(AVG(num_reviews), 1) AS avg_reviews
FROM airbnb_listings
GROUP BY host_verified
ORDER BY avg_price DESC;

-- 3. Multi-listing host analysis
SELECT
    is_multi_listing_host,
    COUNT(*) AS listings,
    COUNT(DISTINCT host_id) AS hosts,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(review_rating), 2) AS avg_rating,
    ROUND(AVG(availability_365), 1) AS avg_availability
FROM airbnb_listings
GROUP BY is_multi_listing_host;

-- 4. Host distribution (how many hosts have 1, 2, 3+ listings)
SELECT
    host_listings_count,
    COUNT(DISTINCT host_id) AS host_count
FROM airbnb_listings
WHERE host_listings_count <= 20
GROUP BY host_listings_count
ORDER BY host_listings_count;

-- 5. Instant bookable host performance
SELECT
    instant_bookable,
    COUNT(*) AS listings,
    ROUND(AVG(price), 2) AS avg_price,
    ROUND(AVG(num_reviews), 1) AS avg_reviews,
    ROUND(AVG(review_rating), 2) AS avg_rating,
    ROUND(AVG(availability_365), 1) AS avg_availability
FROM airbnb_listings
GROUP BY instant_bookable;

-- 6. Cancellation policy by host verification
SELECT
    host_verified,
    cancellation_policy,
    COUNT(*) AS count,
    ROUND(AVG(price), 2) AS avg_price
FROM airbnb_listings
GROUP BY host_verified, cancellation_policy
ORDER BY host_verified, count DESC;
