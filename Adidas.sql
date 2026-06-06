
--Dòng sản phẩm mang lại Total Sales cao nhất.
Select top 1 Product,sum(Total_Sales) AS Tổng_Số_Lượng from DataAdidas group by Product 

select * from DataAdidas
--Phần trăm đóng góp doanh thu của các kênh In-store so với Online.
SELECT 
    Sales_Method,
    SUM(CAST(Total_Sales AS FLOAT)) AS Total_Revenue,
    ROUND(SUM(CAST([Total_Sales] AS FLOAT)) * 100.0 / (SELECT SUM(CAST([Total_Sales] AS FLOAT)) FROM DataAdidas), 2) AS Percentage_Contribution_Percent
FROM 
    DataAdidas
GROUP BY 
    [Sales_Method]
ORDER BY 
    Total_Revenue DESC;