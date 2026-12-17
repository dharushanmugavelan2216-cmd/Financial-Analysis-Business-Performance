USE financial_analysis_db;

1.Total Sales
SELECT SUM(Sales) AS Total_Sales
FROM orders;

2.Total Profit
SELECT SUM(Profit) AS Total_Profit
FROM orders;

3.Total Orders
SELECT COUNT(*) AS Total_Orders
FROM orders;

4.Category-wise Sales
SELECT Category, SUM(Sales) AS Total_Sales
FROM orders
GROUP BY Category
ORDER BY Total_Sales DESC;

5.Region-wise Sales
SELECT Region, SUM(Sales) AS Total_Sales
FROM orders
GROUP BY Region
ORDER BY Total_Sales DESC;

6.Segment-wise Profit
SELECT Segment, SUM(Profit) AS Total_Profit
FROM orders
GROUP BY Segment
ORDER BY Total_Profit DESC;

7.Sub-Category-wise Sales
SELECT Sub_Category, SUM(Sales) AS Total_Sales
FROM orders
GROUP BY Sub_Category
ORDER BY Total_Sales DESC;

8.Monthly Sales Trend
SELECT DATE_FORMAT(Order_Date, '%Y-%m') AS Month,
       SUM(Sales) AS Total_Sales
FROM orders
GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
ORDER BY Month;

9.Top 10 Products by Sales
SELECT Product_Name, SUM(Sales) AS Total_Sales
FROM orders
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;

10.Category-wise Profit
SELECT Category, SUM(Profit) AS Total_Profit
FROM orders
GROUP BY Category
ORDER BY Total_Profit DESC;