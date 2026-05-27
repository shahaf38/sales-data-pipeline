# Sales Data Pipeline

## Description
This project implements a simple data pipeline to analyze sales data over time
and across different cities.

The pipeline:
- loads sales, products, and stores data from remote CSV files
- stores the data in a SQLite database
- prevents duplicate data ingestion
- computes key business indicators using SQL

## Architecture
The project is based on a two-service architecture:
- **runner**: Python service that loads data and runs analyses
- **sqlite**: SQLite database service with persistent storage via Docker volumes

CSV/API Sources
        ↓
 Python ETL Service
        ↓
 SQLite Database
        ↓
 SQL Analysis Results


## Technologies
- Python
- SQLite
- SQL
- Docker & Docker Compose

## How to run
```bash
docker compose up --build


## Skills Demonstrated

- Data ingestion
- ETL pipeline
- SQL analysis
- Docker orchestration
- Database modeling
- Duplicate prevention
- Data persistence

SQL Analysis

The SQL queries used for analysis are available in analysis.sql.

To execute them manually:

cat analysis.sql | docker compose exec -T sqlite sqlite3 /data/sales.db

Results

Analysis results are stored in the SQLite table analysis_results.

Detailed results are available in RESULTATS.md.
