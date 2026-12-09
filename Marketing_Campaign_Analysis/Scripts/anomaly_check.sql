SELECT Campaign, SUM(Spend) AS Total_Spend, SUM(Conversions) AS Total_Conversions,
       ROUND(SUM(Conversions) * 100.0 / SUM(Clicks), 2) AS Conversion_Rate_Pct
FROM combined_cleaned
GROUP BY Campaign
HAVING SUM(Spend) > 300000 AND SUM(Conversions) < 14000;