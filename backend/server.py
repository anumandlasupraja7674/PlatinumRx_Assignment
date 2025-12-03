from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
import os
import logging
from pathlib import Path
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import sqlite3
import re

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# Create the main app
app = FastAPI()
api_router = APIRouter(prefix="/api")

# Database paths
HOTEL_DB = ROOT_DIR / 'hotel_management.db'
CLINIC_DB = ROOT_DIR / 'clinic_management.db'

# Pydantic Models
class SQLQueryRequest(BaseModel):
    query: str

class TimeConverterRequest(BaseModel):
    minutes: int

class RemoveDuplicatesRequest(BaseModel):
    text: str

class QueryResponse(BaseModel):
    columns: List[str]
    rows: List[List[Any]]
    row_count: int

# Initialize databases
def init_hotel_database():
    conn = sqlite3.connect(HOTEL_DB)
    cursor = conn.cursor()
    
    # Create tables
    cursor.executescript("""
    DROP TABLE IF EXISTS booking_commercials;
    DROP TABLE IF EXISTS bookings;
    DROP TABLE IF EXISTS items;
    DROP TABLE IF EXISTS users;
    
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
    """)
    
    # Insert sample data
    cursor.executescript("""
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
    """)
    
    conn.commit()
    conn.close()

def init_clinic_database():
    conn = sqlite3.connect(CLINIC_DB)
    cursor = conn.cursor()
    
    cursor.executescript("""
    DROP TABLE IF EXISTS expenses;
    DROP TABLE IF EXISTS clinic_sales;
    DROP TABLE IF EXISTS customer;
    DROP TABLE IF EXISTS clinics;
    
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
    """)
    
    cursor.executescript("""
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
    """)
    
    conn.commit()
    conn.close()

# Initialize databases on startup
init_hotel_database()
init_clinic_database()

# Helper function to execute SQL
def execute_query(db_path: str, query: str) -> QueryResponse:
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    try:
        cursor.execute(query)
        rows = cursor.fetchall()
        columns = [description[0] for description in cursor.description] if cursor.description else []
        conn.close()
        
        return QueryResponse(
            columns=columns,
            rows=rows,
            row_count=len(rows)
        )
    except Exception as e:
        conn.close()
        raise HTTPException(status_code=400, detail=str(e))

# API Routes
@api_router.get("/")
async def root():
    return {"message": "Data Analyst Portfolio API"}

# Hotel Management Queries
@api_router.get("/sql/hotel/questions")
async def get_hotel_questions():
    return {
        "questions": [
            {
                "id": 1,
                "title": "Last Booked Room for Each User",
                "description": "For every user in the system, get the user_id and last booked room_no",
                "query": """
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
ORDER BY u.user_id;"""
            },
            {
                "id": 2,
                "title": "November 2021 Bookings with Total Billing",
                "description": "Get booking_id and total billing amount of every booking created in November, 2021",
                "query": """
SELECT 
    b.booking_id,
    b.booking_date,
    SUM(bc.item_quantity * i.item_rate) as total_billing_amount
FROM bookings b
JOIN booking_commercials bc ON b.booking_id = bc.booking_id
JOIN items i ON bc.item_id = i.item_id
WHERE strftime('%Y-%m', b.booking_date) = '2021-11'
GROUP BY b.booking_id, b.booking_date
ORDER BY b.booking_date;"""
            },
            {
                "id": 3,
                "title": "October 2021 Bills Over 1000",
                "description": "Get bill_id and bill amount of all bills raised in October, 2021 having bill amount >1000",
                "query": """
SELECT 
    bc.bill_id,
    SUM(bc.item_quantity * i.item_rate) as bill_amount,
    bc.bill_date
FROM booking_commercials bc
JOIN items i ON bc.item_id = i.item_id
WHERE strftime('%Y-%m', bc.bill_date) = '2021-10'
GROUP BY bc.bill_id, bc.bill_date
HAVING SUM(bc.item_quantity * i.item_rate) > 1000
ORDER BY bill_amount DESC;"""
            },
            {
                "id": 4,
                "title": "Most and Least Ordered Items per Month (2021)",
                "description": "Determine the most ordered and least ordered item of each month of year 2021",
                "query": """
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
ORDER BY month;"""
            },
            {
                "id": 5,
                "title": "Second Highest Bill Value Customers per Month (2021)",
                "description": "Find the customers with the second highest bill value of each month of year 2021",
                "query": """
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
ORDER BY month;"""
            }
        ]
    }

