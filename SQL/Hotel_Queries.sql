-- Hotel Management System - Query Solutions

-- Question 1: For every user in the system, get the user_id and last booked room_no
SELECT 
    u.user_id,
    u.name,
    b.room_no as last_booked_room
FROM users u
LEFT JOIN bookings b ON u.user_id = b.user_id
WHERE b.booking_date = (
    SELECT MAX(booking_date)
    FROM bookings
    WHERE user_id = u.user_id
)
OR b.booking_id IS NULL
ORDER BY u.user_id;

-- Question 2: Get booking_id and total billing amount of every booking created in November, 2021
SELECT 
    b.booking_id,
    b.booking_date,
    SUM(bc.item_quantity * i.item_rate) as total_billing_amount
FROM bookings b
JOIN booking_commercials bc ON b.booking_id = bc.booking_id
JOIN items i ON bc.item_id = i.item_id
WHERE strftime('%Y-%m', b.booking_date) = '2021-11'
GROUP BY b.booking_id, b.booking_date
ORDER BY b.booking_date;

-- Question 3: Get bill_id and bill amount of all bills raised in October, 2021 having bill amount >1000
SELECT 
    bc.bill_id,
    SUM(bc.item_quantity * i.item_rate) as bill_amount,
    bc.bill_date
FROM booking_commercials bc
JOIN items i ON bc.item_id = i.item_id
WHERE strftime('%Y-%m', bc.bill_date) = '2021-10'
GROUP BY bc.bill_id, bc.bill_date
HAVING SUM(bc.item_quantity * i.item_rate) > 1000
ORDER BY bill_amount DESC;

-- Question 4: Determine the most ordered and least ordered item of each month of year 2021
WITH monthly_orders AS (
    SELECT 
        strftime('%Y-%m', bc.bill_date) as month,
        i.item_name,
        SUM(bc.item_quantity) as total_quantity
    FROM booking_commercials bc
    JOIN items i ON bc.item_id = i.item_id
    WHERE strftime('%Y', bc.bill_date) = '2021'
    GROUP BY strftime('%Y-%m', bc.bill_date), i.item_name
),
ranked_items AS (
    SELECT 
        month,
        item_name,
        total_quantity,
        ROW_NUMBER() OVER (PARTITION BY month ORDER BY total_quantity DESC) as rank_desc,
        ROW_NUMBER() OVER (PARTITION BY month ORDER BY total_quantity ASC) as rank_asc
    FROM monthly_orders
)
SELECT 
    month,
    MAX(CASE WHEN rank_desc = 1 THEN item_name END) as most_ordered_item,
    MAX(CASE WHEN rank_desc = 1 THEN total_quantity END) as most_ordered_qty,
    MAX(CASE WHEN rank_asc = 1 THEN item_name END) as least_ordered_item,
    MAX(CASE WHEN rank_asc = 1 THEN total_quantity END) as least_ordered_qty
FROM ranked_items
WHERE rank_desc = 1 OR rank_asc = 1
GROUP BY month
ORDER BY month;

-- Question 5: Find the customers with the second highest bill value of each month of year 2021
WITH monthly_bills AS (
    SELECT 
        strftime('%Y-%m', bc.bill_date) as month,
        u.user_id,
        u.name,
        bc.bill_id,
        SUM(bc.item_quantity * i.item_rate) as bill_amount
    FROM booking_commercials bc
    JOIN bookings b ON bc.booking_id = b.booking_id
    JOIN users u ON b.user_id = u.user_id
    JOIN items i ON bc.item_id = i.item_id
    WHERE strftime('%Y', bc.bill_date) = '2021'
    GROUP BY strftime('%Y-%m', bc.bill_date), u.user_id, u.name, bc.bill_id
),
ranked_bills AS (
    SELECT 
        month,
        user_id,
        name,
        bill_id,
        bill_amount,
        ROW_NUMBER() OVER (PARTITION BY month ORDER BY bill_amount DESC) as rank
    FROM monthly_bills
)
SELECT 
    month,
    user_id,
    name,
    bill_id,
    bill_amount
FROM ranked_bills
WHERE rank = 2
ORDER BY month;