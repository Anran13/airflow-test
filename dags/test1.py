from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator

# 定義預設參數
default_args = {
    'owner': 'user',
    'start_date': datetime(2026, 1, 1),
}

# 宣告 DAG (工作流)
with DAG(
    'my_first_docker_dag',        # 這是在網頁上會顯示的 DAG ID
    default_args=default_args,
    schedule_interval=None,       # 手動觸發
    catchup=False,
) as dag:

    def hello_airflow():
        print("Hello, there! This is running inside Docker!")

    # 定義一個任務
    run_test = PythonOperator(
        task_id='print_hello_task',
        python_callable=hello_airflow,
    )