# Clinic Management Queries
@api_router.get("/sql/clinic/questions")
async def get_clinic_questions():
    return {
        "questions": [
            {
                "id": 1,
                "title": "Revenue by Sales Channel",
                "description": "Find the revenue we got from each sales channel in a given year",
                "query": """
SELECT 
    sales_channel,
    strftime('%Y', datetime) as year,
    SUM(amount) as total_revenue,
    COUNT(*) as number_of_sales
FROM clinic_sales
WHERE strftime('%Y', datetime) = '2021'
GROUP BY sales_channel, strftime('%Y', datetime)
ORDER BY total_revenue DESC;"""
            },
            {
                "id": 2,
                "title": "Top 10 Most Valuable Customers",
                "description": "Find top 10 the most valuable customers for a given year",
                "query": """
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
LIMIT 10;"""
            },
            {
                "id": 3,
                "title": "Month-wise Profit/Loss Analysis",
                "description": "Find month wise revenue, expense, profit, status (profitable/not-profitable) for a given year",
                "query": """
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
ORDER BY month;"""
            },
            {
                "id": 4,
                "title": "Most Profitable Clinic per City",
                "description": "For each city find the most profitable clinic for a given month",
                "query": """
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
ORDER BY city;"""
            },
            {
                "id": 5,
                "title": "Second Least Profitable Clinic per State",
                "description": "For each state find the second least profitable clinic for a given month",
                "query": """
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
ORDER BY state;"""
            }
        ]
    }

@api_router.post("/sql/hotel/execute")
async def execute_hotel_query(request: SQLQueryRequest):
    return execute_query(str(HOTEL_DB), request.query)

@api_router.post("/sql/clinic/execute")
async def execute_clinic_query(request: SQLQueryRequest):
    return execute_query(str(CLINIC_DB), request.query)

# Python Proficiency APIs
@api_router.post("/python/time-converter")
async def convert_time(request: TimeConverterRequest):
    minutes = request.minutes
    
    if minutes < 0:
        raise HTTPException(status_code=400, detail="Minutes must be positive")
    
    hours = minutes // 60
    remaining_minutes = minutes % 60
    
    if hours == 0:
        result = f"{remaining_minutes} minutes"
    elif hours == 1:
        if remaining_minutes == 0:
            result = "1 hr"
        else:
            result = f"1 hr {remaining_minutes} minutes"
    else:
        if remaining_minutes == 0:
            result = f"{hours} hrs"
        else:
            result = f"{hours} hrs {remaining_minutes} minutes"
    
    return {
        "input": minutes,
        "output": result,
        "code": """
def convert_minutes(minutes):
    hours = minutes // 60
    remaining_minutes = minutes % 60
    
    if hours == 0:
        return f\"{remaining_minutes} minutes\"
    elif hours == 1:
        if remaining_minutes == 0:
            return \"1 hr\"
        else:
            return f\"1 hr {remaining_minutes} minutes\"
    else:
        if remaining_minutes == 0:
            return f\"{hours} hrs\"
        else:
            return f\"{hours} hrs {remaining_minutes} minutes\"
"""
    }

@api_router.post("/python/remove-duplicates")
async def remove_duplicates(request: RemoveDuplicatesRequest):
    text = request.text
    result = ""
    
    for char in text:
        if char not in result:
            result += char
    
    return {
        "input": text,
        "output": result,
        "code": """
def remove_duplicates(text):
    result = \"\"
    for char in text:
        if char not in result:
            result += char
    return result
"""
    }

# Spreadsheet Analysis API
@api_router.get("/spreadsheet/analysis")
async def get_spreadsheet_analysis():
    return {
        "ticket_data": [
            {"ticket_id": "isu-sjd-457", "created_at": "2021-08-19 16:45:43", "closed_at": "2021-08-22 12:33:32", "outlet_id": "wrqy-juv-978", "cms_id": "vew-iuvd-12"},
            {"ticket_id": "qer-fal-092", "created_at": "2021-08-21 11:09:22", "closed_at": "2021-08-21 17:13:45", "outlet_id": "8woh-k3u-23b", "cms_id": "cms-xyz-01"},
            {"ticket_id": "abc-def-123", "created_at": "2021-08-21 14:00:00", "closed_at": "2021-08-21 14:30:00", "outlet_id": "wrqy-juv-978", "cms_id": "cms-abc-02"},
        ],
        "feedback_data": [
            {"cms_id": "vew-iuvd-12", "feedback_at": "2021-08-21 13:26:48", "feedback_rating": 3, "ticket_created_at": "2021-08-19 16:45:43"},
            {"cms_id": "cms-xyz-01", "feedback_at": "2021-08-21 18:00:00", "feedback_rating": 5, "ticket_created_at": "2021-08-21 11:09:22"},
        ],
        "same_day_analysis": [
            {"outlet_id": "wrqy-juv-978", "same_day_count": 1},
            {"outlet_id": "8woh-k3u-23b", "same_day_count": 1}
        ],
        "same_hour_analysis": [
            {"outlet_id": "wrqy-juv-978", "same_hour_count": 1},
            {"outlet_id": "8woh-k3u-23b", "same_hour_count": 0}
        ],
        "vlookup_formula": "=VLOOKUP(A2, ticket!E:B, 2, FALSE)",
        "explanation": {
            "task1": "Use VLOOKUP to match cms_id in feedbacks with ticket table and pull created_at",
            "task2a": "Use INT(created_at) = INT(closed_at) to check same day, then COUNTIF by outlet",
            "task2b": "Use HOUR(created_at) = HOUR(closed_at) AND same day condition, then COUNTIF"
        }
    }

# Include router
app.include_router(api_router)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)
