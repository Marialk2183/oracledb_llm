# ✅ Oracle XE Installation - Quick Checklist

Print this out or keep it open while installing!

---

## BEFORE INSTALLATION

- [ ] **12+ GB free disk space** (Check: C: drive properties)
- [ ] **2+ GB RAM free** (Close programs, restart if needed)
- [ ] **Port 1521 free** (Check: `netstat -ano | findstr :1521` - should be empty)
- [ ] **Previous Oracle uninstalled** (If any - Control Panel → Programs)
- [ ] **Oracle services stopped** (services.msc - stop all Oracle services)
- [ ] **Antivirus temporarily disabled** (Or installer in exclusions)
- [ ] **Downloaded fresh installer** (From Oracle website)

---

## DURING INSTALLATION

- [ ] **Running as Administrator** ⚠️ CRITICAL - Right-click → Run as administrator
- [ ] **Following wizard steps**
- [ ] **Set SYSTEM password** - Write it down! This is what you'll use in .env
- [ ] **Not interrupting** - Let it run 10-15 minutes
- [ ] **Waiting patiently** - Don't close window or cancel

---

## AFTER INSTALLATION

- [ ] **Installation completed successfully** (No rollback!)
- [ ] **Services running** (services.msc - OracleServiceXE = Running)
- [ ] **Can connect** (`sqlplus SYSTEM/password@localhost:1521/XE`)
- [ ] **Created .env file** (With correct SYSTEM password)
- [ ] **Tested connection** (`python test_connection.py` - shows ✅)

---

## YOUR PASSWORDS (WRITE DOWN!)

**SYSTEM Password:** ___________________________________
*(This is what goes in .env file)*

**SYS Password:** ___________________________________
*(Optional - for admin tasks)*

---

## YOUR .env FILE TEMPLATE

```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XE
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=___________________________________
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

**Fill in the SYSTEM password above!**

---

## QUICK TEST COMMANDS

```cmd
# Test 1: Check services
services.msc
# Should see OracleServiceXE running

# Test 2: Test connection
sqlplus SYSTEM/your_password@localhost:1521/XE
# Should show SQL> prompt

# Test 3: Python test
python test_connection.py
# Should show ✅ Connection successful!
```

---

## IF ROLLBACK HAPPENS

1. **Check logs**: `C:\Program Files\Oracle\Inventory\logs`
2. **Look for error** in last few lines
3. **Common fixes:**
   - Stop conflicting services
   - Free up disk space
   - Run as Administrator
   - Uninstall previous Oracle completely

See `ORACLE_INSTALL_FIX.md` for detailed troubleshooting.

---

## NEXT STEPS AFTER SUCCESS

1. ✅ Installation successful
2. ✅ Created .env with SYSTEM password
3. ✅ Tested connection
4. ✅ Run `python setup_database.py`
5. ✅ Start backend: `python -m uvicorn backend.main:app --reload`
6. ✅ Start frontend: `streamlit run frontend/app.py`
7. ✅ Use your app!

---

**Keep this checklist handy!** 📋

