# 🚀 Quick Start Guide - Get Running in 5 Minutes

## Step 1: Install Prerequisites

```bash
# Install Python dependencies
pip install -r requirements.txt
```

If you get errors, make sure you have Python 3.11+ installed.

## Step 2: Create .env File

Create a file named `.env` in the project root with:

```env
# Oracle Database Configuration
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XE
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=your_password_here

# OpenAI Configuration
OPENAI_API_KEY=sk-your-openai-api-key-here
OPENAI_MODEL=gpt-4

# Application Settings
MAX_QUERY_LENGTH=1000
LOG_QUERIES=true
```

**Replace:**
- `your_password_here` with your Oracle database password
- `sk-your-openai-api-key-here` with your actual OpenAI API key

## Step 3: Set Up Database Schema

### Option A: Using SQL*Plus (Command Line)
```bash
sqlplus SYSTEM/your_password@localhost:1521/XE

# Once connected, run:
@database/schema.sql
@database/seed_data.sql
exit
```

### Option B: Using SQL Developer (GUI)
1. Open SQL Developer
2. Connect to your database
3. Open `database/schema.sql` and execute
4. Open `database/seed_data.sql` and execute

### Option C: Using Python Script
```bash
python setup_database.py
```
(We'll create this script next)

## Step 4: Test Database Connection

```bash
python test_connection.py
```

You should see: ✅ Database connection successful!

## Step 5: Start Backend Server

**Terminal/Command Prompt 1:**

```bash
# Windows
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# OR use the batch file
start_backend.bat
```

**Keep this terminal open!** The backend must stay running.

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

**Test it:** Open browser to http://localhost:8000/docs to see the API documentation

## Step 6: Start Frontend (Streamlit)

**Terminal/Command Prompt 2 (NEW TERMINAL):**

```bash
streamlit run frontend/app.py
```

**Keep this terminal open too!**

Streamlit will automatically open your browser to: http://localhost:8501

If it doesn't open automatically, manually go to: http://localhost:8501

## Step 7: Use the Application! 🎉

1. **Query Interface Page:**
   - Select "Natural Language"
   - Type: "Show me all customers"
   - Click "🚀 Execute"
   - See the results!

2. **Try more queries:**
   - "List all orders with total amount greater than $500"
   - "Show customers from New York"
   - "Display products in the Electronics category"

3. **Check other pages:**
   - Query Logs - See all executed queries
   - Schema Viewer - Browse database structure
   - PL/SQL Generator - Generate code

## 🎬 What You Should See

### Backend Terminal:
```
INFO:     127.0.0.1:xxxxx - "POST /api/sql/natural-language HTTP/1.1" 200 OK
```

### Frontend Browser:
- Clean dashboard with sidebar
- Query input area
- Results table
- Explanation section
- Metrics (rows, execution time)

## 🐛 Troubleshooting

### Backend won't start?
- **Error: "ModuleNotFoundError"** → Run `pip install -r requirements.txt`
- **Error: "Cannot connect to database"** → Check `.env` file credentials
- **Error: "Oracle client not found"** → Install Oracle Instant Client

### Frontend won't start?
- **Error: "streamlit not found"** → Run `pip install streamlit`
- **Error: "Cannot connect to backend"** → Make sure backend is running on port 8000

### Database connection issues?
- Run `python test_connection.py` to diagnose
- Check Oracle service is running
- Verify credentials in `.env`

### No results from queries?
- Check OpenAI API key is valid
- Verify database has data (run seed_data.sql)
- Check backend terminal for error messages

## 📊 Verify Everything Works

1. ✅ Backend: http://localhost:8000/health → Should show `{"status": "healthy"}`
2. ✅ Backend API Docs: http://localhost:8000/docs → Should show Swagger UI
3. ✅ Frontend: http://localhost:8501 → Should show Streamlit dashboard
4. ✅ Test Query: "Show me all customers" → Should return results

## 🎯 Next Steps

- Try complex queries: "Find customers who ordered more than 3 items"
- Generate PL/SQL: "Create a procedure to calculate order totals"
- Check index suggestions for your queries
- Explore the schema viewer

**Enjoy your AI-Powered Oracle SQL Assistant! 🚀**

