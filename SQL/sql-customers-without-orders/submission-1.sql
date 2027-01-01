-- Write your query below

SELECT name FROM customers as c left JOIN orders as o ON c.id = o.customer_id WHERE o.id is NULL;