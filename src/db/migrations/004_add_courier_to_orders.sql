ALTER TABLE orders ADD COLUMN courier_id INTEGER REFERENCES couriers(id);
