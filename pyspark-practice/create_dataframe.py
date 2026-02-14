"""
Problem Statement:
Perform Inner Join between two DataFrames on 'id' column.
"""

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("JoinPractice").getOrCreate()

# Sample Data
employees = [(1, "Rahul"), (2, "Amit"), (3, "John")]
departments = [(1, "IT"), (2, "HR")]

emp_df = spark.createDataFrame(employees, ["id", "name"])
dept_df = spark.createDataFrame(departments, ["id", "department"])

# Inner Join
result_df = emp_df.join(dept_df, on="id", how="inner")

result_df.show()

"""
Explanation:
- join() is used to combine two DataFrames
- on="id" specifies join column
- how="inner" performs inner join
"""
