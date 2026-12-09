ALTER TABLE transactions ADD COLUMN flagged_as_overbudget BOOLEAN DEFAULT FALSE;
UPDATE transactions SET flagged_as_overbudget = TRUE WHERE department IN (SELECT department FROM overbudget_departments);
CREATE TABLE audit_log AS 
SELECT transaction_date, department, gross_amount as amount, 'Exceeds 500 in overbudget department' as flagging_reason 
FROM transactions 
WHERE flagged_as_overbudget = TRUE AND gross_amount > 500;