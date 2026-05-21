create database pizza;

use pizza;

CREATE TABLE pizza_sales (
pizza_id INT,
order_id INT,
pizza_name_id VARCHAR(50),
quantity INT,
order_date VARCHAR(20),
order_time VARCHAR(20),
unit_price DECIMAL(10,2),
total_price DECIMAL(10,2),
pizza_size VARCHAR(10),
pizza_category VARCHAR(50),
pizza_ingredients TEXT,
pizza_name VARCHAR(100)
);

select * from pizza_sales;


SET SQL_SAFE_UPDATES = 0;
UPDATE pizza_sales
SET order_date = STR_TO_DATE(order_date,'%Y-%m-%d');


select sum(total_price) AS TOTAL_REVENUE from pizza_sales;


select COUNT(Distinct order_id) AS TOTAL_ORDERS from pizza_sales;


select sum(quantity) AS TOTAL_PIZZAS_SOLD from pizza_sales;


select sum(total_price)/count(Distinct order_id) AS AVERAGE_ORDER_VALUE from pizza_sales;


select 
CAST(sum(quantity) AS FLOAT)/count(Distinct order_id) AS AVERAGE_PIZZAS_PER_ORDER from pizza_sales;


SELECT 
    DAYNAME(order_date) AS DAY_NAME,
    COUNT(DISTINCT order_id) AS TOTAL_ORDERS
FROM pizza_sales
GROUP BY DAYNAME(order_date)
ORDER BY TOTAL_ORDERS DESC;


SELECT 
    MONTHNAME(order_date) AS MONTH_NAME,
    COUNT(DISTINCT order_id) AS TOTAL_ORDERS
FROM pizza_sales
GROUP BY MONTH(order_date), MONTHNAME(order_date)
ORDER BY MONTH(order_date);

select
pizza_category,
sum(total_price) AS TOTAL_SALES,
sum(total_price)*100.0/
(select sum(total_price) from pizza_sales) AS REVENUE_PERCENTAGE
from pizza_sales
GROUP BY pizza_category
ORDER BY REVENUE_PERCENTAGE DESC;



select
pizza_size,
sum(total_price) AS TOTAL_SALES,
sum(total_price)*100.0/
(select sum(total_price) from pizza_sales) AS REVENUE_PERCENTAGE
from pizza_sales
GROUP BY pizza_size
ORDER BY REVENUE_PERCENTAGE DESC;


select pizza_category,
sum(quantity) AS TOTAL_PIZZAS_SOLD
from pizza_sales
GROUP BY pizza_category
ORDER BY TOTAL_PIZZAS_SOLD DESC;


SELECT 
    pizza_name,
    SUM(total_price) AS total_revenue
FROM pizza_sales
GROUP BY pizza_name
ORDER BY total_revenue DESC
LIMIT 5;


SELECT 
    pizza_name,
    SUM(quantity) AS total_quantity
FROM pizza_sales
GROUP BY pizza_name
ORDER BY total_quantity DESC
LIMIT 5;


SELECT 
    pizza_name,
    COUNT(DISTINCT order_id) AS total_orders
FROM pizza_sales
GROUP BY pizza_name
ORDER BY total_orders DESC
LIMIT 5;



SELECT 
    pizza_name,
    SUM(total_price) AS total_revenue
FROM pizza_sales
GROUP BY pizza_name
ORDER BY total_revenue ASC
LIMIT 5;


SELECT 
    pizza_name,
    SUM(quantity) AS total_quantity
FROM pizza_sales
GROUP BY pizza_name
ORDER BY total_quantity ASC
LIMIT 5;


SELECT 
    pizza_name,
    COUNT(DISTINCT order_id) AS total_orders
FROM pizza_sales
GROUP BY pizza_name
ORDER BY total_orders ASC
LIMIT 5;