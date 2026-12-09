SELECT 
   s.shipment_id ,
   s.carrier ,
   s.delivery_hours ,
   bc.Max_Hours ,
   bc.SLA_Penalty ,
   bc.Total_SLA_Penalty 
FROM shipment_logs s
JOIN breaching_carriers bc ON s.carrier = bc.carrier
WHERE s.delivery_hours > bc.Max_Hours;
