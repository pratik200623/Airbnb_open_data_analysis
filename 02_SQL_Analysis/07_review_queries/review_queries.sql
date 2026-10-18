-- ============================================================
--  Airbnb Open Data — Review Queries
--  File   : 02_SQL_Analysis/07_review_queries/review_queries.sql
--  Author : Pratik Patil
-- ============================================================

-- 1. Review statistics overview
SELECT
    COUNT(*)                            AS total_listings,
    SUM(num_reviews)                    AS total_reviews,
    ROUND(AVG(num_reviews), 1)          AS avg_reviews_per_listing,
    MAX(num_reviews)                    AS max_reviews,
    ROUND(AVG(review_rating), 2)        AS avg_rating,
    ROUND(AVG(reviews_per_month), 2)    AS avg_reviews_per_month,
    SUM(CASE WHEN num_reviews = 0 THEN 1 ELSE 0 END) AS no_review_listings
FROM airbnb_listings;

-- 2. Review rating distribution
SELECT
    CAST(review_rating AS INT) AS rating,
    COUNT(*) AS count,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM airbnb_listings), 2) AS pct
FROM airbnb_listings
WHERE review_rating IS NOT NULL
GROUP BY CAST(review_rating AS INT)
ORDER BY rating;

-- 3. Top reviewed listings
SELECT
    id, listing_name, borough, room_type, price,
    num_reviews, review_rating, reviews_per_month
FROM airbnb_listings
ORDER BY num_reviews DESC
LIMIT 20;

-- 4. Review stats by borough
SELECT
    borough,
    COUNT(*) AS listings,
    ROUND(AVG(num_reviews), 1) AS avg_reviews,
    ROUND(AVG(review_rating), 2) AS avg_rating,
    ROUND(AVG(reviews_per_month), 2) AS avg_rpm,
    SUM(num_reviews) AS total_reviews
FROM airbnb_listings
GROUP BY borough
ORDER BY avg_rating DESC;

-- 5. Review stats by room type
SELECT
    room_type,
    COUNT(*) AS listings,
    ROUND(AVG(num_reviews), 1) AS avg_reviews,
    ROUND(AVG(review_rating), 2) AS avg_rating,
    SUM(num_reviews) AS total_reviews
FROM airbnb_listings
GROUP BY room_type
ORDER BY avg_rating DESC;

-- 6. Listings with last review in 2022 or later (recently active)
SELECT
    id, listing_name, borough, room_type, price,
    num_reviews, review_rating, last_review
FROM airbnb_listings
WHERE last_review >= '2022-01-01'
ORDER BY last_review DESC
LIMIT 30;

-- 7. Unreviewed listings analysis
SELECT
    borough,
    room_type,
    COUNT(*) AS total,
    SUM(CASE WHEN num_reviews = 0 THEN 1 ELSE 0 END) AS no_reviews,
    ROUND(100.0 * SUM(CASE WHEN num_reviews = 0 THEN 1 ELSE 0 END) / COUNT(*), 1) AS no_review_pct
FROM airbnb_listings
GROUP BY borough, room_type
ORDER BY no_review_pct DESC;
