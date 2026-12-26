# Payment Fraud Detection

![Dashboard](screenshots/overview.png)

## Data
- 1,296,675 simulated transactions, 7,506 frauds (0.58%)
- Source: - Source: https://www.kaggle.com/datasets/kartik2112/fraud-detection

## Tools
PostgreSQL (SQL), Python, XGBoost, Excel, Power BI.

## Approach
1. Loaded the data into PostgreSQL and built features with SQL
2. Trained XGBoost on transactions before April 2020
3. Tested it on April-June 2020 and compared it with rules
4. Chose the alert level using cost analysis in Excel
5. Built a Power BI dashboard on the test results

## Model features
Amount, category, hour, night flag, age, distance to merchant,
transactions in the last 1 and 24 hours, spend in the last
24 hours, and amount compared with the card's usual spend

## Key findings (full data)
- 10 PM to 4 AM: 24% of transactions, 86% of frauds
- shopping_net, misc_net and grocery_pos: 58% of frauds
- Amounts of 500+: 1.2% of transactions, 49% of frauds
- Distance to merchant was not a useful signal

## Results (unseen period, Apr-Jun 2020)
- XGBoost PR-AUC: 0.97
- At 2,761 alerts: model caught 98.9% of fraud, night rule 65.0%
- At 1,000 alerts: 84.2% caught, only 21 genuine payments flagged
- At 1,500 alerts: 96.3% recall, 74.7% precision,
  98.3% of fraud value caught, 95.9% net saving

## Assumptions and limitations
- Review cost 5 per alert, 20 per genuine payment flagged
- Data is simulated, so real fraud would be harder to detect