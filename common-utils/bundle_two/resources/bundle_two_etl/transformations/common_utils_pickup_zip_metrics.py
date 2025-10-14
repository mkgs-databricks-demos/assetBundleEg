from pyspark import pipelines as dp
from pyspark.sql.functions import col, sum, avg, count, max, min
from pyspark.sql.functions import udf
from pyspark.sql.types import FloatType
import os, sys
shared_path = spark.conf.get("commonPath") + "/common/utilities"
# # shared_path = os.getcwd() + "/../../../.."
sys.path.append(os.path.abspath(shared_path))
from utils import miles_to_kilometers

# turn miles to kilometers into a spark udf, that Spark UDFs with a sys.path.append(...) must also have that called inside the UDF to function appropriately across the cluster.  
@udf(FloatType())
def miles_to_kilometers_udf(miles):
    return miles_to_kilometers(miles)

# This file defines a sample transformation.
# Edit the sample below or add new transformations
# using "+ Add" in the file browser.


@dp.table
def common_utils_pickup_zip_metrics():

    # sys.path.append(os.path.abspath(shared_path))
    # from common.utilities.utils import miles_to_kilometers

    # # turn miles to kilometers into a spark udf, that Spark UDFs with a sys.path.append(...) must also have that called inside the UDF to function appropriately across the cluster.  
    # @udf(FloatType())
    # def miles_to_kilometers_udf(miles):
    #     return miles_to_kilometers(miles)
    
    # Read from the "common_utils_nyctaxi_trips" table, then perform some aggregations.
    return (
        spark.read.table(f"common_utils_nyctaxi_trips")
        .withColumn("distance_km", miles_to_kilometers_udf(col("trip_distance")))
        .groupBy(col("pickup_zip"))
        .agg(
            sum("fare_amount").alias("total_fare")
            ,avg("fare_amount").alias("avg_fare")
            ,max("fare_amount").alias("max_fare")
            ,min("fare_amount").alias("min_fare")
            ,count("*").alias("total_trips")
            ,avg("distance_km").alias("avg_distance_km")
        )
    )