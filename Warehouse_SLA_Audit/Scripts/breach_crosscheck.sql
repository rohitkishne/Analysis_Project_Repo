SELECT 
    bc.carrier,
    COUNT(s.shipment_id) AS breach_count
FROM breaching_carriers bc
JOIN shipments s ON bc.carrier = s.carrier
WHERE s.delivery_hours > bc.Max_Hours
GROUP BY bc.carrier;