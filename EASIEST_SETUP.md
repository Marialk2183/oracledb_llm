# 🎯 EASIEST WAY TO GET STARTED - Step by Step

Follow these steps in order. This is the **simplest path** to get running.

---

## Step 1: Install Oracle Database XE (15 minutes)

### For Windows:

1. **Download Oracle XE:**
   - Go to: https://www.oracle.com/database/technologies/xe-downloads.html
   - Download **Oracle Database 23c Express Edition** for Windows
   - File will be like: `OracleXE233_Windows.zip`

2. **Extract and Install:**
   - Extract the ZIP file
   - Run `setup.exe` as Administrator
   - Click through the installation wizard
   - **IMPORTANT**: When asked for passwords:
     - Set a password for **SYS** (write it down!)
     - Set a password for **SYSTEM** (write it down!)
     - **You'll use the SYSTEM password!**

3. **Wait for Installation:**
   - Takes about 10-15 minutes
   - You'll see "Installation complete" when done

4. **Verify Installation:**
   - Open Command Prompt
   - Type: `sqlplus SYSTEM/your_password@localhost:1521/XE`
   - If you see `SQL>` prompt → ✅ Success!

### For Linux/Mac:

**Linux:**
```bash
# Download
wget https://download.oracle.com/otn-pub/otn_software/db-express/oracle-database-xe-21c-1.0-1.ol8.x86_64.rpm

# Install
sudo yum localinstall oracle-database-xe-21c-1.0-1.ol8.x86_64.rpm

# Configure (set password here)
sudo /etc/init.d/oracle-xe-21c configure
```

**Mac:**
- Use Docker option below, or use Oracle Cloud Free Tier

---

## Step 2: Create .env File

In your project folder, create a file named `.env` with:

```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XE
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=YOUR_SYSTEM_PASSWORD_FROM_STEP_1

OPENAI_API_KEY=sk-your-openai-key-here
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

**Replace:**
- `YOUR_SYSTEM_PASSWORD_FROM_STEP_1` with the password you set during Oracle installation
- `sk-your-openai-key-here` with your OpenAI API key (get from https://platform.openai.com/api-keys)

---

## Step 3: Install Python Packages

```bash
pip install -r requirements.txt
```

---

## Step 4: Setup Database Schema

```bash
python setup_database.py
```

This will:
- Connect to your database
- Create tables (customers, orders, products, etc.)
- Insert sample data

**Expected output:**
```
✅ Connected to database
✅ Executed statements successfully
✅ Database setup complete!
```

---

## Step 5: Test Connection

```bash
python test_connection.py
```

**Should see:**
```
✅ Database connection successful!
✅ Oracle version: ...
✅ Found X user tables
```

If you see errors, check your `.env` file password matches what you set in Step 1.

---

## Step 6: Start Backend

Open **Terminal 1**:

```bash
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

**Keep this terminal open!**

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

✅ Test: Open http://localhost:8000/health in browser

---

## Step 7: Start Frontend

Open **Terminal 2** (new terminal):

```bash
streamlit run frontend/app.py
```

**Browser should automatically open to:** http://localhost:8501

If not, manually go to: http://localhost:8501

---

## Step 8: Use the App! 🎉

1. In the Streamlit app, select **"Query Interface"**
2. Choose **"Natural Language"**
3. Type: `Show me all customers`
4. Click **"🚀 Execute"**

You should see:
- ✅ Results table with customer data
- ✅ Execution time and row count
- ✅ Explanation of the query
- ✅ Generated SQL code

---

## 🎯 Quick Reference

| Step | Command | What It Does |
|------|---------|--------------|
| 1 | Install Oracle XE | Sets up database locally |
| 2 | Create `.env` | Stores your credentials |
| 3 | `pip install -r requirements.txt` | Installs Python packages |
| 4 | `python setup_database.py` | Creates tables and data |
| 5 | `python test_connection.py` | Verifies database connection |
| 6 | `python -m uvicorn backend.main:app --reload` | Starts API server |
| 7 | `streamlit run frontend/app.py` | Starts web interface |
| 8 | Open browser → http://localhost:8501 | Use the app! |

---

## 🐛 Common Issues & Fixes

### Issue: "Cannot connect to database"
**Fix:** 
- Check `.env` file has correct password
- Make sure Oracle service is running:
  ```cmd
  # Windows
  services.msc
  # Look for "OracleServiceXE" and make sure it's running
  ```

### Issue: "Module not found"
**Fix:**
```bash
pip install -r requirements.txt
```

### Issue: "Oracle client not found"
**Fix:**
- For Oracle XE, client is included
- If using other setup, install Oracle Instant Client

### Issue: "Port 8000 already in use"
**Fix:**
```bash
# Use different port
python -m uvicorn backend.main:app --reload --port 8001
```

---

## ✅ Success Checklist

- [ ] Oracle XE installed and running
- [ ] `.env` file created with correct password
- [ ] Python packages installed
- [ ] Database schema created (setup_database.py worked)
- [ ] Connection test passed
- [ ] Backend running on port 8000
- [ ] Frontend running and browser opened
- [ ] Test query worked ("Show me all customers")

**All checked?** → You're all set! 🚀

---

## 🎓 Next Steps

- Try more queries: "List all orders over $500"
- Explore Schema Viewer page
- Generate PL/SQL: "Create a procedure to calculate totals"
- Check Query Logs to see all your queries

Enjoy your AI-Powered Oracle SQL Assistant!

