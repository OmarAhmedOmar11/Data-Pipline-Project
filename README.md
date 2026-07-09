# B2B Lead Generation & Data Pipeline
DEPI Data Engineering — Graduation Project

## Overview
Automated pipeline that fetches, cleans, classifies, and visualizes UK company data from Companies House API.

## Pipeline
Ingestion (Python) → Storage (PostgreSQL) → Cleaning (dbt) → Orchestration (Airflow) → Dashboard (Metabase)

## Setup
1. `cd ingestion && python3 -m venv venv && source venv/bin/activate`
2. `pip install requests psycopg2-binary python-dotenv`
3. Copy `.env.example` to `.env` and fill in your credentials
4. Run `python3 ingest.py`
5. `cd ../cleaning/companies_cleaning && dbt run && dbt test`
6. Airflow DAG: `orchestration/dags/pipeline_dag.py`

## Team
- Ingestion: Python + Companies House API
- Cleaning: dbt models
- Orchestration: Apache Airflow
- Dashboard: Metabase

## Data Source
Companies House UK — free, legal, government registry API

## Database Export

The full dataset (raw + cleaned companies) is available for download here:

🔗 [Database Export (SQL dump)](https://drive.google.com/file/d/12eqtrDn_2v790puf1afzbQe4QV5vsgbz/view?usp=drive_link)

### How to import it
1. Download `database_export.sql` from the link above
2. Run: `psql -U depi_user -d depi_project < database_export.sql`
