-- Hotel Management System Schema
-- Creating tables for users, bookings, items, and booking commercials

CREATE TABLE users (
    user_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    phone_number TEXT,
    mail_id TEXT,
    billing_address TEXT
);

CREATE TABLE bookings (
    booking_id TEXT PRIMARY KEY,
    booking_date DATETIME NOT NULL,
    room_no TEXT NOT NULL,
    user_id TEXT,
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE TABLE items (
    item_id TEXT PRIMARY KEY,
    item_name TEXT NOT NULL,
    item_rate REAL NOT NULL
);

CREATE TABLE booking_commercials (
    id TEXT PRIMARY KEY,
    booking_id TEXT NOT NULL,
    bill_id TEXT NOT NULL,
    bill_date DATETIME NOT NULL,
    item_id TEXT NOT NULL,
    item_quantity REAL NOT NULL,
    FOREIGN KEY (booking_id) REFERENCES bookings(booking_id),
    FOREIGN KEY (item_id) REFERENCES items(item_id)
);

-- Insert sample data
INSERT INTO users VALUES 
    ('21wrcxuy-67erfn', 'John Doe', '97XXXXXXXX', 'john.doe@example.com', 'XX, Street Y, ABC City'),
    ('user-abc-123', 'Jane Smith', '98XXXXXXXX', 'jane.smith@example.com', 'YY, Street Z, XYZ City'),
    ('user-def-456', 'Bob Wilson', '99XXXXXXXX', 'bob.wilson@example.com', 'ZZ, Street A, DEF City');

INSERT INTO items VALUES
    ('itm-a9e8-q8fu', 'Tawa Paratha', 18),
    ('itm-a07vh-aer8', 'Mix Veg', 89),
    ('itm-w978-23u4', 'Cold Drink', 30),
    ('itm-xyz-001', 'Paneer Tikka', 150),
    ('itm-xyz-002', 'Butter Naan', 25);

INSERT INTO bookings VALUES
    ('bk-09f3e-95hj', '2021-09-23 07:36:48', 'rm-bhf9-aerjn', '21wrcxuy-67erfn'),
    ('bk-q034-q4o', '2021-09-23 08:15:22', 'rm-xyz-001', 'user-abc-123'),
    ('bk-nov-001', '2021-11-15 10:30:00', 'rm-abc-100', '21wrcxuy-67erfn'),
    ('bk-nov-002', '2021-11-20 14:20:00', 'rm-abc-101', 'user-def-456'),
    ('bk-oct-001', '2021-10-10 09:00:00', 'rm-abc-102', 'user-abc-123'),
    ('bk-dec-001', '2021-12-25 18:00:00', 'rm-abc-103', '21wrcxuy-67erfn');

INSERT INTO booking_commercials VALUES
    ('q34r-3q4o8-q34u', 'bk-09f3e-95hj', 'bl-0a87y-q340', '2021-09-23 12:03:22', 'itm-a9e8-q8fu', 3),
    ('q3o4-ahf32-o2u4', 'bk-09f3e-95hj', 'bl-0a87y-q340', '2021-09-23 12:03:22', 'itm-a07vh-aer8', 1),
    ('134lr-oyfo8-3qk4', 'bk-q034-q4o', 'bl-34qhd-r7h8', '2021-09-23 12:05:37', 'itm-w978-23u4', 0.5),
    ('bc-nov-001', 'bk-nov-001', 'bl-nov-001', '2021-11-15 11:00:00', 'itm-xyz-001', 2),
    ('bc-nov-002', 'bk-nov-001', 'bl-nov-001', '2021-11-15 11:00:00', 'itm-xyz-002', 4),
    ('bc-nov-003', 'bk-nov-002', 'bl-nov-002', '2021-11-20 15:00:00', 'itm-a9e8-q8fu', 5),
    ('bc-oct-001', 'bk-oct-001', 'bl-oct-001', '2021-10-10 10:00:00', 'itm-xyz-001', 10),
    ('bc-oct-002', 'bk-oct-001', 'bl-oct-002', '2021-10-10 11:00:00', 'itm-a07vh-aer8', 3);