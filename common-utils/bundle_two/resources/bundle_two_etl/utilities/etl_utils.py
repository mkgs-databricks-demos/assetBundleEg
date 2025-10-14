"""
The 'utilities' folder contains Python modules.
Keeping them separate provides a clear overview
of utilities you can reuse across your transformations.
"""
from pyspark.sql.functions import udf
from pyspark.sql.types import FloatType
import os
import sys
shared_path = spark.conf.get("commonPath")
# shared_path = os.getcwd() + "/../../../.."
sys.path.append(shared_path)
from common.utilities.utils import miles_to_kilometers

# turn miles to kilometers into a spark udf, that Spark UDFs with a sys.path.append(...) must also have that called inside the UDF to function appropriately across the cluster.  
@udf(FloatType())
def miles_to_kilometers_udf(miles):
    return miles_to_kilometers(miles)

