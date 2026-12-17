import pandas as pd

# Excel file path
file_path = "Financial_Analysis_Cleaned.xlsx"

# Read Excel data
df = pd.read_excel(file_path, sheet_name="clean_data")

# Display basic information
print("Excel Connected Successfully!")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))

# Display first 5 records
print("\nFirst 5 Records:")
print(df.head())

# Display column names
print("\nColumn Names:")
print(df.columns.tolist())


# Total Sales
print("\nTotal Sales:")
print(df["Sales"].sum())

# Total Profit
print("\nTotal Profit:")
print(df["Profit"].sum())

# Category-wise Sales
print("\nCategory-wise Sales:")
print(df.groupby("Category")["Sales"].sum())

# Region-wise Sales
print("\nRegion-wise Sales:")
print(df.groupby("Region")["Sales"].sum())

# Segment-wise Profit
print("\nSegment-wise Profit:")
print(df.groupby("Segment")["Profit"].sum())


import matplotlib.pyplot as plt


# Category-Wise Sales Analysis
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(8, 5))
category_sales.plot(kind="bar", color="skyblue")

plt.title("Category-wise Sales Analysis")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Region-wise Sales Analysis
region_sales = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8, 5))
region_sales.plot(kind="bar", color="orange")

plt.title("Region-wise Sales Analysis")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Segment-wise Profit Analysis
segment_profit = df.groupby("Segment")["Profit"].sum()

plt.figure(figsize=(8, 5))
segment_profit.plot(kind="bar", color="mediumseagreen")

plt.title("Segment-wise Profit Analysis")
plt.xlabel("Customer Segment")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


# Monthly Sales Trend
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

monthly_sales = df.groupby(
    df["Order_Date"].dt.to_period("M")
)["Sales"].sum()

plt.figure(figsize=(10, 5))
monthly_sales.plot(kind="line", marker="o", color="purple")

plt.title("Monthly Sales Trend Analysis")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.show()


import seaborn as sns


#  Discount vs Profit
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Discount",
    y="Profit",
    hue="Category"
)

plt.title("Discount vs Profit Analysis")
plt.xlabel("Discount")
plt.ylabel("Profit")
plt.tight_layout()
plt.show()


# Sales Distribution Analysis
plt.figure(figsize=(8, 5))

sns.histplot(
    data=df,
    x="Sales",
    bins=30,
    kde=True,
    color="teal"
)

plt.title("Sales Distribution Analysis")
plt.xlabel("Sales")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()


# Category-wise Profit Analysis
plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="Category",
    y="Profit",
    estimator="sum",
    errorbar=None,
    hue="Category",
    legend=False,
    palette="Set2"
)

plt.title("Category-wise Profit Analysis")
plt.xlabel("Category")
plt.ylabel("Total Profit")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()


