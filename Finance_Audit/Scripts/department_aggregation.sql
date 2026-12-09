SELECT 
    department, 
    COUNT(*) as transaction_count, 
    SUM(CASE WHEN gross_amount > 0 THEN gross_amount ELSE 0 END) as gross_spend, 
    SUM(CASE WHEN gross_amount < 0 THEN gross_amount ELSE 0 END) as refunds, 
    SUM(gross_amount) as net_spend 
FROM transactions 
GROUP BY department;