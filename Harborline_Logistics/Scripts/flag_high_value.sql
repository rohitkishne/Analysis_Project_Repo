-- Flag qualifying high-value orders above 5000 USD inside top regions and log them
INSERT INTO audit_log (order_id, region, order_revenue, audit_status)
SELECT s.order_id, s.region, s.order_revenue, 'HIGH_VALUE_AUDITED'
FROM sales_orders s
INNER JOIN top_regions t ON s.region = t.region
WHERE s.order_revenue > 5000;