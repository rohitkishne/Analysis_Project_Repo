SELECT 
    COUNT(*) AS starting_shipment_count,
    SUM(base_cost) AS net_freight_spend
FROM shipments;