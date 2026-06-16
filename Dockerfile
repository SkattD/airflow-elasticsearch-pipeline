FROM apache/airflow:3.0.4

USER root

RUN apt-get update && apt-get install -y jq && apt-get clean && rm -rf /var/lib/apt/lists/*

USER airflow