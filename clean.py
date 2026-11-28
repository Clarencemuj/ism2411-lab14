#Self Assessment Questions  
#1: I would say flag was the most ambiguous cleaning decision because, it isn't like drop or fill where there is a noticable difference in the columns but a value can be flagged and you would think it makes sense until you go deeper and realize why it was flagged. I would want to check why the value was flagged and how the dataset is affected by the decision.
#2 I would think so because I described my reasoning without much complex jargon. Also, I wrote the comments with what would make logical sense like how you would assume the negative values in unit price would be because of returns and refunds.
#3 I didn't expect the negative values in unit price and the maximum quantity order of 9,999 because I would assume the unit price would be positive and the quantity order to not be as high as it was placed.

import pandas as pd

# Exercise 1: Inspect
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# Data Quality Issues:
#1: Customer ID has 362 values missing (7.54%), Region has 111 values missing (2.31%), Quantity Sold has 94 values missing (1.96%), Order ID has 31 values missing (0.65%), and Order Date has 25 values missing (0.52%), while Product Category and Unit Price have none missing
#2:'Unit Price' column should be a float instead of a string and 'Order Date' should be a datetime instead of a string
#3:String columns like 'Unit Price' and 'Order Date' likely contain formatting inconsistencies

#Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

#Exercise 3
print("Shape before:", df.shape)

#Fill missing 'quantity_sold' values with the mean so we keep the remaining order fields instead of removing the entire row
qty_numeric = pd.to_numeric(df["quantity_sold"], errors="coerce")
df["quantity_sold"] = qty_numeric.fillna(qty_numeric.mean())

# Drops rows missing identifiers because an order record without an order ID or order date cannot be reliably tracked.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)
print(df[["order_id", "order_date", "quantity_sold"]].isnull().sum())

#Exercise 4
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("NaT count in order_date:", df["order_date"].isna().sum())

df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].round().astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# Exercise 5: Check duplicates
dup_count = df.duplicated().sum()
print("Duplicate rows:", dup_count)

if dup_count > 0:
    df = df.drop_duplicates()

print("Shape after duplicate check:", df.shape)

#Exercise 6
print(df.describe())

# Suspicious statistics & business explanations:
# 1. Negative values in unit_price (-1774.99) and revenue (-3268.00) likely represent customer returns, refunds, or price adjustments where money went back to customers rather than being sold directly.
# 2. High max in quantity_sold (9999.0) and revenue (59994.0) is probably because the quantity of 9,999 is a manual placeholder value and not a real order, inflating the maximum revenue value.
# 3. Mean is much higher than the median probably because most orders are small, but a few very large orders pull the average up.

# Drop rows where quantity_sold == 9999 because 9,999 is a placeholder entry error, while keeping negative revenue rows since those represent returns/refunds.
df = df[df["quantity_sold"] != 9999]

print("Shape after dropping 9,999 placeholder rows:", df.shape)

# Exercise 7
df.to_csv("data/clean_sales.csv", index=False)

df_reloaded = pd.read_csv("data/clean_sales.csv")
print(df_reloaded.info())

df_parsed = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(df_parsed.info())