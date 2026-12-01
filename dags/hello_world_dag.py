import time
from datetime import datetime, timezone
from airflow.sdk import DAG, task

@task(
    task_id="hello_world",
)
def hello_world():
    print("Hello, world! - From Github Repository")

@task(
    task_id="sleep",
)
def sleep():
    time.sleep(5)

@task(
    task_id="done",
)
def done():
	print('Done!')

@task(
    task_id="goodbye_world",
)
def goodbye_world():
    print("Goodbye, world! - From Github Repository")


with DAG(
    dag_id="hello_world_dag",
    start_date=datetime(2024, 1, 1, tzinfo=timezone.utc),
    schedule=None,
    catchup=False,
):
    hello_world_task = hello_world()
    sleep_task = sleep()
    goodbye_world_task = goodbye_world()
    done_task = done()

    hello_world_task >> sleep_task >> goodbye_world_task >> done_task