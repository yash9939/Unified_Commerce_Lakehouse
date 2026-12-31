-- Creating Database 
CREATE DATABASE shopsphere;

USE shopsphere;

SELECT DATABASE();

-- Customers Table
CREATE TABLE customers(
	customer_id VARCHAR(20) PRIMARY KEY,
	first_name VARCHAR(100) NOT NULL,
    last_name VARCHAR(100) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    phone_number VARCHAR(30),
    city VARCHAR(100),
    state VARCHAR(100),
    country VARCHAR(100) NOT NULL,
    registration_date DATE NOT NULL
);

-- Products Table
CREATE TABLE products(
	product_id VARCHAR(20) PRIMARY KEY,
    product_name VARCHAR(255) NOT NULL UNIQUE,
    category VARCHAR(100) NOT NULL,
    brand VARCHAR(100) NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,
    cost_price DECIMAL(12,2) NOT NULL,
    created_at DATETIME NOT NULL,
    CONSTRAINT chk_product_price CHECK(unit_price > 0),
    CONSTRAINT chk_product_cost CHECK(cost_price > 0 AND cost_price < unit_price)
);

-- Stores Table
CREATE TABLE stores(
	store_id VARCHAR(20) PRIMARY KEY,
    store_name VARCHAR(150) NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL,
    opening_date DATE NOT NULL
);

-- orders Table
CREATE TABLE orders(
	order_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20) NOT NULL,
    store_id VARCHAR(20) NULL,
    order_date DATETIME NOT NULL,
    channel VARCHAR(20) NOT NULL,
    order_status VARCHAR(30) NOT NULL,
    total_amount DECIMAL(14,2) NOT NULL,
    CONSTRAINT fk_orders_customer FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
    CONSTRAINT fk_orders_store FOREIGN KEY(store_id) REFERENCES stores(store_id),
    CONSTRAINT chk_order_channel CHECK(channel IN ('ONLINE', 'MOBILE', 'IN_STORE')),
    CONSTRAINT chk_order_status CHECK(order_status IN ('DELIVERED', 'SHIPPED', 'PROCESSING', 'CANCELLED', 'RETURNED')),
    CONSTRAINT chk_order_amount CHECK(total_amount >= 0),
    CONSTRAINT chk_order_store CHECK((channel = 'IN_STORE' AND store_id IS NOT NULL) OR (channel IN ('ONLINE', 'MOBILE') AND store_id IS NULL)),
    INDEX  idx_orders_customer (customer_id),
    INDEX  idx_orders_store (store_id),
    INDEX  idx_orders_date (order_date),
    INDEX idx_orders_channel (channel)
);

-- Order Items Table
CREATE TABLE order_items(
	order_item_id VARCHAR(30) PRIMARY KEY,
    order_id VARCHAR(20) NOT NULL,
    product_id VARCHAR(20) NOT NULL,
    quantity INT NOT NULL,
    unit_price DECIMAL(12,2) NOT NULL,
    item_total DECIMAL(14,2) NOT NULL,
    CONSTRAINT fk_order_items_order FOREIGN KEY(order_id) REFERENCES orders(order_id),
    CONSTRAINT fk_order_items_prodcuts FOREIGN KEY(product_id) REFERENCES products(product_id),
    CONSTRAINT chk_item_quantity CHECK(quantity >= 0),
    CONSTRAINT chk_item_price CHECK(unit_price >= 0),
    CONSTRAINT chk_item_total CHECK(item_total >= 0),
    INDEX idx_order_items_orders (order_id),
    INDEX  idx_order_items_products (product_id)
);

-- Payments Table
CREATE TABLE payments(
	payment_id VARCHAR(20) PRIMARY KEY,
    order_id VARCHAR(20) NOT NULL,
    payment_date DATETIME NOT NULL,
    payment_method VARCHAR(30) NOT NULL,
    amount DECIMAL(14,2) NOT NULL,
    payment_status VARCHAR(30) NOT NULL,
    CONSTRAINT fk_payments_order FOREIGN KEY(order_id) REFERENCES orders(order_id),
    CONSTRAINT chk_payment_method CHECK(payment_method IN ('UPI', 'CASH', 'WALLET', 'CARD')),
    CONSTRAINT chk_payment_status CHECK(payment_status IN ('SUCCESS', 'FAILED', 'REFUNDED')),
	CONSTRAINT chk_payment_amount CHECK(amount >= 0),
    INDEX idx_payments_order (order_id),
    INDEX idx_payemnts_status (payment_status)
);

