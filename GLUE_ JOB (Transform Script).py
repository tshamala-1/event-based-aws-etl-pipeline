import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext

args = getResolvedOptions(sys.argv, ['JOB_NAME'])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session

# Input from raw bucket
datasource = glueContext.create_dynamic_frame.from_options(
    connection_type="s3",
    connection_options={"paths": ["s3://etl-raw-data-bucket/"]},
    format="csv",
    format_options={"withHeader": True}
)

# (Optional) transformation
transformed_data = datasource  # Add logic here if needed

# Output to processed bucket
glueContext.write_dynamic_frame.from_options(
    frame=transformed_data,
    connection_type="s3",
    connection_options={"path": "s3://etl-processed-data-bucket/"},
    format="parquet"
)
