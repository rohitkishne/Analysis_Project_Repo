SELECT cc.Channel, SUM(cc.Spend) AS Total_Spend, cap.Annual_Budget_Limit
FROM combined_cleaned cc
JOIN channel_caps cap ON cc.Channel = cap.Channel
GROUP BY cc.Channel
HAVING SUM(cc.Spend) > cap.Annual_Budget_Limit;
