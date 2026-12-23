CREATE TABLE inventory (product_id INTEGER PRIMARY KEY, stock INTEGER NOT NULL CHECK(stock >= 0));
INSERT INTO inventory VALUES (101, 10);
-- Run against a single authoritative database; check affected rows.
UPDATE inventory SET stock = stock - 8 WHERE product_id = 101 AND stock >= 8;
UPDATE inventory SET stock = stock - 6 WHERE product_id = 101 AND stock >= 6;
SELECT * FROM inventory;
