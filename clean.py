import pandas as pd

# Exercise 1: Inspect
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# Data Quality Issues:
#1: Missing values in every column besides 'Product Category' and 'Unit Price'
#2:'Unit Price' column should be a float instead of a string and 'Order Date' should be a datetime instead of a string.
#3:String columns like 'Unit Price' and 'Order Date' likely contain formatting inconsistencies

#Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())