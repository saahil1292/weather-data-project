import sys
from airflow import DAG
from datetime import datetime, timedelta
from airflow.providers.standard.operators.python import PythonOperator

sys.path.append('/opt/airflow/api-request')

def safe_main_callable():
    try:
        from insert_records import main
        return main()
    except Exception as e:
        print(f"Error in main callable: {e}")
        raise

default_args = {
    'description': 'DAG to orchestrate weather data fetching and storage',
    'start_date': datetime(2025, 10, 7),
    'catchup': False,
}

dag = DAG(
    dag_id="weather-api-orchestrator",
    default_args=default_args,
    schedule=timedelta(minutes=5)
)

with dag:
    task1 = PythonOperator(
        task_id='ingest_data_task',
        python_callable=safe_main_callable
    )

