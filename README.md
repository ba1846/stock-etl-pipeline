Stock prices come from Yahoo Finance, using `yfinance`

A small Python and SQL project with two connected parts:

1. A batch pipeline that downloads daily stock prices and saves them in SQLite.
2. An event pipeline that sends simulated member trades through a queue,
   protects personal data, and creates a report that only shows group totals.

Why did you build this?
I built this because I wanted to manage my own pipeline and stocks intrigued me. I wanted to learn what are some common issues data pipelines
encounter and how to resolve them. 

How it works:
Batch Pipeline: Yahoo Finance -> Extract -> Transform -> Validate -> Load
Into stocks.db: daily_prices then into
Event Pipeline: fake trades -> check consent + remove personal data  -> queue.db -> consumer
Into stocks.db: member_trades and a final report.


| File | What it does |
|---|---|
| `extract.py` | Downloads prices and retries if that fails |
| `transform.py` | Turns the download into a simple table |
| `validate.py` | Separates good price rows from bad ones |
| `load.py` | Inserts or updates prices in SQLite |
| `pipeline.py` | Runs the price pipeline for each ticker |
| `privacy.py` | Checks consent and removes or changes personal data |
| `event_queue.py` | Message queue with leases, retries and dead-lettering |
| `producer.py` | Creates fake trades and adds safe versions to the queue |
| `consumer.py` | Reads trades in batches, checks them and saves them |
| `report.py` | Joins trades with prices and hides small groups |
| `delete_member.py` | Deletes one member's queued and saved trades |
| `test_project.py` | Automated tests |
