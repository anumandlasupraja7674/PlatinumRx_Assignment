"# Data Analyst Portfolio - Interactive Dashboard

![Portfolio Dashboard](https://img.shields.io/badge/Portfolio-Data%20Analyst-blue)
![Tech Stack](https://img.shields.io/badge/Tech-React%20%7C%20FastAPI%20%7C%20SQLite-green)

An interactive web application showcasing comprehensive data analysis skills including SQL proficiency, Python programming, and spreadsheet analysis.

## 🎯 Project Overview

This project demonstrates solutions to a complete Data Analyst assignment through an interactive dashboard where users can:
- Execute SQL queries on Hotel and Clinic management systems
- Run Python data manipulation scripts in real-time
- View spreadsheet analysis with detailed explanations

## 📁 Project Structure

```
Data_Analyst_Assignment/
│
├── SQL/
│   ├── 01_Hotel_Schema_Setup.sql       # Hotel database schema & sample data
│   ├── 02_Hotel_Queries.sql            # Solutions for 5 Hotel questions
│   ├── 03_Clinic_Schema_Setup.sql      # Clinic database schema & sample data
│   └── 04_Clinic_Queries.sql           # Solutions for 5 Clinic questions
│
├── Python/
│   ├── 01_Time_Converter.py            # Convert minutes to readable format
│   └── 02_Remove_Duplicates.py         # Remove duplicate characters
│
├── Spreadsheets/
│   └── README.md                       # Detailed spreadsheet analysis guide
│
├── backend/
│   ├── server.py                       # FastAPI backend with SQLite
│   ├── requirements.txt                # Python dependencies
│   └── *.db                           # SQLite databases (auto-generated)
│
└── frontend/
    └── src/
        └── App.js                      # React dashboard interface
```

## 🚀 Features

### 1. SQL Proficiency
- **Hotel Management System**: 5 complex queries
  - Last booked room per user
  - Monthly billing analysis
  - Bill filtering with conditions
  - Most/least ordered items per month
  - Ranked customer analysis
  
- **Clinic Management System**: 5 analytical queries
  - Revenue by sales channel
  - Top valuable customers
  - Monthly profit/loss analysis
  - City-wise most profitable clinics
  - State-wise ranked clinic analysis

### 2. Python Proficiency
- **Time Converter**: Converts minutes to \"X hrs Y minutes\" format
- **Duplicate Remover**: Removes duplicate characters using loops

### 3. Spreadsheet Analysis
- VLOOKUP/INDEX-MATCH demonstrations
- Date/Time comparisons
- Outlet-wise ticket analysis
- Detailed formula explanations

## 🛠️ Technology Stack

- **Frontend**: React, Tailwind CSS, Axios
- **Backend**: FastAPI, Python 3.x
- **Database**: SQLite (for SQL demonstrations)
- **Deployment**: Docker-ready with Supervisord

## 📊 SQL Questions Covered

### Hotel Management System
1. User's last booked room retrieval
2. November 2021 booking totals
3. October 2021 bills over ₹1000
4. Monthly item ordering trends
5. Second-highest bill customers by month

### Clinic Management System
1. Revenue analysis by sales channel
2. Top 10 valuable customers identification
3. Monthly profitability status
4. Most profitable clinic per city
5. Second least profitable clinic per state

## 🐍 Python Scripts

### Time Converter (`01_Time_Converter.py`)
```python
# Examples:
130 minutes → \"2 hrs 10 minutes\"
110 minutes → \"1 hr 50 minutes\"
60 minutes  → \"1 hr\"
```

### Duplicate Remover (`02_Remove_Duplicates.py`)
```python
# Examples:
\"hello\"        → \"helo\"
\"mississippi\"  → \"misp\"
\"programming\"  → \"progamin\"
```

## 📈 Key Skills Demonstrated

### Database Management
- ✅ Complex SQL queries with JOINs
- ✅ Window functions (ROW_NUMBER, RANK)
- ✅ CTEs (Common Table Expressions)
- ✅ Aggregations and GROUP BY
- ✅ Date/Time manipulation
- ✅ Subqueries and HAVING clauses

### Programming
- ✅ Python loops and conditionals
- ✅ String manipulation
- ✅ Algorithm implementation
- ✅ Function design
- ✅ Input validation

### Data Analysis
- ✅ Spreadsheet formulas (VLOOKUP, INDEX-MATCH)
- ✅ Time-based analysis
- ✅ Data aggregation techniques
- ✅ Analytical thinking

## 🎨 Interactive Dashboard Features

- **Live Query Execution**: Run SQL queries and see results instantly
- **Code Display**: View the SQL code for each solution
- **Result Tables**: Clean, formatted output tables
- **Python Execution**: Interactive forms for Python scripts
- **Responsive Design**: Works on desktop and mobile devices

## 🔍 Database Schemas

### Hotel Management
- `users` - Customer information
- `bookings` - Room reservations
- `items` - Menu items and rates
- `booking_commercials` - Billing details

### Clinic Management
- `clinics` - Clinic locations
- `customer` - Patient information
- `clinic_sales` - Revenue transactions
- `expenses` - Operating costs

## 📝 Usage Instructions

### Running SQL Queries
1. Navigate to SQL section
2. Choose Hotel or Clinic system
3. Click on any question to see the query
4. Press \"Run Query\" to execute and view results

### Running Python Scripts
1. Go to Python section
2. Enter input data in the form
3. Click \"Execute\" to see results
4. View the source code implementation

### Viewing Spreadsheet Analysis
1. Visit Spreadsheet section
2. Review sample data and formulas
3. See step-by-step solution explanations

## 💡 Design Decisions

- **SQLite**: Chosen for simplicity and portability
- **React**: Modern, interactive user interface
- **FastAPI**: Fast, async backend with automatic API docs
- **Modular Structure**: Separated concerns for maintainability

## 🎓 Learning Outcomes

This project demonstrates:
- Professional portfolio presentation
- Full-stack development capabilities
- Data analysis problem-solving
- Clean code practices
- Documentation skills

## 📧 Contact

This portfolio showcases skills in:
- SQL & Database Design
- Python Programming
- Data Analysis
- Spreadsheet Proficiency
- Full-Stack Development

---

**Built with ❤️ for the Data Analyst Portfolio Assignment**
"