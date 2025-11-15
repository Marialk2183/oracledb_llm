# 🎯 RUN ME FIRST - Step by Step Instructions

## ✅ Prerequisites Check

Before starting, make sure you have:
- [ ] Python 3.11+ installed
- [ ] Oracle Database running (XE, Cloud, or OCI)
- [ ] Oracle Instant Client installed (if needed)
- [ ] OpenAI API key

## 🚀 Quick Start (5 Steps)

### STEP 1: Install Python Packages
```bash
pip install -r requirements.txt
```

### STEP 2: Create .env File
Create `.env` file in project root with your credentials:

```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XE
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=YOUR_PASSWORD
OPENAI_API_KEY=sk-YOUR_KEY
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

### STEP 3: Setup Database
```bash
python setup_database.py
```

OR manually:
```bash
sqlplus SYSTEM/password@localhost:1521/XE
@database/schema.sql
@database/seed_data.sql
exit
```

### STEP 4: Start Backend (Terminal 1)
```bash
python -m uvicorn backend.main:app --reload
```

✅ Should see: "Application startup complete"
✅ Test: Open http://localhost:8000/docs

### STEP 5: Start Frontend (Terminal 2)
```bash
streamlit run frontend/app.py
```

✅ Browser opens to http://localhost:8501
✅ Try query: "Show me all customers"

## 🎉 You're Done!

The application is now running. See QUICK_START.md for detailed instructions.

