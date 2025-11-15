# ☁️ Oracle Cloud Free Tier - Setup Guide (No Installation!)

Perfect alternative if local installation keeps failing. **Everything runs in the cloud!**

---

## ✅ Why Use Oracle Cloud?

- ❌ **No local installation needed**
- ❌ **No rollback issues**
- ❌ **No port conflicts**
- ❌ **No disk space problems**
- ✅ **Free tier available** (always free)
- ✅ **Ready in 10 minutes**
- ✅ **Access from anywhere**

---

## 🚀 Step-by-Step Setup

### Step 1: Create Oracle Cloud Account (Free)

1. Go to: **https://www.oracle.com/cloud/free/**
2. Click **"Start for Free"**
3. Fill in:
   - Email address
   - Password (strong password)
   - Name, company (optional)
   - Country
   - **Credit card** (required but won't be charged for free tier)
4. Click **"Start My Free Trial"**
5. **Verify your email** (check inbox)

**Note:** Credit card is for verification only. Free tier services won't charge you.

---

### Step 2: Create Autonomous Database

1. **Log into Oracle Cloud Console:**
   - Go to: https://cloud.oracle.com/
   - Click **"Sign In"**
   - Enter your credentials

2. **Navigate to Autonomous Database:**
   - Click **Menu** (☰ hamburger icon, top left)
   - Go to **"Oracle Database"**
   - Click **"Autonomous Database"**

3. **Select Your Region:**
   - Choose region closest to you
   - Click **"Create Autonomous Database"**

4. **Configure Database:**
   
   **Basic Information:**
   - **Compartment:** Select your compartment (or create new)
   - **Display Name:** `sql-assistant-db` (any name)
   - **Database Name:** `SQLASST` (or leave default)
   
   **Workload Type:**
   - Select **"Transaction Processing"** or **"Data Warehouse"**
   - Both work fine for this project
   
   **Deployment Type:**
   - Select **"Shared Infrastructure"**
   
   **Always Free:**
   - ✅ **Check "Always Free"** (if available)
   - If not available, regular free tier is fine (trial period)
   
   **Configure Database:**
   - **Password:** Create a strong password ⚠️ **WRITE THIS DOWN!**
     - Must be 12-32 characters
     - Must include: uppercase, lowercase, numbers
     - Example: `MyCloudPass123!`
     - **This is your ADMIN password!**
   - **Confirm Password:** Enter again
   - **License Type:** Leave default

5. **Click "Create Autonomous Database"**
6. **Wait 5-10 minutes** for provisioning
   - Status will show: **Provisioning** → **Available**

---

### Step 3: Download Wallet (Connection File)

1. **Wait for database to show "Available" status** (green checkmark)

2. **Click on your database name** (e.g., `sql-assistant-db`)

3. **Click "DB Connection" button** (top of page)

4. **Download Wallet:**
   - Tab: **"Instance Wallet"**
   - Click **"Download Wallet"**
   - Enter wallet password (create one, write it down!)
   - Click **"Download"**
   - Save ZIP file (e.g., `Wallet_SQLASST.zip`)

5. **Extract the ZIP file:**
   - Extract to folder: `C:\wallet` (Windows) or `~/wallet` (Linux/Mac)
   - You'll see files like:
     - `tnsnames.ora` ← **This has connection info**
     - `sqlnet.ora`
     - Certificate files (.pem)

---

### Step 4: Get Connection Details

**Open `tnsnames.ora` file** (in extracted wallet folder)

You'll see entries like:
```
SQLASST_high = (description=...host=abc123.adb.us-ashburn-1.oraclecloud.com...)
SQLASST_low = (description=...)
SQLASST_medium = (description=...)
```

**What you need:**
- **Service Name:** `SQLASST_high` (or `_low`, `_medium` - high is recommended)
- **Host:** Found in the description (looks like `abc123.adb.region.oraclecloud.com`)
- **Port:** Usually `1522` (not 1521)

**Easier method:** Use the full connection string from wallet!

---

### Step 5: Configure Your .env File

Create or update `.env` file:

**Option A: Using TNS Names (Recommended)**

```env
# Set TNS_ADMIN environment variable first
# Windows: set TNS_ADMIN=C:\wallet
# Then use:
ORACLE_HOST=SQLASST_high
ORACLE_PORT=1522
ORACLE_SERVICE=SQLASST_high
ORACLE_USER=ADMIN
ORACLE_PASSWORD=your_admin_password_from_step_2

OPENAI_API_KEY=sk-your-key
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

**Option B: Direct Connection (No TNS)**

```env
ORACLE_HOST=abc123.adb.us-ashburn-1.oraclecloud.com
ORACLE_PORT=1522
ORACLE_SERVICE=abc123_sqlasst_high.adb.us-ashburn-1.oraclecloud.com
ORACLE_USER=ADMIN
ORACLE_PASSWORD=your_admin_password_from_step_2

OPENAI_API_KEY=sk-your-key
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

**Replace:**
- `your_admin_password_from_step_2` with password you set when creating database
- Connection details from your `tnsnames.ora` file

---

### Step 6: Set Up Wallet (For SSL/TLS)

Oracle Cloud requires SSL connection. You need to configure the wallet.

**Windows:**
```cmd
# Set environment variable
set TNS_ADMIN=C:\wallet

# Or set permanently:
# System Properties → Environment Variables → Add TNS_ADMIN = C:\wallet
```

**Linux/Mac:**
```bash
export TNS_ADMIN=~/wallet

# Or add to ~/.bashrc:
echo 'export TNS_ADMIN=~/wallet' >> ~/.bashrc
source ~/.bashrc
```

**Python code handles SSL automatically** with wallet configured!

---

### Step 7: Test Connection

```bash
python test_connection.py
```

**Should show:** ✅ Database connection successful!

If it fails, check:
- Wallet path is correct
- TNS_ADMIN environment variable is set
- Password is correct
- Database status is "Available"

---

## 🎯 Your Connection Summary

| Setting | Value |
|---------|-------|
| **Host** | From `tnsnames.ora` (e.g., `abc123.adb.region.oraclecloud.com`) |
| **Port** | `1522` (usually) |
| **Service** | From `tnsnames.ora` (e.g., `SQLASST_high`) |
| **User** | `ADMIN` |
| **Password** | Password you set when creating database |
| **Wallet** | Path to extracted wallet folder |

---

## 📊 Access Oracle Cloud Console

**Web Interface:**
1. Go to: https://cloud.oracle.com/
2. Navigate to your Autonomous Database
3. Click **"Database Actions"** → **"Open Database Actions"**
4. Login with `ADMIN` and your password
5. Access SQL Worksheet, Data Modeler, etc.

---

## 🧪 Complete Setup Process

```bash
# 1. Create Oracle Cloud account (free)
# 2. Create Autonomous Database (wait 10 min)
# 3. Download wallet
# 4. Extract wallet to C:\wallet
# 5. Set TNS_ADMIN=C:\wallet
# 6. Update .env with connection details
# 7. Test connection
python test_connection.py

# 8. Setup schema
python setup_database.py

# 9. Start backend
python -m uvicorn backend.main:app --reload

# 10. Start frontend
streamlit run frontend/app.py
```

---

## ✅ Advantages Over Local Installation

✅ **No installation needed**
✅ **No rollback issues**
✅ **Works on any machine** (just need internet)
✅ **Always available** (not just when your computer is on)
✅ **Backed up by Oracle**
✅ **Scalable** (can upgrade later if needed)

---

## 💰 Free Tier Limits

**Always Free includes:**
- 2 Autonomous Databases
- Each with:
  - 1 OCPU (compute)
  - 1 TB storage
  - **More than enough for this project!**

**No credit card charges** for always free services.

---

## 🔐 Security Notes

- Database is accessible over internet (protected by SSL/TLS)
- Use strong passwords
- Wallet files contain credentials - keep them secure
- Don't commit wallet files to version control

---

## 🆘 Troubleshooting

### Connection Fails?

**Check 1: TNS_ADMIN environment variable**
```cmd
# Windows
echo %TNS_ADMIN%
# Should show: C:\wallet

# Linux/Mac
echo $TNS_ADMIN
# Should show: ~/wallet
```

**Check 2: Wallet path is correct**
- Wallet folder should contain `tnsnames.ora`
- Path should match TNS_ADMIN variable

**Check 3: Database status**
- In Oracle Cloud Console, check database shows "Available"
- Not "Provisioning" or "Stopped"

**Check 4: Password**
- Make sure you're using the **ADMIN password** you set during creation
- Not the wallet password

### "DPI-1047: Cannot locate Oracle Client library"

**Solution:** For cloud, oracledb Python package handles this. Make sure:
```bash
pip install oracledb
```

### "ORA-12154: TNS:could not resolve the connect identifier"

**Solution:**
- Set TNS_ADMIN environment variable correctly
- Or use direct connection (Option B in .env)

---

## 🎉 That's It!

**No local installation needed!**
**No rollback issues!**
**Ready to use in 15 minutes!**

Your database is in the cloud and accessible from anywhere! ☁️

---

## 📝 Quick Reference Card

**Your Cloud Database Details:**

**Connection String:** `SQLASST_high` (or from tnsnames.ora)
**Host:** `[from wallet]`
**Port:** `1522`
**User:** `ADMIN`
**Password:** `[password you set]`
**Wallet:** `C:\wallet` (or your path)

**Your .env:**
```env
ORACLE_HOST=SQLASST_high
ORACLE_PORT=1522
ORACLE_SERVICE=SQLASST_high
ORACLE_USER=ADMIN
ORACLE_PASSWORD=your_password
TNS_ADMIN=C:\wallet
```

**Done!** 🚀

