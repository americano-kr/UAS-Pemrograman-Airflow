# UAS Pemrograman Airflow — Weather ETL & Monitoring

## Setup & Run (Airflow 3.x)
1. Buat venv dan install: `python3 -m venv .venv && source .venv/bin/activate && pip install apache-airflow`
2. Set env di 2 terminal:
   `export AIRFLOW_HOME=$(pwd)`
   `export AIRFLOW__CORE__LOAD_EXAMPLES=False`
   `export AIRFLOW__CORE__EXECUTION_API_SERVER_URL=http://localhost:8081`
   `export AIRFLOW__API__BASE_URL=http://localhost:8081`
3. Jalankan `airflow standalone` di Terminal 1 dan `airflow api-server --port 8081` di Terminal 2.
4. Buka `http://localhost:8081`, aktifkan toggle DAG `weather_etl_pipeline` & `pipeline_monitor_report`, lalu trigger `{"scenario": "normal"}` dan `{"scenario": "bad_data"}`.
