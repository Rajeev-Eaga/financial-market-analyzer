-- Financial Market & Company Performance Analyzer
-- SQL Queries for analyzing 5 major companies (2020-2024)

-- Query 1: Average profit margin by company
-- Shows which company is most profitable on average
SELECT company, ROUND(AVG(profit_margin), 2) AS avg_profit_margin
FROM financials
GROUP BY company
ORDER BY avg_profit_margin DESC;

-- Query 2: Total revenue by company across all 5 years
-- Shows which company generated the most total revenue
SELECT company, SUM(revenue) AS total_revenue
FROM financials
GROUP BY company
ORDER BY total_revenue DESC;

-- Query 3: Which year had the highest total revenue across all 5 companies combined?
-- Identifies the strongest year overall for all companies
SELECT year, SUM(revenue) AS highest_total_revenue
FROM financials
GROUP BY year
ORDER BY highest_total_revenue DESC
LIMIT 1;

-- Query 4: Top 3 highest net income single year performances across all companies
-- Shows the best individual year performances
SELECT company, net_income, year
FROM financials
ORDER BY net_income DESC
LIMIT 3;

-- Query 5: Average net income per company sorted highest to lowest
-- Shows which companies generate the most profit on average
SELECT company, AVG(net_income) AS avg_net_income
FROM financials
GROUP BY company
ORDER BY avg_net_income DESC;

-- Query 6: Company with lowest average profit margin
-- Identifies the least profitable company
SELECT company, AVG(profit_margin) AS avg_profit_margin
FROM financials
GROUP BY company
ORDER BY avg_profit_margin ASC
LIMIT 1;