import getpass
import pandas as pd
import psycopg2

conn = psycopg2.connect(host="localhost", port=5432,
    dbname="fraud_risk", user="postgres",
    password=getpass.getpass("PostgreSQL password: "))

cur = conn.cursor()
cur.execute("""
    SELECT amt::float AS amt, is_night, is_fraud,
           COALESCE(amt_vs_usual, 1)::float AS amt_vs_usual
    FROM features
    WHERE trans_time >= '2020-04-01'
""")
df = pd.DataFrame(cur.fetchall(),
                  columns=[c[0] for c in cur.description])
conn.close()

rules = {
    "R1: amount 500+": df.amt >= 500,
    "R2: 200+ at night": (df.amt >= 200) & (df.is_night == 1),
    "R3: 200+ and 5x usual": (df.amt >= 200) & (df.amt_vs_usual >= 5),
}
rules["Any rule"] = (rules["R1: amount 500+"]
                     | rules["R2: 200+ at night"]
                     | rules["R3: 200+ and 5x usual"])

fraud = df.is_fraud == 1
print(f"Test transactions: {len(df):,}  Frauds: {fraud.sum():,}")

for name, flag in rules.items():
    caught = (flag & fraud).sum()
    print(f"\n{name}")
    print(f"  Alerts: {flag.sum():,}")
    print(f"  Fraud caught: {100 * caught / fraud.sum():.1f}%")
    print(f"  Alerts that are real fraud: {100 * caught / max(flag.sum(), 1):.1f}%")
    print(f"  Genuine customers flagged: {(flag & ~fraud).sum():,}")