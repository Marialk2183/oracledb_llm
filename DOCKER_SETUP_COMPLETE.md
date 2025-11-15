# 🐳 Complete Docker Oracle Setup - Step by Step

Follow these steps exactly to get Oracle running in Docker (no installation rollback!)

---

## ✅ Prerequisites

- Windows 10/11 (64-bit)
- 4 GB RAM minimum (you have 73 GB free disk - perfect!)
- Internet connection

---

## 🚀 Step 1: Install Docker Desktop

### Download Docker Desktop:

1. **Go to:** https://www.docker.com/products/docker-desktop/
2. **Click:** "Download for Windows"
3. **Download:** `Docker Desktop Installer.exe`
4. **Run installer:**
   - Check "Use WSL 2 instead of Hyper-V" (if available)
   - Leave other defaults
   - Click "Ok" and wait for installation
5. **Restart computer** when prompted
6. **Start Docker Desktop** from Start menu
7. **Wait for Docker to start** (whale icon in system tray)

### Verify Docker Works:

```cmd
# Open Command Prompt or PowerShell
docker --version
```

**Should show:** `Docker version 24.x.x` or similar

**If Docker isn't working:**
- Make sure Docker Desktop is running (check system tray)
- Restart Docker Desktop
- Check if virtualization is enabled in BIOS (if needed)

---

## 🔐 Step 2: Login to Oracle Container Registry

**You need a free Oracle account to download Oracle image:**

### Create Oracle Account (if you don't have one):

1. **Go to:** https://profile.oracle.com/myprofile/account/create-account.jsp
2. **Fill in:**
   - Email address
   - Password
   - Name, country
3. **Accept terms**
4. **Verify email**

### Accept Container Registry Terms:

1. **Go to:** https://container-registry.oracle.com/
2. **Login** with your Oracle account
3. **Navigate to:** "Oracle Database" → "Express Edition"
4. **Accept the terms** (check the agreement box)
5. **Click:** "Continue"

### Login via Command Line:

```cmd
# Open Command Prompt
docker login container-registry.oracle.com

# Username: your_oracle_account_email
# Password: your_oracle_account_password
```

**You should see:** `Login Succeeded`

---

## 📥 Step 3: Pull Oracle Image

**This downloads Oracle (~3GB, takes 5-10 minutes):**

```cmd
# Open Command Prompt or PowerShell
docker pull container-registry.oracle.com/database/express:latest
```

