CREATE TABLE transactions (
  row_id INT,
  trans_time TIMESTAMP,
  cc_num BIGINT,
  merchant TEXT,
  category TEXT,
  amt NUMERIC(10,2),
  first_name TEXT,
  last_name TEXT,
  gender TEXT,
  street TEXT,
  city TEXT,
  state TEXT,
  zip TEXT,
  lat NUMERIC,
  long NUMERIC,
  city_pop INT,
  job TEXT,
  dob DATE,
  trans_num TEXT,
  unix_time BIGINT,
  merch_lat NUMERIC,
  merch_long NUMERIC,
  is_fraud INT
);

\encoding UTF8
\copy transactions FROM 'D:/fraud-risk-project/data/fraudTrain.csv' WITH (FORMAT csv, HEADER true)