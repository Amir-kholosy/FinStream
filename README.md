<div align="center">

# FinStream
**Financial event streaming and risk analytics**

![Python](https://img.shields.io/badge/Python-3.10%2B-326D9C)
![Kafka](https://img.shields.io/badge/Apache-Kafka-232733)
![Flink](https://img.shields.io/badge/Apache-Flink-BB3758)
![ClickHouse](https://img.shields.io/badge/ClickHouse-SQL-F4CB47)
![Power BI](https://img.shields.io/badge/Power_BI-DAX-EFBC35)

[Architecture](#architecture) · [Quick start](#local-quick-start) · [Power BI](powerbi/) · [SQL](clickhouse/init/) · [Team project](https://github.com/mostafagamal321/FinStream)

</div>

FinStream brings stock prices, news and payment events into one analytics platform. A market analyst can follow a price movement through Kafka and Flink. A risk analyst can use the Power BI model to compare fraud rates by card type, device or customer segment.

## Explore the project

| Question | Start here | What to look for |
| --- | --- | --- |
| How does a tick become a signal? | [Market job](flink-jobs/src/main/java/com/finstream/flink/MarketBronzeAndSignalsJob.java) | Event timestamps, anomalous prices and late records |
| How is financial news classified? | [News job](flink-jobs/src/main/java/com/finstream/flink/NewsBronzeAndSignalsJob.java) | Rules for sentiment and severity |
| How do we investigate fraud? | [ClickHouse tables](docs/clickhouse_tables.md) | Transaction IDs, labels and processing lag |
| Which metrics drive the dashboard? | [Power BI model and DAX](powerbi/README.md) | Fraud rate, customer risk, anomalies and negative news |

## Architecture

![Team architecture showing Kafka ingestion, Flink, S3, ClickHouse and planned analytics services](docs/architecture.jpg)

[Open PDF](docs/architecture.pdf) · [Editable diagram](docs/architecture.drawio) · [Topic contracts](docs/kafka_topics.md)

The diagram shows the team's target architecture. This snapshot contains Python producers, Avro contracts, two Java Flink jobs, ClickHouse DDL, Docker Compose, monitoring and a Power BI template. The Spark and dbt transformations, Airflow DAGs and trained fraud model are outside this snapshot. The Python scoring and alert consumers are placeholders.

## Local quick start

Use Docker Desktop with Linux containers, Docker Compose v2 and PowerShell. Run these commands from the project root on a fresh checkout. Leave an existing local `.env` in place.

```powershell
if (!(Test-Path .env)) { Copy-Item .env.example .env }
docker compose config --quiet
docker compose up -d kafka schema-registry kafka-init clickhouse
docker compose ps -a
docker compose logs kafka-init
```

After the services are healthy, check the contracts and storage layer. This local check needs no AWS account, live feed or downloaded dataset.

```powershell
docker compose exec kafka kafka-topics --bootstrap-server kafka:9092 --list
docker compose exec clickhouse clickhouse-client --user finstream --password finstream --query "SHOW TABLES FROM finstream"
```

On a fresh volume, expect nine project topics and six ClickHouse tables. The initializer exits after creating the topics. The tables stay empty until data is loaded. See [service ports](docs/service_ports.md) and [data sources](docs/data_sources.md) before enabling additional services.

```powershell
python -m unittest discover -s tests -v
docker compose down
```

## Power BI

The [report template](powerbi/FinStream.pbit) covers executive metrics, fraud, customer risk, and market and news intelligence. Its 11 reporting tables must be supplied separately. See the [source columns and formulas](powerbi/README.md) before refreshing.

## Provenance

Amir Kholosy's portfolio edition of the ITI team project, based on [the shared FinStream snapshot](https://github.com/mostafagamal321/FinStream/tree/68f7c1d8f915e145b0a937c717a6218844f00536). This edition organizes the local SQL variants, documents the Power BI template and adds offline checks. The original team's contributions remain credited in the source and upstream history.
