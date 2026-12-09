SELECT t.transaction_date, t.department, t.gross_amount, t.flagged_as_overbudget, a.flagging_reason 
FROM transactions t 
INNER JOIN audit_log a ON t.transaction_date = a.transaction_date AND t.department = a.department;