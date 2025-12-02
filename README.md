# README.md

# Dockerized Stock Data Pipeline (Airflow + PostgreSQL)

This project contains a fully Dockerized data pipeline built with **Apache Airflow**, **PostgreSQL**, and a simple Python ingestion script.
The pipeline runs automatically on a schedule, fetches JSON data from a mock API, parses the fields, and updates a PostgreSQL table.

The goal of the project is to demonstrate a clean, reproducible ETL pipeline using Docker Compose and Airflow.

---

## 1. What the Pipeline Does

Every scheduled run performs the following steps:

1. **Fetch JSON data** from a free API (`https://dummyjson.com/products/1`).
2. **Parse the response** and extract relevant fields.
3. **Insert/update the values** into a PostgreSQL table (`stock_prices`).
4. **Log all operations** inside Airflow for transparency and debugging.
5. **Handle errors gracefully** using controlled try/except logic.

Although the dataset is mock, the pipeline structure mirrors a real-world stock ingestion system.

---

## 2. Tech Stack

* **Docker & Docker Compose**
* **Apache Airflow 2.9 (LocalExecutor)**
* **PostgreSQL 15**
* **Python 3.12**
* **Requests + Psycopg2**

Everything runs inside containers—no manual setup required.

---

## 3. Project Structure

```
project/
│
├── airflow/
│   ├── dags/
│   │   └── stock_pipeline_dag.py
│   └── requirements.txt
│
├── scripts/
│   └── fetch_and_store.py
│
├── sql/
│   └── init.sql
│
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## 4. How to Run the Pipeline

### Step 1 — Create your `.env`

Copy the sample:

```
cp .env.example .env
```

Expected `.env` file:

```
DB_CONN=postgresql://airflow:airflow@postgres:5432/stocks
```

No API keys are required for the mock API.

---

### Step 2 — Start the Entire Pipeline

Run:

```
docker compose up --build
```

This command will:

* Start PostgreSQL
* Initialize Airflow DB
* Install Python requirements in the containers
* Start the Webserver + Scheduler

The first boot may take 1–2 minutes.

---

### Step 3 — Open Airflow

Visit:

```
http://localhost:8080
```

Login credentials:

```
username: admin
password: admin
```

You will see the DAG:

```
stock_data_pipeline
```

---

## 5. DAG Behavior

* **Schedule:** hourly
* **Operator:** BashOperator
* **Task:** runs `fetch_and_store.py`
* **Retries:** 3
* **Error handling:** internal Python try/except

You can also trigger it manually at any time.

---

## 6. Database Schema

`sql/init.sql` automatically creates the required table:

```sql
CREATE TABLE IF NOT EXISTS stock_prices (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(50),
    price NUMERIC,
    open NUMERIC,
    high NUMERIC,
    low NUMERIC,
    volume BIGINT,
    timestamp TIMESTAMP,
    UNIQUE(symbol, timestamp)
);
```

---

## 7. Verification

To check inserted rows:

```
docker exec -it <postgres_container> psql -U airflow -d stocks
SELECT * FROM stock_prices;
```

You should see new records after every run.

---

## 8. Useful Commands

Stop all containers:

```
docker compose down
```

Clear Airflow logs (helpful during tests):

```
rm -rf logs
```

Rebuild from scratch:

```
docker compose down
docker compose up --build
```

---

## 9. Notes

* The API used is intentionally simple to avoid rate limits.
* The pipeline structure remains production-ready and can be swapped to any real stock API (AlphaVantage, Yahoo Finance, FMP) without changes to the orchestration.
* Environment variables are used for DB credentials and can be extended for API keys.

---

## 10. Conclusion

This pipeline demonstrates a complete, containerized ETL workflow that is simple, reliable, and easy to extend. The setup mirrors real-world data engineering patterns while keeping the project lightweight.

---

## 11. Author

Name: Thamimul Ansari M

Location: Puducherry, India

Email: thamimul2004@gmail.com

LinkedIn: linkedin.com/in/thamimulansarim

---

