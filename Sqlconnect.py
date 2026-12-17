import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="your_username",
    password="YOUR_PASSWORD",
    database="financial_analysis_db"
)

print("MySQL connected successfully!")

cursor = mydb.cursor()

# Total Orders
cursor.execute("SELECT COUNT(*) FROM orders")

result = cursor.fetchone()

print("Total Orders:", result[0])


# Total Sales
cursor.execute("SELECT SUM(Sales) FROM orders")

result = cursor.fetchone()

print("Total Sales:", result[0])


# Total Profit
cursor.execute("SELECT SUM(Profit) FROM orders")

result = cursor.fetchone()

print("Total Profit:", result[0])


# Category-wise Sales
cursor.execute("""
SELECT Category, SUM(Sales)
FROM orders
GROUP BY Category
""")

result = cursor.fetchall()

print("Category-wise Sales:")
for row in result:
    print(row)


# Region-wise Sales
cursor.execute("""
SELECT Region, SUM(Sales)
FROM orders
GROUP BY Region
""")

result = cursor.fetchall()

print("Region-wise Sales:")
for row in result:
    print(row)


# Segment-wise Profit
cursor.execute("""
SELECT Segment, SUM(Profit)
FROM orders
GROUP BY Segment
""")

result = cursor.fetchall()

print("Segment-wise Profit:")
for row in result:
    print(row)


# Sub-Category-wise Sales
cursor.execute("""
SELECT Sub_Category, SUM(Sales)
FROM orders
GROUP BY Sub_Category
""")
result = cursor.fetchall()
print("Sub-Category-wise Sales:")
for row in result:
    print(row)


# Monthly Sales Trend
cursor.execute("""
SELECT DATE_FORMAT(Order_Date, '%Y-%m'), SUM(Sales)
FROM orders
GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
ORDER BY DATE_FORMAT(Order_Date, '%Y-%m')
""")
result = cursor.fetchall()
print("Monthly Sales Trend:")
for row in result:
    print(row)


# Top 10 Products by Sales
cursor.execute("""
SELECT Product_Name, SUM(Sales)
FROM orders
GROUP BY Product_Name
ORDER BY SUM(Sales) DESC
LIMIT 10
""")
result = cursor.fetchall()
print("Top 10 Products by Sales:")
for row in result:
    print(row)


# Category-wise Profit
cursor.execute("""
SELECT Category, SUM(Profit)
FROM orders
GROUP BY Category
""")
result = cursor.fetchall()
print("Category-wise Profit:")
for row in result:
    print(row)

cursor.close()
mydb.close()
