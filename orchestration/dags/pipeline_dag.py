from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'depi_team',
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='b2b_pipeline',
    default_args=default_args,
    description='B2B Data Pipeline - Ingest, Clean, Transform',
    schedule='@daily',
    start_date=datetime(2024, 1, 1),
    catchup=False,
) as dag:

    ingest = BashOperator(
        task_id='ingest_companies',
        bash_command='cd ~/depi-project/ingestion && source venv/bin/activate && python3 ingest.py',
    )

    dbt_run = BashOperator(
        task_id='dbt_run',
        bash_command='cd ~/depi-project/cleaning/companies_cleaning && source ~/depi-project/ingestion/venv/bin/activate && dbt run',
    )

    dbt_test = BashOperator(
        task_id='dbt_test',
        bash_command='cd ~/depi-project/cleaning/companies_cleaning && source ~/depi-project/ingestion/venv/bin/activate && dbt test',
    )

    ingest >> dbt_run >> dbt_test
