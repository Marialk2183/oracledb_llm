# 🐳 Docker Management Guide

## ✅ **Short Answer: Yes, Docker Must Be Running**

**To use your Oracle database, you need:**
1. ✅ Docker Desktop running
2. ✅ Oracle container (`oracle-xe`) running

**But you can start/stop it anytime!**

---

## 🚀 **Daily Usage**

### **Starting Your Application:**

**Step 1: Start Docker Desktop**
- Open Docker Desktop (if not already running)
- Wait for it to fully start (whale icon in system tray)

**Step 2: Start Oracle Container**
```bash
docker start oracle-xe
```

**Step 3: Wait 10-30 seconds** for database to initialize

**Step 4: Start Your Application**
```bash
# Terminal 1 - Backend
python -m uvicorn backend.main:app --reload

# Terminal 2 - Frontend
streamlit run frontend/app.py
```

---

## 🛑 **Stopping Your Application**

**To stop everything:**

**Step 1: Stop Your Application**
- Press `Ctrl+C` in both terminals (backend and frontend)

**Step 2: Stop Oracle Container (Optional)**
```bash
docker stop oracle-xe
```
**Note:** This saves resources but means you'll need to start it again next time.

**Step 3: Stop Docker Desktop (Optional)**
- Right-click Docker icon in system tray → Quit Docker Desktop

---

## ⚡ **Quick Commands**

### **Start Oracle:**
```bash
docker start oracle-xe
```

### **Stop Oracle:**
```bash
docker stop oracle-xe
```

### **Check if Running:**
```bash
docker ps
```
Should show `oracle-xe` in the list if running.

### **View Logs:**
```bash
docker logs -f oracle-xe
```

### **Restart Oracle:**
```bash
docker restart oracle-xe
```

---

## 💾 **Data Persistence**

**Good news:** Your data is saved!

- ✅ **Database data persists** when you stop the container
- ✅ **Tables and data remain** after restart
- ✅ **No need to re-setup** schema each time

**The only thing you lose when stopping:**
- ❌ Active connections (will reconnect on start)
- ❌ Temporary data (sessions, etc.)

---

## 📋 **Typical Workflow**

### **Every Time You Want to Work:**

```bash
# 1. Start Docker Desktop (if not running)
#    - Click Docker Desktop icon
#    - Wait for it to start

# 2. Start Oracle
docker start oracle-xe

# 3. Wait 10-30 seconds
#    Check: docker logs oracle-xe --tail 5

# 4. Start backend
python -m uvicorn backend.main:app --reload

# 5. Start frontend (new terminal)
streamlit run frontend/app.py
```

### **When You're Done:**

```bash
# 1. Stop frontend (Ctrl+C)
# 2. Stop backend (Ctrl+C)
# 3. Stop Oracle (optional - saves resources)
docker stop oracle-xe

# 4. Stop Docker Desktop (optional)
```

---

## 🎯 **Options**

### **Option 1: Keep Docker Running (Recommended for Development)**
- ✅ Fast startup (no waiting)
- ✅ Always available
- ❌ Uses some resources (~500MB RAM)

**Best for:** Active development, daily use

### **Option 2: Start/Stop as Needed**
- ✅ Saves resources when not using
- ❌ Need to start Docker + container each time
- ❌ Wait 10-30 seconds for initialization

**Best for:** Occasional use, saving resources

---

## ⚙️ **Auto-Start Setup (Optional)**

### **Auto-Start Docker Desktop:**
1. Open Docker Desktop
2. Settings (gear icon)
3. General → Check "Start Docker Desktop when you log in"
4. Apply & Restart

### **Auto-Start Oracle Container:**
Create a startup script or add to Docker Desktop:
```bash
# Docker Desktop will remember running containers
# Just start Docker Desktop, then:
docker start oracle-xe
```

Or use Docker Compose (always starts):
```bash
# Create docker-compose.yml with restart policy
# Then: docker-compose up -d
```

---

## 🚀 **Quick Start Script**

Create `start_everything.bat`:

```batch
@echo off
echo Starting Docker Oracle and Application...

REM Check if Docker is running
docker ps >nul 2>&1
if %ERRORLEVEL% neq 0 (
    echo Starting Docker Desktop...
    start "" "C:\Program Files\Docker\Docker\Docker Desktop.exe"
    echo Waiting for Docker to start...
    timeout /t 15 /nobreak >nul
)

REM Start Oracle
echo Starting Oracle...
docker start oracle-xe
timeout /t 10 /nobreak >nul

REM Check if ready
docker logs oracle-xe --tail 5 | findstr "READY" >nul
if %ERRORLEVEL% equ 0 (
    echo ✅ Oracle is ready!
) else (
    echo ⏳ Oracle is still starting... Check: docker logs -f oracle-xe
)

echo.
echo Starting backend...
start cmd /k "python -m uvicorn backend.main:app --reload"

timeout /t 3 /nobreak >nul

echo Starting frontend...
start cmd /k "streamlit run frontend/app.py"

echo.
echo ✅ Everything is starting!
echo Backend: http://localhost:8000
echo Frontend: http://localhost:8501
pause
```

---

## 📊 **Resource Usage**

**When Oracle container is running:**
- RAM: ~500MB - 1GB
- CPU: Minimal (idle)
- Disk: ~15GB (one-time)

**When stopped:**
- RAM: 0MB
- CPU: 0%
- Disk: Same (data persists)

---

## 🎉 **Summary**

**Yes, Docker needs to be running, but:**
- ✅ You can start/stop anytime
- ✅ Data persists between sessions
- ✅ Quick to start (10-30 seconds)
- ✅ No re-setup needed

**Typical usage:**
1. Start Docker Desktop
2. `docker start oracle-xe`
3. Use your app
4. `docker stop oracle-xe` when done (optional)

---

## 💡 **Pro Tip**

**For development:** Keep Docker running, it's convenient.

**For production:** Use Oracle Cloud (always on, no Docker needed).

---

**That's it! Docker is just like a service - start it when you need it!** 🐳

