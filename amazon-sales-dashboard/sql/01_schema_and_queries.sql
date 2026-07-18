-- Amazon Sales Dashboard — Schema & Business Analysis Queries
-- Dataset: Amazon Sale Report (real, public dataset — ~120K cleaned order rows,
-- Indian Amazon marketplace, Mar-Jun 2022)

DROP TABLE IF EXISTS amazon_orders;

CREATE TABLE amazon_orders (
    order_id            VARCHAR(30),
    order_date            DATE,
    status                  VARCHAR(50),
    fulfilment                VARCHAR(20),
    sales_channel                VARCHAR(20),
    ship_service_level             VARCHAR(20),
    category                         VARCHAR(30),
    size                               VARCHAR(10),
    courier_status                      VARCHAR(30),
    qty                                   INT,
    currency                              VARCHAR(5),
    amount                                 DECIMAL(10,2),
    ship_city                               VARCHAR(50),
    ship_state                               VARCHAR(50),
    ship_postal_code                          VARCHAR(10),
    ship_country                               VARCHAR(5),
    b2b                                          BOOLEAN
);

-- Import: data/amazon_cleaned.csv

-- ============================================================
-- BUSINESS ANALYSIS QUERIES
-- (Revenue KPIs exclude Cancelled orders, matching python/clean_and_analyze.py)
-- ============================================================

-- 1. Overall KPIs
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(CASE WHEN status NOT LIKE '%Cancelled%' THEN amount ELSE 0 END), 2) AS total_revenue,
    ROUND(AVG(CASE WHEN status NOT LIKE '%Cancelled%' AND amount > 0 THEN amount END), 2) AS avg_order_value,
    ROUND(100.0 * SUM(CASE WHEN status LIKE '%Cancelled%' THEN 1 ELSE 0 END) / COUNT(*), 2) AS cancellation_rate_pct
FROM amazon_orders;

-- 2. Revenue by Category
SELECT category,
    ROUND(SUM(amount), 2) AS revenue,
    COUNT(*) AS orders,
    ROUND(100.0 * SUM(amount) / SUM(SUM(amount)) OVER (), 2) AS pct_of_total_revenue
FROM amazon_orders
WHERE status NOT LIKE '%Cancelled%'
GROUP BY category
ORDER BY revenue DESC;

-- 3. Order Status Breakdown
SELECT status,
    COUNT(*) AS orders,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS pct_of_orders
FROM amazon_orders
GROUP BY status
ORDER BY orders DESC;

-- 4. Monthly Revenue Trend
SELECT DATE_TRUNC('month', order_date) AS month,
    ROUND(SUM(amount), 2) AS revenue,
    COUNT(DISTINCT order_id) AS orders
FROM amazon_orders
WHERE status NOT LIKE '%Cancelled%'
GROUP BY DATE_TRUNC('month', order_date)
ORDER BY month;

-- 5. Top 10 States by Revenue
SELECT ship_state,
    ROUND(SUM(amount), 2) AS revenue,
    COUNT(*) AS orders
FROM amazon_orders
WHERE status NOT LIKE '%Cancelled%'
GROUP BY ship_state
ORDER BY revenue DESC
LIMIT 10;

-- 6. B2B vs B2C Revenue Split
SELECT
    CASE WHEN b2b THEN 'B2B' ELSE 'B2C' END AS customer_type,
    ROUND(SUM(amount), 2) AS revenue,
    COUNT(*) AS orders
FROM amazon_orders
WHERE status NOT LIKE '%Cancelled%'
GROUP BY b2b;

-- 7. Fulfilment Method Comparison
SELECT fulfilment,
    COUNT(*) AS orders,
    ROUND(SUM(amount), 2) AS revenue,
    ROUND(100.0 * SUM(CASE WHEN status LIKE '%Cancelled%' THEN 1 ELSE 0 END) / COUNT(*), 2) AS cancellation_rate_pct
FROM amazon_orders
GROUP BY fulfilment;

-- 8. Size Distribution by Category
SELECT category, size, COUNT(*) AS orders
FROM amazon_orders
WHERE status NOT LIKE '%Cancelled%'
GROUP BY category, size
ORDER BY category, orders DESC;

-- 9. Courier Status Breakdown
SELECT courier_status, COUNT(*) AS orders
FROM amazon_orders
GROUP BY courier_status
ORDER BY orders DESC;

-- 10. Top Cities by Order Volume
SELECT ship_city,
    COUNT(*) AS orders,
    ROUND(SUM(amount), 2) AS revenue
FROM amazon_orders
WHERE status NOT LIKE '%Cancelled%'
GROUP BY ship_city
ORDER BY orders DESC
LIMIT 10;
