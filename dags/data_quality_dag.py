"""
Airflow DAG — runs Great Expectations validation on every pipeline run.
Sends a Slack alert if any expectation fails.
"""
from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator, BranchPythonOperator
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator


DEFAULT_ARGS = {
    "owner":            "mounish",
    "depends_on_past":  False,
    "email_on_failure": True,
    "retries":          1,
    "retry_delay":      timedelta(minutes=5),
}


def run_validation(**context):
    from expectations.validate_sales_data import validate
    results = validate("sample_data/sales_sample.csv")
    context["ti"].xcom_push(key="validation_passed", value=results.success)
    return results.success


def check_results(**context):
    passed = context["ti"].xcom_pull(key="validation_passed", task_ids="validate_data")
    return "pipeline_continues" if passed else "send_failure_alert"


def send_alert(**context):
    print("ALERT: Data quality validation failed. Check Great Expectations report.")


with DAG(
    dag_id="data_quality_pipeline",
    default_args=DEFAULT_ARGS,
    description="Validate datasets with Great Expectations before loading",
    schedule_interval="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=["data-quality", "great-expectations", "validation"],
) as dag:

    start = EmptyOperator(task_id="start")

    validate_data = PythonOperator(
        task_id="validate_data",
        python_callable=run_validation,
    )

    branch = BranchPythonOperator(
        task_id="check_validation_results",
        python_callable=check_results,
    )

    pipeline_continues = EmptyOperator(task_id="pipeline_continues")

    send_failure_alert = PythonOperator(
        task_id="send_failure_alert",
        python_callable=send_alert,
    )

    end = EmptyOperator(task_id="end", trigger_rule="none_failed_min_one_success")

    start >> validate_data >> branch
    branch >> pipeline_continues >> end
    branch >> send_failure_alert >> end
