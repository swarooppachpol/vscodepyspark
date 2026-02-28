from pyspark.sql import SparkSession

# Create Spark Session
spark = SparkSession.builder \
    .appName("CreateDataFrameExample") \
    .getOrCreate()

# Sample data (5 rows)
data = [
    (1, "Ashok", 25),
    (2, "Ravi", 30),
    (3, "Priya", 28),
    (4, "Neha", 24),
    (5, "Amit", 27)
]

# Define column names
columns = ["id", "name", "age"]

# Create DataFrame
df = spark.createDataFrame(data, columns)

# Show DataFrame
print(df.show())




# Basic CSV
df_csv = spark.read.csv(r"C:\Users\admin\Desktop\Python new batch\PYSPARK\Hotel Reservations.csv", header=True, inferSchema=True)
print(df_csv.show())

# With delimiter(text.csv)
df_csv = spark.read.option("delimiter", ",").csv(r"C:\Users\admin\Desktop\Python new batch\PYSPARK\adv.csv", header=True, inferSchema=True)

print(df_csv.show())




# Simple JSON
df_json = spark.read.json(r"C:\Users\admin\Desktop\Python new batch\PYSPARK\sample1.json").cache()
print(df_json.show())


# Multiline JSON
df_json = spark.read.option("multiline", True).json(r"C:\Users\admin\Desktop\Python new batch\PYSPARK\sample2.json").cache()
print(df_json.show())


# Each line as one record
df_text = spark.read.text(r"C:\Users\admin\Desktop\Python new batch\PYSPARK\textfile.txt")
df_text.show(truncate=False)

# For delimited text (e.g., tab-separated)
df_text = spark.read.option("delimiter", ",").csv(r"C:\Users\admin\Desktop\Python new batch\PYSPARK\textfile.txt", header=True, inferSchema=True)
df_text.show()


#df_mysql = spark.read.format("jdbc") \
 #   .option("url", "jdbc:mysql://localhost:3306/your_database") \
  #  .option("driver", "com.mysql.cj.jdbc.Driver") \
   # .option("dbtable", "your_table_name") \
   # .option("user", "your_username") \
   # .option("password", "your_password") \
    #.load()

#df_mysql.show()


#df_oracle = spark.read.format("odbc") \
 #   .option("url", "jdbc:oracle:thin:@//hostname:1521/servicename") \
  #  .option("driver", "oracle.jdbc.driver.OracleDriver") \
   # .option("dbtable", "your_table_name") \
   # .option("user", "your_username") \
   # .option("password", "your_password") \
   # .load()

#df_oracle.show()

# Example transformation
#df=df_csv.select("id", "name").filter(df_csv["id"] > 100).show()

# Save back as CSV or Parquet
#df.write.mode("overwrite").csv("output/path/csv_output")
#df.write.mode("overwrite").parquet("output/path/parquet_output")