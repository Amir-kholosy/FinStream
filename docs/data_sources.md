# Data sources

| Source | Setup | Producer |
| --- | --- | --- |
| [IEEE-CIS](https://www.kaggle.com/competitions/ieee-fraud-detection/data) | Place authorized train CSV files under data/raw/ieee_fraud/ | [Transaction replay](../src/producers/transaction_replay_producer.py) |
| [Finnhub](https://finnhub.io/) | Set FINNHUB_API_KEY locally | [Live ticks](../src/producers/finnhub_stream_producer.py) |
| [NewsAPI](https://newsapi.org/) | Set NEWS_API_KEY locally | [News producer](../src/producers/news_producer.py) |

To replay historical data, place your own historical_market.csv and historical_news.csv under data/raw/ or configure HISTORICAL_MARKET_PATH and HISTORICAL_NEWS_PATH. Run replay producers from the project root with Python dependencies installed from requirements.txt. Docker images exclude local data, so mount any required inputs explicitly when running in a container.

Cloud jobs require a writable bronze bucket and your own AWS configuration. The two Flink jobs write to bronze/market_ticks/ and bronze/market_news/. Keep secrets in your local environment.
