# csv-iceberg-hourly-backup-pipeline# Automated CSV to Apache Iceberg Pipeline with Hourly Kopia Backup

## Project Overview

This project implements an automated data pipeline that reads CSV datasets, validates and transforms the data using Apache Spark, and stores it in Apache Iceberg.

It also uses Kopia to create snapshots of the Iceberg warehouse, providing backup and recovery capabilities.

The pipeline is scheduled to execute hourly using macOS LaunchAgent.

## Technologies Used

- **Python 3.11** – Pipeline development
- **Apache Spark 4.1.1 (PySpark)** – Data processing and transformation
- **Apache Iceberg 1.12.0** – Table storage and management
- **Kopia 0.23.1** – Backup and snapshot management
- **macOS LaunchAgent** – Hourly scheduling
- **Git and GitHub** – Version control

## Project Workflow

1. Read the input CSV dataset.
2. Validate required columns and timestamps.
3. Transform the data using PySpark.
4. Add an hourly partition column.
5. Store the processed data in an Apache Iceberg table.
6. Verify the stored records.
7. Create a Kopia snapshot after successful ingestion.
8. Schedule the pipeline to run every hour.

## Project Structure

```text
csv-iceberg-hourly-backup-pipeline/
│
├── data/
│   └── ADAS_EV_Dataset.csv
│
├── src/
│   ├── ingest.py
│   ├── transform.py
│   └── iceberg_writer.py
│
├── scripts/
│   └── backup.py
│
├── tests/
│
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/Thennu13/csv-iceberg-hourly-backup-pipeline.git
cd csv-iceberg-hourly-backup-pipeline
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure prerequisites

Install and configure Java 17, Apache Spark-compatible dependencies, and Kopia.

Place your input CSV file inside the `data/` directory with the expected filename:

`ADAS_EV_Dataset.csv`

Configure a Kopia repository before running the backup process.

## Run the Pipeline

Execute:

```bash
python src/iceberg_writer.py
```

The pipeline reads, validates, transforms, and writes the data into Apache Iceberg. After a successful write, it creates a Kopia snapshot of the warehouse.

## Backup and Recovery

Kopia manages incremental snapshots of the Iceberg warehouse.

List available snapshots:

```bash
kopia snapshot list
```

Restore a selected snapshot:

```bash
kopia snapshot restore <snapshot-id> ./restore-test
```

The restored data can be compared with the original warehouse to verify recovery.

## Hourly Automation

The pipeline is scheduled using macOS LaunchAgent with a 3600-second execution interval.

The scheduler runs the ingestion and backup workflow automatically while the Mac is awake and the user session is active.

## Key Features

- CSV ingestion using PySpark
- Data validation and transformation
- Hourly data partitioning
- Apache Iceberg table storage
- Automated Kopia snapshots
- Snapshot-based recovery
- Hourly scheduled execution

## Author

**Thenshree D**

GitHub: [Thennu13](https://github.com/Thennu13)