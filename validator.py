# validator.py
from pyspark.sql.functions import col, current_timestamp

def clean_telemetry(df):
    """
    Standard data validation tool for Zerobus streaming data.
    1. Removes any rows where critical identifiers are missing.
    2. Enforces non-negative temperatures.
    3. Stamps the row with ingestion processing time.
    """
    cleaned_df = df.filter(
        (col("booking_id").isNotNull()) & 
        (col("temperature") >= 0)
    ).withColumn("processed_at", current_timestamp())
    
    return cleaned_df
