-- Seed data for sample tables
-- Customers data
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('John', 'Doe', 'john.doe@email.com', '555-0101', '123 Main St', 'New York', 'NY', '10001', 'USA');
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('Jane', 'Smith', 'jane.smith@email.com', '555-0102', '456 Oak Ave', 'Los Angeles', 'CA', '90001', 'USA');
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('Bob', 'Johnson', 'bob.johnson@email.com', '555-0103', '789 Pine Rd', 'Chicago', 'IL', '60601', 'USA');
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('Alice', 'Williams', 'alice.williams@email.com', '555-0104', '321 Elm St', 'Houston', 'TX', '77001', 'USA');
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('Charlie', 'Brown', 'charlie.brown@email.com', '555-0105', '654 Maple Dr', 'Phoenix', 'AZ', '85001', 'USA');
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('Diana', 'Davis', 'diana.davis@email.com', '555-0106', '987 Cedar Ln', 'Philadelphia', 'PA', '19101', 'USA');
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('Edward', 'Miller', 'edward.miller@email.com', '555-0107', '147 Birch Way', 'San Antonio', 'TX', '78201', 'USA');
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('Fiona', 'Wilson', 'fiona.wilson@email.com', '555-0108', '258 Spruce Ct', 'San Diego', 'CA', '92101', 'USA');
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('George', 'Moore', 'george.moore@email.com', '555-0109', '369 Willow Pl', 'Dallas', 'TX', '75201', 'USA');
INSERT INTO customers (first_name, last_name, email, phone, address, city, state, zip_code, country) VALUES
('Helen', 'Taylor', 'helen.taylor@email.com', '555-0110', '741 Aspen Blvd', 'San Jose', 'CA', '95101', 'USA');

-- Products data
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('Laptop Pro 15', 'High-performance laptop with 16GB RAM and 512GB SSD', 'Electronics', 1299.99, 50, 'TechCorp Inc');
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('Wireless Mouse', 'Ergonomic wireless mouse with 2-year battery life', 'Electronics', 29.99, 200, 'TechCorp Inc');
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('Mechanical Keyboard', 'RGB mechanical keyboard with Cherry MX switches', 'Electronics', 149.99, 75, 'TechCorp Inc');
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('Office Chair', 'Ergonomic office chair with lumbar support', 'Furniture', 299.99, 30, 'FurniturePlus');
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('Standing Desk', 'Adjustable height standing desk', 'Furniture', 599.99, 20, 'FurniturePlus');
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('Coffee Maker', 'Programmable coffee maker with timer', 'Appliances', 79.99, 100, 'HomeGoods Co');
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('Desk Lamp', 'LED desk lamp with adjustable brightness', 'Furniture', 39.99, 150, 'HomeGoods Co');
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('Monitor 27"', '4K UHD monitor with HDR support', 'Electronics', 449.99, 40, 'TechCorp Inc');
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('USB-C Hub', '7-in-1 USB-C hub with HDMI and SD card reader', 'Electronics', 49.99, 120, 'TechCorp Inc');
INSERT INTO products (product_name, description, category, unit_price, stock_quantity, supplier) VALUES
('Webcam HD', '1080p webcam with noise cancellation', 'Electronics', 89.99, 80, 'TechCorp Inc');

-- Orders data
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(1, TO_DATE('2024-01-15', 'YYYY-MM-DD'), 'COMPLETED', 1299.99, '123 Main St, New York, NY 10001');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(2, TO_DATE('2024-01-16', 'YYYY-MM-DD'), 'COMPLETED', 179.98, '456 Oak Ave, Los Angeles, CA 90001');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(3, TO_DATE('2024-01-17', 'YYYY-MM-DD'), 'PENDING', 899.98, '789 Pine Rd, Chicago, IL 60601');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(4, TO_DATE('2024-01-18', 'YYYY-MM-DD'), 'COMPLETED', 299.99, '321 Elm St, Houston, TX 77001');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(5, TO_DATE('2024-01-19', 'YYYY-MM-DD'), 'SHIPPED', 649.98, '654 Maple Dr, Phoenix, AZ 85001');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(1, TO_DATE('2024-01-20', 'YYYY-MM-DD'), 'COMPLETED', 79.99, '123 Main St, New York, NY 10001');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(6, TO_DATE('2024-01-21', 'YYYY-MM-DD'), 'PENDING', 139.98, '987 Cedar Ln, Philadelphia, PA 19101');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(7, TO_DATE('2024-01-22', 'YYYY-MM-DD'), 'COMPLETED', 529.98, '147 Birch Way, San Antonio, TX 78201');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(8, TO_DATE('2024-01-23', 'YYYY-MM-DD'), 'SHIPPED', 599.99, '258 Spruce Ct, San Diego, CA 92101');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(9, TO_DATE('2024-01-24', 'YYYY-MM-DD'), 'COMPLETED', 89.99, '369 Willow Pl, Dallas, TX 75201');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(10, TO_DATE('2024-01-25', 'YYYY-MM-DD'), 'COMPLETED', 1249.98, '741 Aspen Blvd, San Jose, CA 95101');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(2, TO_DATE('2024-01-26', 'YYYY-MM-DD'), 'PENDING', 229.97, '456 Oak Ave, Los Angeles, CA 90001');
INSERT INTO orders (customer_id, order_date, status, total_amount, shipping_address) VALUES
(3, TO_DATE('2024-01-27', 'YYYY-MM-DD'), 'COMPLETED', 449.99, '789 Pine Rd, Chicago, IL 60601');

-- Order Items data
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(1, 1, 1, 1299.99);  -- Order 1: 1 Laptop
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(2, 2, 2, 29.99);  -- Order 2: 2 Mice
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(2, 3, 1, 149.99);  -- Order 2: 1 Keyboard
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(3, 5, 1, 599.99);  -- Order 3: 1 Standing Desk
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(3, 4, 1, 299.99);  -- Order 3: 1 Office Chair
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(4, 4, 1, 299.99);  -- Order 4: 1 Office Chair
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(5, 8, 1, 449.99);  -- Order 5: 1 Monitor
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(5, 9, 4, 49.99);  -- Order 5: 4 USB-C Hubs
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(6, 6, 1, 79.99);  -- Order 6: 1 Coffee Maker
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(7, 2, 3, 29.99);  -- Order 7: 3 Mice
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(7, 7, 1, 39.99);  -- Order 7: 1 Desk Lamp
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(8, 10, 3, 89.99);  -- Order 8: 3 Webcams
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(8, 3, 2, 149.99);  -- Order 8: 2 Keyboards
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(9, 5, 1, 599.99);  -- Order 9: 1 Standing Desk
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(10, 1, 1, 1299.99);  -- Order 10: 1 Laptop (partial - should calculate total)
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(11, 2, 5, 29.99);  -- Order 11: 5 Mice
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(11, 7, 2, 39.99);  -- Order 11: 2 Desk Lamps
INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
(12, 8, 1, 449.99);  -- Order 12: 1 Monitor

-- Update order totals based on order items (optional - can be done via trigger or procedure)
UPDATE orders o
SET total_amount = (
    SELECT NVL(SUM(subtotal), 0)
    FROM order_items oi
    WHERE oi.order_id = o.order_id
);

COMMIT;

