-- Check regional revenue totals
SELECT region, region_code, SUM(order_revenue) as total_revenue, COUNT(order_id) as order_count
FROM sales_orders
GROUP BY region, region_code;

-- Check unmapped region rows
SELECT * FROM sales_orders WHERE region_code IS NULL;