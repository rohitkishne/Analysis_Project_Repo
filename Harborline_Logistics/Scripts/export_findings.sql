-- Export the joined audit findings
SELECT s.order_id, s.order_date, s.region, t.region_code, s.order_revenue, s.sales_rep, a.audit_status
FROM sales_orders s
INNER JOIN top_regions t ON s.region = t.region
INNER JOIN audit_log a ON s.order_id = a.order_id;