**Wait for download to complete** (you'll see progress bars)

**When done, verify:**
```cmd
docker images | findstr oracle
```

**Should show Oracle image listed.**

---

## 🚀 Step 4: Run Oracle Container

**Start Oracle in Docker:**

```cmd
docker run -d --name oracle-xe \
  -p 1521:1521 \
  -p 5500:5500 \
  -e ORACLE_PWD=MyPassword123 \
  container-registry.oracle.com/database/express:latest
```

**Replace `MyPassword123` with your own password** (write it down!)

**What this does:**
- `-d` = Run in background
- `--name oracle-xe` = Name the container
- `-p 1521:1521` = Map port 1521
- `-p 5500:5500` = Map port 5500 (Enterprise Manager)
- `-e ORACLE_PWD=...` = Set SYSTEM password

---

## ⏳ Step 5: Wait for Oracle to Initialize

**First time setup takes 10-15 minutes. Check progress:**

```cmd
# View logs (real-time)
docker logs -f oracle-xe
```

**Watch for this message:**
```
DATABASE IS READY TO USE!
```

**When you see this → Oracle is ready!** ✅

**Press `Ctrl+C` to stop watching logs** (container keeps running)

---

## ✅ Step 6: Verify It's Working

### Check Container Status:

```cmd
docker ps
```

**Should show `oracle-xe` container running** (status: Up)

### Test Connection:

```cmd
# Test with SQL*Plus (if you have it)
sqlplus SYSTEM/MyPassword123@localhost:1521/XEPDB1

# OR test with Python (create test file)
```

---

## 📝 Step 7: Create .env File

**Create `.env` file in your project root:**

```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XEPDB1
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=MyPassword123

OPENAI_API_KEY=sk-your-openai-api-key-here
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

**Replace:**
- `MyPassword123` with password you set in Step 4
- `sk-your-openai-api-key-here` with your OpenAI API key

**Note:** Service is `XEPDB1` (not `XE`) for Docker Oracle!

---

## 🧪 Step 8: Test Connection

```bash
python test_connection.py
```

**Should show:**
```
✅ Database connection successful!
✅ Oracle version: ...
✅ Found X user tables
```

**If it works → You're ready!** 🎉

---

## 🗄️ Step 9: Setup Database Schema

```bash
python setup_database.py
```

**This will:**
- Create tables (customers, orders, products, etc.)
- Insert sample data
- Set up indexes

**Wait for:** `✅ Database setup complete!`

---

## 🚀 Step 10: Start Your Application!

### Start Backend (Terminal 1):

```bash
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

**Should see:** `Application startup complete.`

### Start Frontend (Terminal 2):

```bash
streamlit run frontend/app.py
```

**Browser should open to:** http://localhost:8501

**Try a query:** "Show me all customers"

---

## 🛠️ Useful Docker Commands

### View Logs:
```cmd
docker logs oracle-xe
docker logs -f oracle-xe  # Follow logs
```

### Stop Oracle:
```cmd
docker stop oracle-xe
```

### Start Oracle:
```cmd
docker start oracle-xe
```

### Restart Oracle:
```cmd
docker restart oracle-xe
```

### Remove Oracle (if needed):
```cmd
docker stop oracle-xe
docker rm oracle-xe
```

### Check Status:
```cmd
docker ps              # Running containers
docker ps -a           # All containers
docker images          # All images
```

---

## 🌐 Access Oracle Enterprise Manager

**Web Interface:**
- URL: http://localhost:5500/em
- Username: `SYSTEM`
- Password: `MyPassword123` (your password)

---

## 🐛 Troubleshooting

### Container won't start?

```cmd
# Check logs for errors
docker logs oracle-xe

# Common issues:
# - Port 1521 already in use → Stop other Oracle services
# - Insufficient resources → Close other programs
```

### Port already in use?

```cmd
# Use different port
docker run -d --name oracle-xe \
  -p 1522:1521 \
  -p 5501:5500 \
  -e ORACLE_PWD=MyPassword123 \
  container-registry.oracle.com/database/express:latest
```

Then update `.env` port to `1522`.

### Can't login to Oracle registry?

- Make sure you accepted terms: https://container-registry.oracle.com/
- Check username/password are correct
- Try: `docker logout container-registry.oracle.com` then login again

### Connection fails?

- Make sure container is running: `docker ps`
- Check logs: `docker logs oracle-xe`
- Verify `.env` has correct password
- Make sure you're using `XEPDB1` as service name

---

## ✅ Success Checklist

- [ ] Docker Desktop installed and running
- [ ] Logged into Oracle Container Registry
- [ ] Oracle image downloaded
- [ ] Container running (`docker ps` shows it)
- [ ] Saw "DATABASE IS READY TO USE!" in logs
- [ ] `.env` file created with correct password
- [ ] `python test_connection.py` works
- [ ] `python setup_database.py` completed
- [ ] Backend starts successfully
- [ ] Frontend opens in browser

**All checked?** → You're done! 🎉

---

## 📋 Quick Reference

**Container Name:** `oracle-xe`  
**Port:** `1521`  
**Service:** `XEPDB1`  
**User:** `SYSTEM`  
**Password:** `[password you set]`  
**Web Interface:** http://localhost:5500/em

**Your .env:**
```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XEPDB1
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=[your_password]
```

---

## 🎯 Next Steps

1. ✅ Oracle running in Docker
2. ✅ Connection tested
3. ✅ Schema created
4. ✅ Start backend and frontend
5. ✅ Start using your AI SQL Assistant!

**You're all set! No more rollback issues!** 🐳🚀

