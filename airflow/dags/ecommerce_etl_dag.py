from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
import subprocess
import os

default_args = {
    'owner': 'data_team',
    'depends_on_past': False,
    'start_date': datetime(2025, 1, 1),
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

# The DAG orchestrates the daily ELT job
dag = DAG(
    'ecommerce_daily_etl',
    default_args=default_args,
    description='Pipeline ETL complet pour E-commerce Data Stack',
    schedule_interval=timedelta(days=1),
    catchup=False,
    tags=['ecommerce', 'elt', 'dbt'],
)

def run_data_extraction():
    # In a real scenario, this would trigger an extraction from an API or a replica DB.
    # Here, we simulate the extraction using a bash operator or python operator that 
    # could potentially append new daily records via the seed script.
    print("Extracting daily data... (Simulated)")
    return True

# Task 1: Extraction & Loading (Raw Schema)
# Note: we use PythonOperator to log that extraction happens, 
# since our seed data generates historical data upfront in a separate script.
extract_load_task = PythonOperator(
    task_id='extract_and_load_source_data',
    python_callable=run_data_extraction,
    dag=dag,
)

# Task 2: dbt Run (Transforms Staging and Marts)
# Note: path is /opt/airflow/dbt in the docker container
dbt_run_task = BashOperator(
    task_id='dbt_run_models',
    bash_command='cd /opt/airflow/dbt && dbt run --profiles-dir .',
    dag=dag,
)

# Task 3: dbt Test (Data Quality Checks)
dbt_test_task = BashOperator(
    task_id='dbt_test_data_quality',
    bash_command='cd /opt/airflow/dbt && dbt test --profiles-dir .',
    dag=dag,
)

# Définition des dépendances (DAG Blueprint)
extract_load_task >> dbt_test_task >> dbt_run_task
