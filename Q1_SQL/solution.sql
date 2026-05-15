-- Q1: Fetch all OrderDate values for customers whose ContactName
-- contains the word "Antonio" anywhere in the name.
--
-- Approach:
-- 1. OrderDate exists in Orders table
-- 2. ContactName exists in Customers table
-- 3. Both tables are joined using CustomerID
-- 4. LIKE '%Antonio%' is used to match names containing Antonio anywhere

SELECT o.OrderDate
FROM Orders o
JOIN Customers c
    ON o.CustomerID = c.CustomerID
WHERE c.ContactName LIKE '%Antonio%';
