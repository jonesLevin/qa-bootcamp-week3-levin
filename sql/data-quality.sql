
-- Every order belongs to a customer that exists
SELECT o.id AS order_id, c.id AS customer_id
FROM orders o 
LEFT JOIN customers c 
ON o.customer_id = c.id
WHERE c.id IS NULL;

-- No two customers share an email
SELECT email, COUNT(*) AS customer_count
FROM customers
WHERE email IS NOT NULL
GROUP BY email
HAVING COUNT(*) > 1;

-- Every order item has a quantity of at least 1
SELECT * 
FROM order_items oi 
WHERE oi.quantity < 1;

-- No product has a negative stock
SELECT COUNT(*)
FROM products p 
WHERE p.stock < 0;

-- Every order has atleast one item
SELECT o.id AS order_id, o.customer_id, o.status, o.created_at
FROM orders o
LEFT JOIN order_items oi ON oi.order_id = o.id
GROUP BY o.id
HAVING COUNT(oi.id) = 0;