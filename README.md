# A Connection from Airflow to Elasticsearch in Docker

![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Airflow%203.0.4-017CEE?style=flat-square&logo=apache-airflow&logoColor=white)
![Elasticsearch](https://img.shields.io/badge/Elasticsearch-005571?style=flat-square&logo=elasticsearch&logoColor=white)
![Kibana](https://img.shields.io/badge/Kibana-005571?style=flat-square&logo=kibana&logoColor=white)
![Docker Compose](https://img.shields.io/badge/Docker%20Compose-2496ED?style=flat-square&logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python%203.10-3776AB?style=flat-square&logo=python&logoColor=white)

This project demonstrates how to ingest data from a public API into Elasticsearch using Apache Airflow in Docker..
This project is referenced from: 
[Running Airflow in Docker](https://airflow.apache.org/docs/apache-airflow/stable/howto/docker-compose/index.html)
Parts of the setup instructions are adapted from the official Apache Airflow Docker Compose documentation.

In this Dockerized project, the DAG file contains 6 tasks.
In the DAG file named `get_tweetss.py`, After the `start_task` task, the `get_tweets` task calls an API and stores the output into 10 JSON files. then, in the task `put_to_elastic` the data is sent to Elasticsearch. in the `delete_json_files_task`  task ,all generated JSON files are deleted.
If all previous tasks finish successfully, the `success_message` will be printed to the console (visible in Airflow logs), and finally the flow ends with `start_task`. 
___
## Steps to Connect Airflow to Elasticsearch
Follow these simple steps to get everything running.
___

### 1. Prerequisites

- **Docker Desktop** installed and running on your machine.
- Set your username and password in the **docker-compose.yaml** file:
```bash
      _AIRFLOW_WWW_USER_USERNAME: ${_AIRFLOW_WWW_USER_USERNAME:-skat}
      _AIRFLOW_WWW_USER_PASSWORD: ${_AIRFLOW_WWW_USER_PASSWORD:-123456}
```
- On Linux, the quick-start needs to know your host user id and needs to have group id set to 0. Otherwise the files created in `dags`, `logs`, `config` and `plugins` will be created with root user ownership. You have to make sure to configure them for the docker-compose:
```bash
mkdir -p ./dags ./logs ./plugins ./config
echo -e "AIRFLOW_UID=$(id -u)" > .env
```
- For other operating systems, you may get a warning that AIRFLOW_UID is not set, but you can safely ignore it. You can also manually create an .env file in the same folder as docker-compose.yaml with this content to get rid of the warning:
```bash
AIRFLOW_UID=50000
```

### 2. Pull Images

- In the directory containing **docker-compose.yaml** open your terminal and run the following command to pull all required images :
```bash
docker compose pull
```
### 3. Initialize the database

On all operating systems, you need to run database migrations and create the first user account. To do this, run.
```bash
docker compose up airflow-init
```
After initialization is complete, you should see output related to files, folders, and plug-ins and finally a message like this:
```bash
airflow-init-1 exited with code 0
```

### 4. Running Airflow

Now you can start all services:
```bash
docker compose up -d
```
You can check the condition of the containers and make sure that no containers are in an `unhealthy` condition.

### 5. Configure Elasticsearch Connection in Airflow

1.  Open **[http://localhost:8080](http://localhost:8080)** in your browser.
2.  Go to **Admin** -> **Connections**.
3.  Click the **+ (Plus)** button to add a new connection.
4.  Fill in the details exactly as below:

    - **Connection Id**: `elasticsearch_default`
    - **Connection Type**: `Elasticsearch`
    - **Host**: `elasticsearch`
    - **Port**: `9200`
    - **Schema** : `tweets`

5.  Click **Save**.

### 4. Run the Pipeline

1.  On the Airflow home page, find the DAG named `Get-Tweetss`.
2.  Toggle the **Pause/Unpause** switch to **Unpause** (Blue).
3.  Click the **Play Button** (Trigger DAG) -> **Trigger DAG**.
4.  Click on the DAG name -> **Graph** tab to watch the progress.
5.  All tasks should turn **Dark Green** (Success).

### 6. Verify in Elasticsearch :

1.  Open **[http://localhost:5601](http://localhost:5601)** in your browser.
2.  Click the **(☰)** menu in the top-left corner.
3.  Under the **Management** section, select **Dev Tools**.
4.  In the console section write this fetch query to see all the inserted data from the API .

```elasticsearch
 GET /sahamyab22/_search
 {
   "query": {
     "match_all": {}
   }
 }
```
