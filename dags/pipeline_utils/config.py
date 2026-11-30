from pathlib import Path

BASE_DIR = Path('/home/evan069/UAS-Pemrograman-Airflow')
DATA_DIR = BASE_DIR / 'data'
RAW_DIR = DATA_DIR / 'raw'
OUTPUT_DIR = DATA_DIR / 'output'
PROCESSED_DIR = OUTPUT_DIR
MONITORING_DIR = DATA_DIR / 'monitoring'

ALERT_LOG = MONITORING_DIR / 'alerts.log'
EVENTS_FILE = MONITORING_DIR / 'task_events.csv'
REPORT_FILE = MONITORING_DIR / 'report_latest.csv'

LATITUDE = -7.25
LONGITUDE = 112.75
API_URL = f"https://api.open-meteo.com/v1/forecast?latitude={LATITUDE}&longitude={LONGITUDE}&hourly=temperature_2m,relative_humidity_2m,precipitation&timezone=Asia%2FJakarta"
SCENARIOS = ["normal", "bad_data"]
