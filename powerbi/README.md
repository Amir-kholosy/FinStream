# Power BI report

Open [FinStream.pbit](FinStream.pbit) in Power BI Desktop. The template includes report layouts, relationships and measures. Cached rows stay out of the repository.

The queries connect to the **finstream** database at **127.0.0.1:8123**. Supply credentials in Power BI, or edit the ClickHouse source in Power Query to match your environment. The startup SQL creates the streaming and silver tables only. A refresh also requires the following reporting tables or equivalent views, which are external to this snapshot.

## Source columns

### dim_card

`card_id`, `card_brand`, `card_type`

### dim_news_source

`source_name`, `source_type`

### dim_symbol

`symbol`, `data_source`

### fact_customer_risk

`customer_id`, `total_transactions`, `fraud_count`, `fraud_rate_pct`, `avg_amount`, `high_value_count`, `risk_score`

### fact_fraud_daily

`event_day`, `card_type`, `device_type`, `email_domain_type`, `amount_band`, `total_transactions`, `fraud_count`, `avg_amount`, `total_amount`, `avg_processing_lag`

### fact_fraud_detail

`event_day`, `event_hour`, `card_type`, `device_type`, `email_domain_type`, `amount_band`, `product_cd`, `total_transactions`, `fraud_count`, `fraud_rate_pct`, `avg_amount`, `total_amount`, `fraud_amount`, `avg_processing_lag`

### fact_market_daily

`event_day`, `symbol`, `total_ticks`, `avg_price`, `day_high`, `day_low`, `avg_close`, `total_volume`, `anomaly_count`, `avg_price_change_pct`

### fact_merchant_fraud

`event_day`, `merchant_id`, `total_transactions`, `fraud_count`, `fraud_rate_pct`, `total_amount`, `fraud_amount`

### fact_market_detail

`event_day`, `symbol`, `price_band`, `total_ticks`, `avg_price`, `day_high`, `day_low`, `price_volatility`, `total_volume`, `avg_price_change_pct`, `anomaly_count`, `anomaly_rate_pct`, `volume_spike_count`

### fact_news_detail

`event_day`, `symbol_query`, `sentiment_label`, `risk_category`, `severity`, `source_name`, `total_articles`, `negated_count`, `avg_content_length`

### fact_news_daily

`event_day`, `symbol_query`, `sentiment_label`, `risk_category`, `severity`, `total_articles`, `negated_count`, `avg_content_length`

## DAX measures

Extracted from the template. Percentage measures that multiply by 100 already return percentage points. The negative news ratio returns a fraction.

### Total Customers

```dax
Total Customers =
DISTINCTCOUNT(fact_customer_risk[customer_id])
```

### High Risk Customers

```dax
High Risk Customers =
CALCULATE(
    COUNTROWS(fact_customer_risk),
    fact_customer_risk[risk_score] >= 0.25
)
```

### Risk Band Fraud Rate

```dax
Risk Band Fraud Rate =
DIVIDE(
    SUM(fact_customer_risk[fraud_count]),
    SUM(fact_customer_risk[total_transactions]), 
    0
)
```

### Total Transactions

```dax
Total Transactions =
SUM(fact_fraud_daily[total_transactions])
```

### Total Fraud Cases

```dax
Total Fraud Cases =
SUM(fact_fraud_daily[fraud_count])
```

### Fraud Rate %

```dax
Fraud Rate % =
DIVIDE(
    SUM(fact_fraud_daily[fraud_count]),
    SUM(fact_fraud_daily[total_transactions]),
    0
) * 100
```

### Fraud Amount

```dax
Fraud Amount =
SUM(fact_fraud_detail[fraud_amount])
```

### Avg Risk Score

```dax
Avg Risk Score =
AVERAGE(fact_customer_risk[risk_score])
```

### Anomaly Rate %

```dax
Anomaly Rate % =
DIVIDE(
    SUM(fact_market_detail[anomaly_count]),
    SUM(fact_market_detail[total_ticks]),
    0
) * 100
```

### Fraud Count

```dax
Fraud Count =
SUM(fact_fraud_daily[fraud_count])
```

### Market Anomaly Count

```dax
Market Anomaly Count =
SUM(fact_market_daily[anomaly_count])
```

### Fraud Rate Detail %

```dax
Fraud Rate Detail % =
DIVIDE(
    SUM(fact_fraud_detail[fraud_count]),
    SUM(fact_fraud_detail[total_transactions]),
    0
) * 100
```

### Total Market Anomalies

```dax
Total Market Anomalies =
SUM(fact_market_daily[anomaly_count])
```

### Total Volume Spikes

```dax
Total Volume Spikes =
SUM(fact_market_detail[volume_spike_count])
```

### Negative News Ratio

```dax
Negative News Ratio =
DIVIDE(
    CALCULATE(SUM(fact_news_daily[total_articles]), fact_news_daily[sentiment_label] = "Negative"),
    SUM(fact_news_daily[total_articles]),
    0
)
```

### Total Articles

```dax
Total Articles =
SUM(fact_news_daily[total_articles])
```

### Legit Transactions

```dax
Legit Transactions =
[Total Transactions] - [Fraud Count]
```

### Avg Fraud Rate

```dax
Avg Fraud Rate =
AVERAGE(fact_customer_risk[fraud_rate_pct])
```

### Max Risk Score

```dax
Max Risk Score =
MAX(fact_customer_risk[risk_score])
```

### High Value Transactions

```dax
High Value Transactions =
SUM(fact_customer_risk[high_value_count])
```

### Customers With Fraud

```dax
Customers With Fraud =
CALCULATE(
    DISTINCTCOUNT(fact_customer_risk[customer_id]),
    fact_customer_risk[fraud_count] > 0
)
```
