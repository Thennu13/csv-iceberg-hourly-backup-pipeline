
from pyspark.sql.functions import col, date_trunc


def validate_and_transform(df):
    """Validate CSV data and prepare it for hourly partitioning."""

    required_columns = [
        "timestamp",
        "speed_kmh",
        "acceleration_mps2",
        "brake_intensity",
        "battery_level",
        "energy_consumption",
        "regen_braking_usage",
        "lane_deviation",
        "obstacle_distance",
        "traffic_density",
        "weather_condition",
        "road_type",
        "steering_angle",
        "reaction_time",
        "ADAS_output"
    ]

    # Check required columns
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(f"Missing columns: {missing_columns}")

    # Check for missing timestamps
    null_timestamps = df.filter(
        col("timestamp").isNull()
    ).count()

    if null_timestamps > 0:
        raise ValueError(
            f"Found {null_timestamps} rows with missing timestamps"
        )

    # Add an hourly partition column
    transformed_df = df.withColumn(
        "event_hour",
        date_trunc("hour", col("timestamp"))
    )

    print("Data validation successful!")
    print("Total records:", transformed_df.count())
    print("Hourly partition column added.")

    return transformed_df
