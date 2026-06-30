-- 1. Top 5 Fund Houses by AUM

SELECT *
FROM aum_by_fund_house
ORDER BY aum_cr DESC
LIMIT 5;


-- 2. Average NAV Per Month

SELECT
strftime('%Y-%m', date) AS month,
AVG(nav) AS average_nav
FROM nav_history
GROUP BY month
ORDER BY month;


-- 3. Total SIP Amount by Year

SELECT
strftime('%Y', transaction_date) AS year,
SUM(amount_inr) AS total_sip
FROM investor_transactions
WHERE transaction_type='SIP'
GROUP BY year
ORDER BY year;


-- 4. Transactions by State

SELECT
state,
COUNT(*) AS total_transactions
FROM investor_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- 5. Funds with Expense Ratio Less Than 1%

SELECT
scheme_name,
expense_ratio_pct
FROM scheme_performance
WHERE expense_ratio_pct < 1
ORDER BY expense_ratio_pct;


-- 6. Top 10 Schemes by Latest NAV

SELECT
amfi_code,
MAX(nav) AS latest_nav
FROM nav_history
GROUP BY amfi_code
ORDER BY latest_nav DESC
LIMIT 10;


-- 7. Highest 5-Year Return

SELECT
scheme_name,
return_5yr_pct
FROM scheme_performance
ORDER BY return_5yr_pct DESC
LIMIT 10;


-- 8. Average Transaction Amount by Type

SELECT
transaction_type,
AVG(amount_inr) AS average_amount
FROM investor_transactions
GROUP BY transaction_type;


-- 9. Number of Schemes by Category

SELECT
category,
COUNT(*) AS total_schemes
FROM fund_master
GROUP BY category;


-- 10. Average Expense Ratio by Category

SELECT
category,
AVG(expense_ratio_pct) AS average_expense_ratio
FROM scheme_performance
GROUP BY category
ORDER BY average_expense_ratio;