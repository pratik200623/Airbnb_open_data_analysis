-- ============================================================
--  Airbnb Open Data — Advanced Analytics
--  File   : 02_SQL_Analysis/08_advanced_analytics/advanced_analytics.sql
--  Author : Pratik Patil
--  Purpose: Window functions, CTEs, rankings, KPIs
-- ============================================================

-- 1. Price ranking within each borough (RANK window function)
SELECT
    id, listing_name, borough, room_type, price,
    RANK() OVER (PARTITION BY borough ORDER BY price DESC) AS price_rank_in_borough
FROM airbnb_listings
WHERE price IS NOT NULL
ORDER BY borough, price_rank_in_borough
LIMIT 50;

-- 2. Running average price by construction year (CTE + window)
WITH yearly AS (
    SELECT
        construction_year,
        ROUND(AVG(price), 2) AS avg_year_price,
        COUNT(*) AS listing_count
    FROM airbnb_listings
    WHERE construction_year BETWEEN 1950 AND 2023
    GROUP BY construction_year
    HAVING COUNT(*) >= 20
)
SELECT
    construction_year,
    avg_year_price,
    listing_count,
    ROUND(AVG(avg_year_price) OVER (
        ORDER BY construction_year
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS rolling_3yr_avg
FROM yearly
ORDER BY construction_year;

-- 3. Top 5 listings per neighbourhood by review count (CTE + ROW_NUMBER)
WITH ranked AS (
    SELECT
        id, listing_name, neighbourhood, borough, room_type,
        price, num_reviews, review_rating,
        ROW_NUMBER() OVER (
            PARTITION BY neighbourhood
            ORDER BY num_reviews DESC
        ) AS rn
    FROM airbnb_listings
)
SELECT * FROM ranked WHERE rn <= 5
ORDER BY neighbourhood, rn;

-- 4. Percentage contribution of each borough to total revenue proxy
WITH borough_revenue AS (
    SELECT
        borough,
        ROUND(SUM(price * (365 - availability_365)), 2) AS estimated_revenue
    FROM airbnb_listings
    WHERE price IS NOT NULL
    GROUP BY borough
)
SELECT
    borough,
    estimated_revenue,
    ROUND(100.0 * estimated_revenue / SUM(estimated_revenue) OVER (), 2) AS revenue_pct
FROM borough_revenue
ORDER BY estimated_revenue DESC;

-- 5. High-demand, high-value segments (CTE filter)
WITH summary AS (
    SELECT
        borough, room_type,
        COUNT(*) AS listings,
        ROUND(AVG(price), 2) AS avg_price,
        ROUND(AVG(review_rating), 2) AS avg_rating,
        ROUND(AVG(num_reviews), 1) AS avg_reviews
    FROM airbnb_listings
    GROUP BY borough, room_type
)
SELECT *
FROM summary
WHERE avg_rating >= 4.0 AND avg_reviews >= 10 AND listings >= 50
ORDER BY avg_price DESC;

-- 6. Month-over-month review trend (simulated using last_review year+month)
SELECT
    SUBSTR(last_review, 1, 7) AS year_month,
    COUNT(*) AS reviewed_listings
FROM airbnb_listings
WHERE last_review IS NOT NULL
    AND last_review >= '2019-01-01'
    AND last_review <= '2022-12-31'
GROUP BY year_month
ORDER BY year_month;

-- 7. Price outlier detection using z-score equivalent
WITH stats AS (
    SELECT AVG(price) AS avg_p, AVG(price * price) - AVG(price) * AVG(price) AS var_p
    FROM airbnb_listings WHERE price IS NOT NULL
)
SELECT
    id, listing_name, borough, price,
    ROUND((price - avg_p) / SQRT(NULLIF(var_p, 0)), 2) AS z_score
FROM airbnb_listings, stats
WHERE ABS((price - avg_p) / SQRT(NULLIF(var_p, 0))) > 3
ORDER BY z_score DESC
LIMIT 20;

-- 8. Host tier classification (Power Host = top 10% by listings)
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
    CASE WHEN listing_decile = 1 THEN 'Power Host'
         WHEN listing_decile <= 3 THEN 'Active Host'
         ELSE 'Standard Host' END AS host_tier
FROM host_stats
ORDER BY listings DESC
LIMIT 30;
