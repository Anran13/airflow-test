import os
import time
import logging
from datetime import datetime, timedelta
from airflow.models.dag import DAG
from airflow.providers.standard.operators.python import PythonOperator, BranchPythonOperator
from airflow.providers.standard.operators.empty import EmptyOperator

# 修正點 1：在參數列使用 **kwargs 接收所有 Airflow 內建變數（包含時間）
def _check_weekday(**kwargs): 
    # 直接從 kwargs 字典中把系統自動帶入的 logical_date 拿出來！
    logical_date = kwargs['logical_date']
    
    logging.info(f"當前檢查的邏輯時間為: {logical_date}")
    
    # 判斷星期幾 (1~5 是工作日)
    if logical_date.isoweekday() <= 5:
        return 'is_workday'
    else:
        return 'is_holiday'


def _get_metadata():
    logging.info('get_metadata' + '~'*30 + '!!!')


def _clean_data():
    logging.info('clean_data' + '~'*30 + '!!!')


default_args = {
    'owner': 'AxotZero',
    'start_date': datetime(2020, 8, 21),
    'retries': 2,
    'retry_delay': timedelta(minutes=5)
}

with DAG(
    dag_id='tutorial', 
    default_args=default_args,
    schedule='@daily',
    catchup=False
) as dag:

    tw_stock_start = EmptyOperator(
        task_id='tw_stock_start'
    )

    # 修正點 2：不要用 op_args 了，直接留空！
    # 因為 Airflow 在執行 PythonFunction 時，本來就會自動把所有 Context（包含 logical_date）塞進 kwargs 傳進去
    check_weekday_task = BranchPythonOperator(
        task_id='check_weekday',
        python_callable=_check_weekday,
        # 移除了 op_args，乾乾淨淨！
    )

    is_holiday = EmptyOperator(
        task_id='is_holiday'
    )

    is_workday = EmptyOperator(
        task_id='is_workday'
    )

    get_metadata = PythonOperator(
        task_id='get_metadata',
        python_callable=_get_metadata,
    )

    clean_data = PythonOperator(
        task_id='clean_data',
        python_callable=_clean_data,
    )

    tw_stock_end = EmptyOperator(
        task_id='tw_stock_end',
        trigger_rule='one_success'
    )

    tw_stock_start >> check_weekday_task >> [is_workday, is_holiday]
    is_holiday >> tw_stock_end
    is_workday >> get_metadata >> clean_data >> tw_stock_end