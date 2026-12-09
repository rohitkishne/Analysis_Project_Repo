SELECT a.department, a.net_spend 
FROM department_aggregation a 
INNER JOIN overbudget_departments b ON a.department = b.department;