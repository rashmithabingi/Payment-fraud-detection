import pandas as pd

df = pd.read_csv("D:/fraud-risk-project/data/test_scores.csv")
df = df.sort_values("score", ascending=False)
total_fraud_amt = df.loc[df.is_fraud == 1, "amt"].sum()

rows = []
for n in [500, 750, 1000, 1200, 1500, 2000, 2761, 4000, 5239, 8000]:
    top = df.head(n)
    caught = int(top.is_fraud.sum())
    amt_caught = top.loc[top.is_fraud == 1, "amt"].sum()
    rows.append([n, caught, n - caught,
                 round(amt_caught), round(total_fraud_amt - amt_caught)])

out = pd.DataFrame(rows, columns=["alerts", "frauds_caught",
    "genuine_flagged", "amount_caught", "amount_missed"])
out.to_csv("D:/fraud-risk-project/excel/cost_table.csv", index=False)
print(out.to_string(index=False))