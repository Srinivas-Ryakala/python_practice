from pyspark.sql import SparkSession
# import os
# os.environ["PYSPARK_PYTHON"] = r"C:\\Users\\Srinivas Ryakala\\AppData\\Local\\Programs\\Python\\python.exe"
# os.environ["PYSPARK_DRIVER_PYTHON"] = r"C:\\Users\\Srinivas Ryakala\\AppData\\Local\\Programs\\Python\\python.exe"

spark=SparkSession.builder.appName("First program").getOrCreate()

rdd=spark.sparkContext.parallelize([1,2],2)
new_rdd=rdd.map(lambda x:x+2)
print(new_rdd)
print(new_rdd.collect())

