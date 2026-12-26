DROP TABLE IF EXISTS features;

CREATE TABLE features AS
SELECT
  trans_num, cc_num, trans_time, merchant, category, state, amt,
  EXTRACT(HOUR FROM trans_time)::int AS hour,
  CASE WHEN EXTRACT(HOUR FROM trans_time) >= 22
         OR EXTRACT(HOUR FROM trans_time) < 4
       THEN 1 ELSE 0 END AS is_night,
  EXTRACT(YEAR FROM AGE(trans_time, dob))::int AS age,
  ROUND((6371 * 2 * ASIN(SQRT(
      POWER(SIN(RADIANS(merch_lat - lat) / 2), 2) +
      COS(RADIANS(lat)) * COS(RADIANS(merch_lat)) *
      POWER(SIN(RADIANS(merch_long - long) / 2), 2)
  )))::numeric, 1) AS distance_km,
  COUNT(*) OVER last_1h - 1 AS txns_last_1h,
  COUNT(*) OVER last_24h - 1 AS txns_last_24h,
  SUM(amt) OVER last_24h AS spend_last_24h,
  ROUND(amt / NULLIF(AVG(amt) OVER past, 0), 2) AS amt_vs_usual,
  is_fraud
FROM transactions
WINDOW
  last_1h AS (PARTITION BY cc_num ORDER BY trans_time
              RANGE BETWEEN INTERVAL '1 hour' PRECEDING AND CURRENT ROW),
  last_24h AS (PARTITION BY cc_num ORDER BY trans_time
               RANGE BETWEEN INTERVAL '24 hours' PRECEDING AND CURRENT ROW),
  past AS (PARTITION BY cc_num ORDER BY trans_time
           ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING);