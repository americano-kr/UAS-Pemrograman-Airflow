# UAS Pemrograman Airflow — Weather ETL & Monitoring Pipeline

Proyek pipeline data otomatis berbasis **Apache Airflow 3.x** yang mengambil data prakiraan cuaca per jam dari **Open-Meteo API** (wilayah Surabaya), melakukan validasi skema, transformasi data, pengecekan kualitas (*quality check*), serta pemantauan kegagalan (*monitoring & alerting*) secara otomatis.

---

## 1. Prasyarat & Persiapan Sebelum Menjalankan

Pastikan perangkat Anda telah menyiapkan komponen berikut sebelum mengunduh dan menjalankan proyek:

1. **Sistem Operasi:** Linux (Ubuntu 22.04/24.04), macOS, atau **Windows dengan WSL 2 (Ubuntu)** *(sangat disarankan menyimpan proyek di direktori native Linux `~/`, bukan di `/mnt/c` atau `/mnt/d`)*.
2. **Python:** Versi **3.10 – 3.12** beserta modul `python3-venv` dan `pip`.
3. **Git:** Terpasang untuk melakukan *clone* repository.
4. **Koneksi Internet:** Diperlukan oleh task `extract_weather` untuk mengambil data cuaca dari `api.open-meteo.com`.

---

## 2. Struktur Direktori & Penjelasan File yang Digunakan

Berikut adalah daftar file utama dalam proyek ini beserta fungsinya saat dijalankan di komputer Anda:

### A. File DAG Utama (`dags/`)
| File | Fungsi |
| :--- | :--- |
| `dags/weather_etl_pipeline.py` | **DAG 1 (Pipeline ETL Utama):** Mengatur alur eksekusi dari `start` $\rightarrow$ `extract_weather` $\rightarrow$ `validate_raw` $\rightarrow$ `transform_weather` $\rightarrow$ `quality_check` $\rightarrow$ `load_weather` $\rightarrow$ `finish`, serta cabang penanganan error (`notify_failure`, `cleanup`) dan pemicu laporan (`trigger_monitor`). |
| `dags/pipeline_monitor_report.py` | **DAG 2 (Pipeline Monitoring):** Membaca log kejadian seluruh task (`task_events.csv`) dan menghitung metrik `success`, `retry`, `failed`, serta persentase kegagalan (`failure_rate_pct`). |

### B. Modul Utilitas Pipeline (`dags/pipeline_utils/`)
| File | Fungsi |
| :--- | :--- |
| `dags/pipeline_utils/config.py` | Menyimpan konfigurasi direktori data (`RAW_DIR`, `OUTPUT_DIR`, `MONITORING_DIR`), koordinat lokasi, URL Open-Meteo API (`temperature_2m`, `relative_humidity_2m`, `precipitation`), dan daftar skenario (`normal`, `bad_data`). |
| `dags/pipeline_utils/etl_tasks.py` | Berisi fungsi inti setiap task: mengambil data JSON dari API, memvalidasi kolom wajib, mengategorikan suhu (`panas`, `hangat`, `sejuk`), mengecek kualitas data, dan menyimpan hasil akhir. |
| `dags/pipeline_utils/callbacks.py` | *Callback handler* (`on_retry`, `on_failure`, `on_success`) yang otomatis mencatat setiap status task ke dalam file monitoring dan log alert. |
| `dags/pipeline_utils/failure_sim.py` | Simulator kegagalan untuk menguji ketahanan pipeline saat dijalankan dengan skenario `bad_data` (menghapus kolom `precipitation` secara sengaja). |

### C. Konfigurasi & Output Data
| File / Folder | Fungsi |
| :--- | :--- |
| `requirements.txt` | Daftar dependensi Python tambahan yang harus diinstal di dalam *virtual environment*. |
| `.env.example` | Template variabel lingkungan (disalin menjadi `.env` sebelum menjalankan Airflow). |
| `airflow.cfg` | Konfigurasi internal Apache Airflow (lokasi folder DAG, log, dan koneksi database). |
| `data/raw/` | Menyimpan data mentah hasil ekstraksi API berformat `weather_raw_YYYYMMDD_HHMMSS.json`. |
| `data/output/weather_latest.csv` | **Output Utama ETL:** File CSV berisi data cuaca terbaru yang telah lolos validasi dan pembersihan. |
| `data/monitoring/report_latest.csv` | **Output Utama Monitoring:** Ringkasan statistik keberhasilan dan kegagalan setiap task. |
| `data/monitoring/task_events.csv` & `alerts.log` | Riwayat detail setiap eksekusi task dan catatan peringatan (*alert*) saat terjadi kegagalan. |

---

## 3. Cara Instalasi & Menjalankan di Komputer Lokal

### Langkah 1: Clone Repository & Setup Virtual Environment
Buka terminal (Ubuntu/WSL/macOS), lalu jalankan perintah berikut:

```bash
git clone [https://github.com/<username-github-anda>/UAS-Pemrograman-Airflow.git](https://github.com/<username-github-anda>/UAS-Pemrograman-Airflow.git)
cd UAS-Pemrograman-Airflow

# Buat dan aktifkan virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Instal Apache Airflow 3.x dan dependensi proyek
pip install --upgrade pip
pip install apache-airflow
pip install -r requirements.txt

# Siapkan file environment & sesuaikan path lokal di airflow.cfg
cp .env.example .env
sed -i "s|/mnt/d/UAS-Airflow/mandiri-airflow|$(pwd)|g" airflow.cfg
sed -i "s|http://localhost:8080|http://localhost:8081|g" airflow.cfg