-- Inventory Table
CREATE TABLE inventory(
	inventory_id VARCHAR(20) PRIMARY KEY,
    product_id VARCHAR(20) NOT NULL,
    store_id VARCHAR(20) NOT NULL,
    stock_quantity INT  NOT NULL,
    reorder_level INT NOT NULL,
    updated_at DATETIME NOT NULL,
    CONSTRAINT fk_inventory_product FOREIGN KEY(product_id) REFERENCES products(product_id),
    CONSTRAINT fk_inventory_store FOREIGN KEY(store_id) REFERENCES stores(store_id),
    CONSTRAINT uq_inventory_product_store UNIQUE(product_id, store_id),
    CONSTRAINT chk_store_quantity CHECK(stock_quantity >= 0),
    CONSTRAINT chk_reorder_level CHECK(reorder_level >= 0)
);

-- Website Events Table
CREATE TABLE website_events(
	event_id VARCHAR(20) PRIMARY KEY,
    customer_id VARCHAR(20) NULL,
    sesssion_id VARCHAR(30) NOT NULL,
    product_id VARCHAR(20) NULL,
    event_type VARCHAR(30) NOT NULL,
    event_timestamp DATETIME NOT NULL,
    device_type VARCHAR(30) NOT NULL,
    CONSTRAINT fk_events_customer FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
    CONSTRAINT fk_events_product FOREIGN KEY(product_id) REFERENCES products(product_id),
    CONSTRAINT chk_event_type CHECK(event_type IN ('VIEW', 'ADD_TO_CART', 'PURCHASE')),
    CONSTRAINT chk_device_type CHECK(device_type IN ('DESKTOP', 'MOBILE', 'TABLET')),
    INDEX idx_events_customer (customer_id),
    INDEX idx_events_product (product_id),
    INDEX idx_events_timestamp (event_timestamp)
);

-- Verifying Table structures
SHOW TABLES;

DESCRIBE customers;
DESCRIBE products;
DESCRIBE stores;
DESCRIBE orders;
DESCRIBE order_items;
DESCRIBE payments;
DESCRIBE inventory;
DESCRIBE website_events;

-- Verifying Constriants of tables
SELECT TABLE_NAME, COLUMN_NAME, CONSTRAINT_NAME, 
		REFERENCED_TABLE_NAME, REFERENCED_COLUMN_NAME
FROM information_schema.KEY_COLUMN_USAGE
WHERE TABLE_SCHEMA = 'shopsphere'
ORDER BY TABLE_NAME, CONSTRAINT_NAME;

-- Verifying Record Counts
SELECT 'customers' AS table_name, COUNT(*) AS total_records FROM customers
UNION ALL
SELECT 'products', COUNT(*) FROM products
UNION ALL
SELECT 'stores', COUNT(*) FROM stores
UNION ALL
SELECT 'orders', COUNT(*) FROM orders
UNION ALL
SELECT 'order_items', COUNT(*) FROM order_items
UNION ALL
SELECT 'payments', COUNT(*) FROM payments
UNION ALL
SELECT 'inventory', COUNT(*) FROM inventory
UNION ALL
SELECT 'website_events', COUNT(*) FROM website_events;

-- Checking Missing immportant values
SELECT COUNT(*) AS missing_customer_emails
FROM customers
WHERE email IS NULL OR TRIM(email) = '';

SELECT COUNT(*) AS missing_product_names
FROM products
WHERE product_name IS NULL OR TRIM(product_name) = '';

SELECT COUNT(*) AS missing_order_customers
FROM orders
WHERE customer_id IS NULL;

SELECT COUNT(*) AS missing_order_totals
FROM orders
WHERE total_amount IS NULL;

-- Verifying Order Item total
SELECT order_item_id, quantity, unit_price, item_total,
    ROUND(quantity * unit_price, 2) AS calculated_total
FROM order_items
WHERE ABS(item_total - (quantity * unit_price)) > 0.01;

-- Verifying Order totals
SELECT o.order_id, o.total_amount AS recorded_total,
    ROUND(SUM(oi.item_total), 2) AS calculated_total
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY o.order_id, o.total_amount
HAVING ABS(o.total_amount - SUM(oi.item_total)) > 0.01;

-- Verifying Inventory duplicates
SELECT product_id, store_id, COUNT(*) AS record_count
FROM inventory
GROUP BY product_id, store_id
HAVING COUNT(*) > 1;

-- Verifying Sales Channels Distribution
SELECT channel, COUNT(*) AS total_orders, ROUND(SUM(total_amount), 2) AS total_revenue
FROM orders
GROUP BY channel
ORDER BY total_orders DESC;

-- Verifying Payment Status distribution
SELECT payment_status, COUNT(*) AS total_payments, ROUND(SUM(amount), 2) AS total_amount
FROM payments
GROUP BY payment_status;

-- Checking Inventory Stocks
SELECT product_id, store_id, stock_quantity, reorder_level
FROM inventory
WHERE stock_quantity <= reorder_level;
