SELECT is_fraud,
       COUNT(*) AS total,
       ROUND(AVG(amt), 2) AS avg_amt,
       ROUND(AVG(amt_vs_usual), 2) AS avg_vs_usual,
       ROUND(AVG(txns_last_1h), 2) AS avg_txns_1h,
       ROUND(AVG(txns_last_24h), 2) AS avg_txns_24h,
       ROUND(AVG(spend_last_24h), 2) AS avg_spend_24h,
       ROUND(AVG(distance_km), 1) AS avg_distance
FROM features
GROUP BY is_fraud
ORDER BY is_fraud;