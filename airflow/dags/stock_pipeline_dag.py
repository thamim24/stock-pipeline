from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
    "owner": "airflow",
    "retries": 3,
    "retry_delay": timedelta(minutes=2)
}

with DAG(
    dag_id="stock_data_pipeline",
    start_date=datetime(2024, 1, 1),
    schedule_interval="@hourly",
    catchup=False,
    default_args=default_args
) as dag:

    fetch_and_store = BashOperator(
        task_id="fetch_and_store",
        bash_command="python /opt/airflow/scripts/fetch_and_store.py"
    )

    fetch_and_store
