from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.empty import EmptyOperator
from airflow.operators.python import PythonOperator
from pathlib import Path
from datetime import datetime, timedelta
import glob
import os


default_args = {
    "owner": "skat",
    "depends_on_past": False,
    'start_date': datetime(2025, 6, 16, 0, 0),
    "retries": 2,
    "retry_delay": timedelta(minutes=1),
}

dag = DAG(
    "Get-Tweetss",
    default_args=default_args,
    schedule="* */30 * * *",
    catchup=False,
    template_searchpath='/opt/airflow/bashFiles'
)
#-------------defs--------------------------------

def delete_json_files():
    json_dir = Path("/opt/airflow/bashFiles/jsons")
    files = list(json_dir.glob("*.json"))
    
    for f in files:
        f.unlink()
    
    msg = f"Deleted {len(files)} JSON files" if files else "No JSON files found"
    print(msg)
    return {"count": len(files), "files": [f.name for f in files]}

#-------------Operators--------------------------------

start_task = EmptyOperator(
    task_id='start',
    dag=dag,
)

get_tweets = BashOperator(
    task_id='Get-Sahamyab-Tweets',
    bash_command="1_parse-json-respone.sh",
    dag=dag,
)

put_to_elastic = BashOperator(
    task_id='Put-Sahamyab-Tweets-to-Elastic',
    bash_command="2_send-to-elastic.sh",
    dag=dag,
)

delete_json_files_task = PythonOperator(
    task_id="Delete-Json-Files",
    python_callable=delete_json_files,
    dag=dag,
)

success_message = BashOperator(
    task_id="Json-Removal-Success-Message",
    bash_command='echo "Removing json files is done successfully"',
    dag=dag,
)

end_task = EmptyOperator(
    task_id='end',
    dag=dag,
)

#----------------------- DAG Structure -------------------------------
start_task >> get_tweets >> put_to_elastic >> delete_json_files_task >> success_message >> end_task