# 🗄️ Oracle Database Setup Guide

This guide shows you how to set up Oracle Database and get your connection details.

## Option 1: Oracle XE (Local - Easiest for Testing) ⭐ RECOMMENDED FOR BEGINNERS

### Download & Install Oracle XE

**Windows:**
1. Go to: https://www.oracle.com/database/technologies/xe-downloads.html
2. Download **Oracle Database Express Edition (XE) 21c or 23c**
3. Run the installer
4. During installation:
   - Choose "Use Windows Built-in Accounts"
   - Set a password for `SYS` and `SYSTEM` users (remember this!)
   - Default port: **1521**
   - Default service name: **XE**

**Linux:**
```bash
# Download Oracle XE
wget https://download.oracle.com/otn-pub/otn_software/db-express/oracle-database-xe-21c-1.0-1.ol8.x86_64.rpm

# Install
sudo yum localinstall oracle-database-xe-21c-1.0-1.ol8.x86_64.rpm

# Configure (set password during this step)
sudo /etc/init.d/oracle-xe-21c configure
```

**macOS:**
- Use Docker (see Option 3) or Oracle Cloud Free Tier

### After Installation

**Default Connection Details:**
```
Host: localhost
Port: 1521
Service: XE
Username: SYSTEM
Password: [the password you set during installation]
```

**Test Connection:**
```bash
# Windows Command Prompt
sqlplus SYSTEM/your_password@localhost:1521/XE

# Should connect and show SQL prompt: SQL>
```

### Your .env File Should Be:
```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XE
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=your_installation_password
```

---

## Option 2: Oracle Cloud Free Tier (Cloud - No Local Install) ⭐ FREE CLOUD OPTION

### Step 1: Sign Up for Oracle Cloud Free Tier

