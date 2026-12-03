
from pathlib import Path
from pyspark.sql import SparkSession


def load_csv(spark, file_path):
    """Read a CSV file into a Spark DataFrame."""

    df = (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(str(file_path))
    )

    return df


def main():
    # Find the project directory
    project_dir = Path(__file__).resolve().parents[1]

    # CSV file location
    csv_path = project_dir / "data" / "ADAS_EV_Dataset.csv"

    # Create Spark session
    spark = (
        SparkSession.builder
        .appName("CSVIngestion")
        .master("local[*]")
        .getOrCreate()
    )

    try:
        df = load_csv(spark, csv_path)

        print("CSV successfully loaded!")
        print("Total rows:", df.count())
        print("Total columns:", len(df.columns))

        df.printSchema()
        df.show(5, truncate=False)

    finally:
        spark.stop()


if __name__ == "__main__":
    main()
