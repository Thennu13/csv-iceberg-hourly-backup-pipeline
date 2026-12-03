
from pathlib import Path
import subprocess
from pyspark.sql import SparkSession

from ingest import load_csv
from transform import validate_and_transform


def create_spark_session():
    project_dir = Path(__file__).resolve().parents[1]

    return (
        SparkSession.builder
        .appName("CSVToIcebergPipeline")
        .master("local[*]")
        .config(
            "spark.jars.packages",
            "org.apache.iceberg:iceberg-spark-runtime-4.1_2.13:1.12.0"
        )
        .config(
            "spark.sql.extensions",
            "org.apache.iceberg.spark.extensions.IcebergSparkSessionExtensions"
        )
        .config(
            "spark.sql.catalog.local",
            "org.apache.iceberg.spark.SparkCatalog"
        )
        .config("spark.sql.catalog.local.type", "hadoop")
        .config(
            "spark.sql.catalog.local.warehouse",
            str(project_dir / "warehouse")
        )
        .getOrCreate()
    )


def main():
    project_dir = Path(__file__).resolve().parents[1]
    csv_path = project_dir / "data" / "ADAS_EV_Dataset.csv"

    spark = create_spark_session()

    try:
        # Stage 1: Read CSV
        df = load_csv(spark, csv_path)

        # Stage 2: Validate and transform
        transformed_df = validate_and_transform(df)

        # Stage 3: Create Iceberg namespace
        spark.sql("CREATE NAMESPACE IF NOT EXISTS local.demo")

        # Stage 4: Write data to Iceberg
        table_name = "local.demo.adas_events"

        (
            transformed_df.writeTo(table_name)
            .using("iceberg")
            .partitionedBy("event_hour")
            .createOrReplace()
        )

        print("Data successfully written to Iceberg!")

        # Verify the table
        spark.sql(f"SELECT * FROM {table_name}").show(5, truncate=False)

        print("Iceberg record count:",
              spark.table(table_name).count())
        warehouse_path = project_dir / "warehouse"

        print("Starting Kopia backup...")

        subprocess.run(
            ["kopia", "snapshot", "create", str(warehouse_path)],
            check=True
)

        print("Kopia backup completed successfully!")

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