1. Go to: https://www.oracle.com/cloud/free/
2. Click "Start for Free"
3. Sign up with email (credit card required but won't be charged for free tier)
4. Verify your email

### Step 2: Create Autonomous Database

1. Log into Oracle Cloud Console: https://cloud.oracle.com/
2. Click **Menu** (hamburger icon) → **Oracle Database** → **Autonomous Database**
3. Click **Create Autonomous Database**
4. Configure:
   - **Compartment**: Select your compartment (create one if needed)
   - **Display Name**: `sql-assistant-db` (any name)
   - **Database Name**: `SQLASST` (auto-generated, you can change)
   - **Workload Type**: **Transaction Processing** or **Data Warehouse**
   - **Deployment Type**: **Shared Infrastructure**
   - **Always Free**: ✅ **Check this box** (if available)
   - **Administrator Password**: Create a strong password (remember this!)
     - Must be 12-32 characters
     - Must contain uppercase, lowercase, numbers
5. Click **Create Autonomous Database**
6. Wait 5-10 minutes for provisioning

### Step 3: Download Wallet (Connection Credentials)

1. Once database shows **Available** status, click on it
2. Click **DB Connection** button
3. Select **Instance Wallet** tab
4. Click **Download Wallet**
5. Enter a wallet password (remember this!)
6. Save the ZIP file (e.g., `Wallet_SQLASST.zip`)
7. Extract the ZIP file to a folder (e.g., `C:\wallet` or `~/wallet`)

Inside the wallet folder, you'll find:
- `tnsnames.ora` - Contains connection details
- Various certificate files

### Step 4: Get Connection Details from tnsnames.ora

Open `tnsnames.ora` file. You'll see entries like:

```
sqlasst_high = (description=...)
sqlasst_low = (description=...)
sqlasst_medium = (description=...)
```

Each entry has connection details embedded. You need:
- **Host**: Look for `host=` in the description
- **Port**: Usually **1522** (not 1521)
- **Service**: The service name (e.g., `sqlasst_high.oraclecloud.internal`)

**Easier Method**: Use the wallet's connection strings directly!

### Step 5: Configure Environment

**Option A: Use TNS Names (Recommended)**

1. Extract wallet to: `C:\wallet` (Windows) or `~/wallet` (Linux/Mac)
2. Set environment variable:
   ```bash
   # Windows (Command Prompt)
   set TNS_ADMIN=C:\wallet
   
   # Windows (PowerShell)
   $env:TNS_ADMIN="C:\wallet"
   
   # Linux/Mac
   export TNS_ADMIN=~/wallet
   ```

3. Your `.env` file:
   ```env
   ORACLE_HOST=sqlasst_high  # Use the TNS alias from tnsnames.ora
   ORACLE_PORT=1522
   ORACLE_SERVICE=sqlasst_high.oraclecloud.internal
   ORACLE_USER=ADMIN
   ORACLE_PASSWORD=your_admin_password_from_step_2
   ```

**Option B: Direct Connection (Without TNS)**

Extract connection details from wallet:
```env
ORACLE_HOST=abc123.adb.us-ashburn-1.oraclecloud.com
ORACLE_PORT=1522
ORACLE_SERVICE=abc123_sqlasst_high.adb.us-ashburn-1.oraclecloud.com
ORACLE_USER=ADMIN
ORACLE_PASSWORD=your_admin_password
```

### Test Connection

```bash
# Test with Python
python test_connection.py

# Or use SQL*Plus
sqlplus ADMIN/your_password@sqlasst_high
```

---

## Option 3: Docker Oracle XE (Quick & Portable)

### Install Docker Desktop

1. Download: https://www.docker.com/products/docker-desktop/
2. Install and start Docker Desktop

### Run Oracle XE Container

```bash
docker run -d --name oracle-xe \
  -p 1521:1521 \
  -p 5500:5500 \
  -e ORACLE_PWD=YourPassword123 \
  container-registry.oracle.com/database/express:latest
```

**Wait 5-10 minutes** for Oracle to initialize.

### Connection Details

```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XEPDB1
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=YourPassword123
```

### Access Oracle Enterprise Manager

Open browser: http://localhost:5500/em
- Username: `SYSTEM`
- Password: `YourPassword123`

---

## Option 4: Using Existing Oracle Database

If you already have Oracle Database installed:

1. **Find your connection details:**
   - Ask your DBA (Database Administrator)
   - Check existing configuration files
   - Look for `tnsnames.ora` file

2. **Common locations for connection info:**
   - `$ORACLE_HOME/network/admin/tnsnames.ora`
   - `C:\oracle\product\...\network\admin\tnsnames.ora`

3. **Test connection:**
   ```bash
   sqlplus username/password@connection_string
   ```

---

## 🧪 Verify Your Setup

After choosing an option above, test your connection:

### Method 1: Using Python Script
```bash
python test_connection.py
```

### Method 2: Using SQL*Plus
```bash
# Windows
sqlplus SYSTEM/password@localhost:1521/XE

# Linux/Mac
sqlplus SYSTEM/password@localhost:1521/XE
```

If you see `SQL>` prompt, you're connected! ✅

### Method 3: Test Connection String
Create a test file `test_quick.py`:
```python
import oracledb
import os
from dotenv import load_dotenv

load_dotenv()

try:
    conn = oracledb.connect(
        user=os.getenv('ORACLE_USER'),
        password=os.getenv('ORACLE_PASSWORD'),
        dsn=f"{os.getenv('ORACLE_HOST')}:{os.getenv('ORACLE_PORT')}/{os.getenv('ORACLE_SERVICE')}"
    )
    print("✅ Connection successful!")
    conn.close()
except Exception as e:
    print(f"❌ Connection failed: {e}")
```

---

## 📋 Quick Reference: Connection Details

| Setup Method | Host | Port | Service | User | Password |
|-------------|------|------|---------|------|----------|
| **Oracle XE Local** | localhost | 1521 | XE | SYSTEM | [Set during install] |
| **Oracle Cloud Free** | [From wallet] | 1522 | [From wallet] | ADMIN | [Set during creation] |
| **Docker XE** | localhost | 1521 | XEPDB1 | SYSTEM | [Set in docker run] |
| **Existing DB** | [Ask DBA] | [Usually 1521] | [Check tnsnames.ora] | [Your username] | [Your password] |

---

## 🔐 Finding Your Password

### If you forgot your password:

**Oracle XE (Local):**
```sql
-- Connect as SYS (if you know SYS password)
sqlplus SYS/password@localhost:1521/XE AS SYSDBA

-- Reset SYSTEM password
ALTER USER SYSTEM IDENTIFIED BY "NewPassword123";
```

**Oracle Cloud:**
- Go to Oracle Cloud Console
- Click on your Autonomous Database
- Click **Administration** → **Reset Password**
- Set new password

**Docker:**
- Restart container with new password:
```bash
docker rm -f oracle-xe
docker run -d --name oracle-xe -p 1521:1521 -e ORACLE_PWD=NewPassword123 container-registry.oracle.com/database/express:latest
```

---

## 🚀 Next Steps After Database Setup

1. ✅ Test connection: `python test_connection.py`
2. ✅ Setup schema: `python setup_database.py`
3. ✅ Start backend: `python -m uvicorn backend.main:app --reload`
4. ✅ Start frontend: `streamlit run frontend/app.py`

---

## 💡 Recommendation

**For beginners:** Start with **Oracle XE (Local)** - it's the easiest to set up.

**For cloud testing:** Use **Oracle Cloud Free Tier** - no local installation needed.

**For production:** Use **Oracle Cloud Autonomous Database** (paid tier) or your organization's Oracle setup.

---

## ❓ Still Need Help?

Common issues:
- **"ORA-12541: TNS:no listener"** → Oracle service not running
- **"ORA-01017: invalid username/password"** → Wrong credentials
- **"DPI-1047: Cannot locate Oracle Client"** → Install Oracle Instant Client

See `SETUP_GUIDE.md` for detailed troubleshooting.

