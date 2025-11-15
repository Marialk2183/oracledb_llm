# 🐳 Quick Docker Setup Guide

## ✅ **Docker is Already Installed!**

Let's set up Oracle in Docker now.

---

## 🚀 **Option 1: Use the Setup Script (Easiest)**

**Run the PowerShell script:**

```powershell
.\setup_oracle_docker.ps1
```

This will:
- ✅ Check if Oracle image exists
- ✅ Create and start Oracle container
- ✅ Wait for database initialization
- ✅ Update your `.env` file automatically
- ✅ Show you what to do next

---

## 🚀 **Option 2: Manual Setup**

### **Step 1: Login to Oracle Container Registry**

You need a free Oracle account:

1. **Create account:** https://profile.oracle.com/myprofile/account/create-account.jsp
2. **Accept Container Registry terms** (if prompted)
3. **Login to Docker:**
   ```bash
   docker login container-registry.oracle.com
   ```
   - Username: Your Oracle account email
   - Password: Your Oracle account password

### **Step 2: Pull Oracle Image (One-time, ~3GB)**

```bash
docker pull container-registry.oracle.com/database/express:latest
```

**Takes 5-10 minutes depending on internet speed.**

### **Step 3: Run Oracle Container**

```bash
docker run -d --name oracle-xe `
  -p 1521:1521 `
  -p 5500:5500 `
  -e ORACLE_PWD=Oracle123! `
  container-registry.oracle.com/database/express:latest
```

**Replace `Oracle123!` with your desired password.**

### **Step 4: Wait for Initialization**

**Check logs:**
```bash
docker logs -f oracle-xe
```

**Wait until you see:**
```
DATABASE IS READY TO USE!
```

**This takes 10-15 minutes on first run.**

### **Step 5: Update .env File**

Create or update `.env`:

```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XEPDB1
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=Oracle123!

OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

**Replace `Oracle123!` with the password you set in Step 3.**

### **Step 6: Test Connection**

```bash
python test_connection.py
```

**Should see:**
```
✅ Database connection successful!
```

---

## ✅ **Quick Commands Reference**

### **Start Oracle:**
```bash
docker start oracle-xe
```

### **Stop Oracle:**
```bash
docker stop oracle-xe
```

### **View Logs:**
```bash
docker logs -f oracle-xe
```

### **Check Status:**
```bash
docker ps
```

### **Remove Container (if needed):**
```bash
docker stop oracle-xe
docker rm oracle-xe
```

---

## 🎯 **After Setup**

1. **Test connection:**
   ```bash
   python test_connection.py
   ```

2. **Setup database schema:**
   ```bash
   python setup_database.py
   ```

3. **Start backend:**
   ```bash
   python -m uvicorn backend.main:app --reload
   ```

4. **Start frontend (new terminal):**
   ```bash
   streamlit run frontend/app.py
   ```

---

## 🆘 **Troubleshooting**

### **Container won't start?**
- Check if Docker Desktop is running
- Check if port 1521 is already in use
- Check logs: `docker logs oracle-xe`

### **Can't login to Oracle registry?**
- Create free Oracle account first
- Accept Container Registry terms
- Try login again

### **Port 1521 in use?**
Use different ports:
```bash
docker run -d --name oracle-xe `
  -p 1522:1521 `
  -e ORACLE_PWD=Oracle123! `
  container-registry.oracle.com/database/express:latest
```

Then update `.env`: `ORACLE_PORT=1522`

---

## 🎉 **That's It!**

No installation rollback issues!
No service management!
Just Docker running Oracle! 🐳

---

## 📝 **Quick Start (All-in-One)**

```bash
# 1. Login (one-time)
docker login container-registry.oracle.com

# 2. Pull image (one-time, 5-10 min)
docker pull container-registry.oracle.com/database/express:latest

# 3. Run container (wait 10-15 min)
docker run -d --name oracle-xe -p 1521:1521 -p 5500:5500 -e ORACLE_PWD=Oracle123! container-registry.oracle.com/database/express:latest

# 4. Check logs (wait for "DATABASE IS READY")
docker logs -f oracle-xe

# 5. Update .env with password above
# 6. Test
python test_connection.py
```

**Done!** 🚀

