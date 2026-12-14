PRAGMA table_info(customers);
PRAGMA table_info(products);
PRAGMA table_info(orders);
PRAGMA table_info(order_items);

-- 1. Every order belongs to a customer that exists
SELECT *
FROM orders
WHERE customer_id NOT IN (
    SELECT id
    FROM customers
);
-- Rule broken - Three orders reference customer IDs that do not exist in the customers table.

-- 2. No two customers share an email address
SELECT email, COUNT(*) AS duplicate_count
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;
-- Rule broken - Two email addresses are duplicated, each appearing twice in the customers table. 

-- 3. Every order item has a quantity of at least 1
SELECT *
FROM order_items
WHERE quantity < 1;
-- Rule broken - 4 order items had quantities less than one. Two have zero quantity and two have negative quantities.


-- 4. No product has negative stock
SELECT *
FROM products
WHERE stock < 0;

SELECT *
FROM products
WHERE stock >= 0;
-- Rule holds - Returns no data or zero rows. No products with negative stock were found in the database.


-- 5. Every order has at least one item
SELECT *
FROM orders o
WHERE NOT EXISTS (
    SELECT 1
    FROM order_items oi
    WHERE oi.order_id = o.id
);
-- Rule broken - Two orders have no corresponding records in the order_items table.

-- 6. Every order Must have atleast one order item
SELECT o.id
FROM orders o
LEFT JOIN order_items oi
ON o.id = oi.order_id
WHERE oi.order_id IS NULL;

-- 7. Every product shoudl have a unit price greater than 0
SELECT *
FROM products
WHERE price <= 0;

-- 8 Order Status should only accept (shipped,delivered,pending,cancelled)
SELECT COUNT(id), status
FROM orders
GROUP BY status;





-- Temporary Runs and more testing to proof the test.
SELECT *
FROM products
WHERE stock <1;

-- 


