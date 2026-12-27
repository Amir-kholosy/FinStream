# ClickHouse tables

The [startup scripts](../clickhouse/init/) run during database initialization. They create structures only. Reusing a volume preserves earlier definitions because the statements use IF NOT EXISTS. Check SHOW CREATE TABLE before planning any migration.

| Table | Purpose | Sort key |
| --- | --- | --- |
| fraud_scores_rt | Transaction scores and decisions | event_time, transaction_id |
| fraud_alerts | Flagged decisions and their reasons | alert_time, fraud_score, transaction_id |
| market_signals_rt | Price, volume and volatility signals | event_time, symbol |
| silver_transactions | Transaction labels, features and timing | event_day, customer_id, transaction_id |
| silver_market_ticks | Price observations and source lag | dt, symbol, event_id |
| silver_market_news | Article text, sentiment, severity and risk | event_day, event_id |

The uploaded folder included multiple definitions for market tables. The active news table uses the richer event_day schema from script 06. The [alternative scripts](../clickhouse/alternatives/) use dt and different sentiment fields. Keep these outside the init directory and match the chosen columns to your loader. The referenced Spark loaders are external to this snapshot.

## Example query

After loading transactions, calculate the percentage of labeled fraud cases by day.

```sql
SELECT event_day, count() AS transactions,
       countIf(is_fraud = 1) AS fraud_cases,
       round(100.0 * fraud_cases / transactions, 2) AS fraud_rate_pct
FROM finstream.silver_transactions
GROUP BY event_day
ORDER BY event_day DESC
LIMIT 30;
```
