import getpass, io
import pandas as pd
import psycopg2
from xgboost import XGBClassifier
from sklearn.metrics import average_precision_score

conn = psycopg2.connect(host="localhost", port=5432,
    dbname="fraud_risk", user="postgres",
    password=getpass.getpass("PostgreSQL password: "))
buf = io.StringIO()
conn.cursor().copy_expert("""COPY (SELECT trans_num, trans_time,
    cc_num, merchant, category, state, amt, hour, is_night, age,
    distance_km, txns_last_1h, txns_last_24h, spend_last_24h,
    amt_vs_usual, is_fraud FROM features)
    TO STDOUT WITH CSV HEADER""", buf)
conn.close()
buf.seek(0)
df = pd.read_csv(buf, parse_dates=["trans_time"])
df["category"] = df.category.astype("category")

cols = ["amt", "category", "hour", "is_night", "age", "distance_km",
        "txns_last_1h", "txns_last_24h", "spend_last_24h",
        "amt_vs_usual"]
train = df.trans_time < "2020-04-01"

model = XGBClassifier(n_estimators=300, max_depth=6,
    learning_rate=0.1, tree_method="hist", enable_categorical=True)
model.fit(df.loc[train, cols], df.loc[train, "is_fraud"])

test = df.loc[~train].copy()
test["score"] = model.predict_proba(test[cols])[:, 1]
print("PR-AUC:", round(average_precision_score(test.is_fraud, test.score), 3))

ranked = test.sort_values("score", ascending=False)
for n in [1000, 2761, 5239]:
    caught = ranked.head(n).is_fraud.sum()
    print(f"\nTop {n:,} alerts")
    print(f"  Fraud caught: {100 * caught / test.is_fraud.sum():.1f}%")
    print(f"  Alerts that are real fraud: {100 * caught / n:.1f}%")
    print(f"  Genuine customers flagged: {n - caught:,}")

test.to_csv("D:/fraud-risk-project/data/test_scores.csv", index=False)
print("\nSaved data/test_scores.csv")