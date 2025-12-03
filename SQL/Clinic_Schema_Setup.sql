-- Clinic Management System Schema
-- Creating tables for clinics, customers, sales, and expenses

CREATE TABLE clinics (
    cid TEXT PRIMARY KEY,
    clinic_name TEXT NOT NULL,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    country TEXT NOT NULL
);

CREATE TABLE customer (
    uid TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    mobile TEXT
);

CREATE TABLE clinic_sales (
    oid TEXT PRIMARY KEY,
    uid TEXT NOT NULL,
    cid TEXT NOT NULL,
    amount REAL NOT NULL,
    datetime DATETIME NOT NULL,
    sales_channel TEXT NOT NULL,
    FOREIGN KEY (uid) REFERENCES customer(uid),
    FOREIGN KEY (cid) REFERENCES clinics(cid)
);

CREATE TABLE expenses (
    eid TEXT PRIMARY KEY,
    cid TEXT NOT NULL,
    description TEXT,
    amount REAL NOT NULL,
    datetime DATETIME NOT NULL,
    FOREIGN KEY (cid) REFERENCES clinics(cid)
);

-- Insert sample data
INSERT INTO clinics VALUES
    ('cnc-0100001', 'XYZ Clinic', 'Mumbai', 'Maharashtra', 'India'),
    ('cnc-0100002', 'ABC Clinic', 'Mumbai', 'Maharashtra', 'India'),
    ('cnc-0100003', 'DEF Clinic', 'Delhi', 'Delhi', 'India'),
    ('cnc-0100004', 'GHI Clinic', 'Bangalore', 'Karnataka', 'India');

INSERT INTO customer VALUES
    ('bk-09f3e-95hj', 'Jon Doe', '97XXXXXXXX'),
    ('cust-002', 'Jane Smith', '98XXXXXXXX'),
    ('cust-003', 'Bob Wilson', '99XXXXXXXX');

INSERT INTO clinic_sales VALUES
    ('ord-00100-00100', 'bk-09f3e-95hj', 'cnc-0100001', 24999, '2021-09-23 12:03:22', 'sodat'),
    ('ord-00100-00101', 'cust-002', 'cnc-0100001', 15000, '2021-09-25 14:20:00', 'online'),
    ('ord-00100-00102', 'bk-09f3e-95hj', 'cnc-0100002', 30000, '2021-10-15 10:30:00', 'sodat'),
    ('ord-00100-00103', 'cust-003', 'cnc-0100001', 5000, '2021-10-20 16:45:00', 'walk-in'),
    ('ord-00100-00104', 'bk-09f3e-95hj', 'cnc-0100003', 45000, '2021-11-05 09:15:00', 'online');

INSERT INTO expenses VALUES
    ('exp-0100-00100', 'cnc-0100001', 'first-aid supplies', 557, '2021-09-23 07:36:48'),
    ('exp-0100-00101', 'cnc-0100001', 'medical equipment', 12000, '2021-09-28 08:00:00'),
    ('exp-0100-00102', 'cnc-0100002', 'rent payment', 25000, '2021-10-01 10:00:00'),
    ('exp-0100-00103', 'cnc-0100003', 'staff salaries', 50000, '2021-10-05 12:00:00');