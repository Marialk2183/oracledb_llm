# 🔑 How to Get/Set Oracle Database Password

## Quick Answer

Your Oracle password depends on which setup you're using:

---

## 📍 Scenario 1: You're Installing Oracle XE Now

**During installation**, you'll be asked to set a password for:
- **SYS user** (admin)
- **SYSTEM user** (regular admin - USE THIS ONE)

**This is the password you'll use in your `.env` file!**

```
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=the_password_you_set_during_installation
```

---

## 📍 Scenario 2: Oracle is Already Installed (You Don't Know Password)

### Option A: Ask Your IT/DBA
Contact your database administrator and ask for:
- Oracle connection string
- Username
- Password

### Option B: Reset Password (If You Have Admin Access)

**Windows:**
1. Open **Command Prompt as Administrator**
2. Stop Oracle service:
   ```cmd
   net stop OracleServiceXE
   ```
3. Connect without password:
   ```cmd
   sqlplus /nolog
   ```
4. Connect as SYSDBA:
   ```sql
   CONNECT / AS SYSDBA
   ```
5. Reset password:
   ```sql
   ALTER USER SYSTEM IDENTIFIED BY "YourNewPassword123";
   ```
6. Exit:
   ```sql
   EXIT;
   ```
7. Start Oracle service:
   ```cmd
   net start OracleServiceXE
   ```

**Linux:**
```bash
# Connect as SYSDBA
sqlplus / AS SYSDBA

# Reset password
ALTER USER SYSTEM IDENTIFIED BY "YourNewPassword123";
```

---

## 📍 Scenario 3: Oracle Cloud Free Tier

When creating Autonomous Database:
1. During **"Create Autonomous Database"** step
2. You set **"Administrator Password"**
3. **This is your password!**

Use:
```
ORACLE_USER=ADMIN
ORACLE_PASSWORD=the_password_you_set_during_creation
```

**If you forgot:**
- Go to Oracle Cloud Console
- Click your Autonomous Database
- **Administration** → **Reset Password**

---

## 📍 Scenario 4: Using Docker Oracle

When you run Docker container, you set the password:
```bash
docker run -e ORACLE_PWD=YourPassword123 ...
```

Use:
```
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=YourPassword123
```

---

## 📍 Scenario 5: No Database Yet - Choose Setup Method

### Easiest: Oracle XE Local Installation

**Windows:**
1. Download: https://www.oracle.com/database/technologies/xe-downloads.html
2. Install (takes 10-15 minutes)
3. **During install, set password** (remember it!)
4. Use that password in `.env`

**Linux:**
```bash
# Download and install
sudo yum install oracle-database-xe-21c

# Configure (you'll set password here)
sudo /etc/init.d/oracle-xe-21c configure
```

### Alternative: Oracle Cloud Free (No Installation)

1. Sign up: https://www.oracle.com/cloud/free/
2. Create Autonomous Database (takes 10 minutes)
3. **Set password during creation**
4. Download wallet for connection details

---

## 🧪 Test Your Password

After you have your password, test it:

**Method 1: Python Script**
```bash
# Make sure .env file has your password
python test_connection.py
```

**Method 2: SQL*Plus**
```bash
sqlplus SYSTEM/your_password@localhost:1521/XE
```

If you connect successfully → ✅ Password is correct!

---

## 📝 Your .env File Template

Once you have your password, create `.env`:

```env
# For Oracle XE (Local)
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XE
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=your_password_here

# For Oracle Cloud
ORACLE_HOST=your_host.adb.region.oraclecloud.com
ORACLE_PORT=1522
ORACLE_SERVICE=your_service_name
ORACLE_USER=ADMIN
ORACLE_PASSWORD=your_admin_password

# OpenAI (still need this)
OPENAI_API_KEY=sk-your-key
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

---

## 🎯 Quick Decision Guide

**I want to install locally:**
→ Use **Oracle XE** → Set password during install → Use SYSTEM user

**I don't want to install anything:**
→ Use **Oracle Cloud Free Tier** → Set password when creating DB → Use ADMIN user

**I have existing Oracle:**
→ Ask your DBA for connection details and password

**I want quick testing:**
→ Use **Docker Oracle XE** → Set password in docker command → Use SYSTEM user

---

## 🆘 Still Stuck?

1. **No Oracle installed?** → Install Oracle XE (takes 15 minutes)
2. **Don't remember password?** → Reset it using SYSDBA method above
3. **Connection fails?** → Run `python test_connection.py` to see error details
4. **Want cloud option?** → Sign up for Oracle Cloud Free Tier

See `ORACLE_DB_SETUP.md` for detailed setup instructions.

