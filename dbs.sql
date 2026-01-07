CREATE DATABASE shopping_mart;
USE shopping_mart;

CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    price DECIMAL(10,2) NOT NULL,
    quantity INT NOT NULL
);

CREATE TABLE customers (
    customer_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    mobile VARCHAR(15)
);

CREATE TABLE sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    customer_id INT,
    total_amount DECIMAL(10,2),
    sale_date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE sale_items (
    item_id INT AUTO_INCREMENT PRIMARY KEY,
    sale_id INT,
    product_id INT,
    quantity INT,
    price DECIMAL(10,2),
    FOREIGN KEY (sale_id) REFERENCES sales(sale_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

USE shopping_mart;
SELECT * FROM products;

SELECT DATE(sale_date), SUM(total_amount)
FROM sales
GROUP BY DATE(sale_date);

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,
    role VARCHAR(20)
);

INSERT INTO users (username, password, role)
VALUES ('admin', 'admin123', 'admin');

INSERT INTO users (username, password, role) VALUES
('cashier1', 'cashier123', 'cashier'),
('manager', 'manager123', 'manager');

INSERT INTO customers (name, mobile) VALUES
('Rahul Sharma', '9876543210'),
('Anita Verma', '9123456780'),
('Amit Kumar', '9988776655'),
('Sneha Patel', '9090909090'),
('Rohit Singh', '9012345678');

INSERT INTO products (name, category, price, quantity) VALUES
('Basmati Rice 5kg', 'Grocery', 550.00, 40),
('Sunflower Oil 1L', 'Grocery', 160.00, 60),
('Sugar 1kg', 'Grocery', 48.00, 80),
('Milk 1L', 'Dairy', 60.00, 100),
('Bread', 'Bakery', 35.00, 50),
('Eggs (12 pcs)', 'Poultry', 85.00, 70),
('Tea Powder 250g', 'Beverages', 120.00, 45),
('Soap Bar', 'Personal Care', 30.00, 150),
('Shampoo 180ml', 'Personal Care', 140.00, 90),
('Toothpaste', 'Personal Care', 95.00, 110);

INSERT INTO sales (customer_id, total_amount, sale_date) VALUES
(1, 370.00, '2026-01-01 10:15:00'),
(2, 695.00, '2026-01-02 12:40:00'),
(3, 260.00, '2026-01-02 18:20:00'),
(4, 480.00, '2026-01-03 11:10:00');

INSERT INTO sale_items (sale_id, product_id, quantity, price) VALUES
(1, 2, 1, 160.00),
(1, 4, 2, 60.00),
(1, 5, 1, 35.00),
(2, 1, 1, 550.00),
(2, 3, 3, 48.00),
(3, 6, 2, 85.00),
(3, 8, 3, 30.00),
(4, 7, 2, 120.00),
(4, 10, 2, 95.00);
