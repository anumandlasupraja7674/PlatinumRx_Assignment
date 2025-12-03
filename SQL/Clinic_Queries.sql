-- Clinic Management System - Query Solutions

-- Question 1: Find the revenue we got from each sales channel in a given year
SELECT 
    sales_channel,
    strftime('%Y', datetime) as year,
    SUM(amount) as total_revenue,
    COUNT(*) as number_of_sales
FROM clinic_sales
WHERE strftime('%Y', datetime) = '2021'
GROUP BY sales_channel, strftime('%Y', datetime)
ORDER BY total_revenue DESC;

-- Question 2: Find top 10 the most valuable customers for a given year
SELECT 
    c.uid,
    c.name,
    c.mobile,
    SUM(cs.amount) as total_spent,
    COUNT(cs.oid) as number_of_orders
FROM customer c
JOIN clinic_sales cs ON c.uid = cs.uid
WHERE strftime('%Y', cs.datetime) = '2021'
GROUP BY c.uid, c.name, c.mobile
ORDER BY total_spent DESC
LIMIT 10;

-- Question 3: Find month wise revenue, expense, profit, status (profitable/not-profitable) for a given year
WITH monthly_revenue AS (
    SELECT 
        strftime('%Y-%m', datetime) as month,
        SUM(amount) as revenue
    FROM clinic_sales
    WHERE strftime('%Y', datetime) = '2021'
    GROUP BY strftime('%Y-%m', datetime)
),
monthly_expenses AS (
    SELECT 
        strftime('%Y-%m', datetime) as month,
        SUM(amount) as expense
    FROM expenses
    WHERE strftime('%Y', datetime) = '2021'
    GROUP BY strftime('%Y-%m', datetime)
)
SELECT 
    COALESCE(r.month, e.month) as month,
    COALESCE(r.revenue, 0) as revenue,
    COALESCE(e.expense, 0) as expense,
    COALESCE(r.revenue, 0) - COALESCE(e.expense, 0) as profit,
    CASE 
        WHEN COALESCE(r.revenue, 0) - COALESCE(e.expense, 0) > 0 THEN 'Profitable'
        ELSE 'Not Profitable'
    END as status
FROM monthly_revenue r
FULL OUTER JOIN monthly_expenses e ON r.month = e.month
ORDER BY month;

-- Question 4: For each city find the most profitable clinic for a given month
WITH clinic_profit AS (
    SELECT 
        cl.city,
        cl.cid,
        cl.clinic_name,
        COALESCE(SUM(cs.amount), 0) - COALESCE(SUM(e.amount), 0) as profit
    FROM clinics cl
    LEFT JOIN clinic_sales cs ON cl.cid = cs.cid 
        AND strftime('%Y-%m', cs.datetime) = '2021-09'
    LEFT JOIN expenses e ON cl.cid = e.cid 
        AND strftime('%Y-%m', e.datetime) = '2021-09'
    GROUP BY cl.city, cl.cid, cl.clinic_name
),
ranked_clinics AS (
    SELECT 
        city,
        cid,
        clinic_name,
        profit,
        ROW_NUMBER() OVER (PARTITION BY city ORDER BY profit DESC) as rank
    FROM clinic_profit
)
SELECT 
    city,
    cid,
    clinic_name,
    profit
FROM ranked_clinics
WHERE rank = 1
ORDER BY city;

-- Question 5: For each state find the second least profitable clinic for a given month
WITH clinic_profit AS (
    SELECT 
        cl.state,
        cl.cid,
        cl.clinic_name,
        COALESCE(SUM(cs.amount), 0) - COALESCE(SUM(e.amount), 0) as profit
    FROM clinics cl
    LEFT JOIN clinic_sales cs ON cl.cid = cs.cid 
        AND strftime('%Y-%m', cs.datetime) = '2021-10'
    LEFT JOIN expenses e ON cl.cid = e.cid 
        AND strftime('%Y-%m', e.datetime) = '2021-10'
    GROUP BY cl.state, cl.cid, cl.clinic_name
),
ranked_clinics AS (
    SELECT 
        state,
        cid,
        clinic_name,
        profit,
        ROW_NUMBER() OVER (PARTITION BY state ORDER BY profit ASC) as rank
    FROM clinic_profit
)
SELECT 
    state,
    cid,
    clinic_name,
    profit
FROM ranked_clinics
WHERE rank = 2
ORDER BY state;