# test_validator.py
import pytest
from pyspark.sql import SparkSession
from validator import clean_telemetry

@pytest.fixture(scope="session")
def spark_session():
    # Targets the active workspace Spark environment
    return SparkSession.builder.getOrCreate()

def test_clean_telemetry_drops_nulls_and_negatives(spark_session):
    # 1. Create a dummy testing dataset mimicking bad upstream data
    test_data = [
        (1001, 25.5),   # Valid row
        (None, 14.2),   # Invalid: Null booking_id
        (1002, -5.0)    # Invalid: Negative temperature
    ]
    columns = ["booking_id", "temperature"]
    raw_df = spark_session.createDataFrame(test_data, schema=columns)
    
    # 2. Run your skill's cleaning script
    processed_df = clean_telemetry(raw_df)
    results = processed_df.collect()
    
    # 3. Assertions: Verify that only the valid row survived
    assert len(results) == 1
    assert results[0]["booking_id"] == 1001
    assert "processed_at" in processed_df.columns
