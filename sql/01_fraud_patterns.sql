SELECT category,
       COUNT(*) AS total,
       SUM(is_fraud) AS frauds,
       ROUND(100.0 * AVG(is_fraud), 2) AS fraud_pct,
       ROUND(SUM(amt * is_fraud), 0) AS fraud_amount
FROM transactions
GROUP BY category
ORDER BY fraud_pct DESC;

SELECT EXTRACT(HOUR FROM trans_time) AS hour,
       COUNT(*) AS total,
       SUM(is_fraud) AS frauds,
       ROUND(100.0 * AVG(is_fraud), 2) AS fraud_pct
FROM transactions
GROUP BY 1
ORDER BY 1;

SELECT CASE
         WHEN amt < 50 THEN '1. Under 50'
         WHEN amt < 200 THEN '2. 50 to 199'
         WHEN amt < 500 THEN '3. 200 to 499'
         WHEN amt < 1000 THEN '4. 500 to 999'
         ELSE '5. 1000 and above'
       END AS amount_band,
       COUNT(*) AS total,
       SUM(is_fraud) AS frauds,
       ROUND(100.0 * AVG(is_fraud), 2) AS fraud_pct
FROM transactions
GROUP BY 1
ORDER BY 1;