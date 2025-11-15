# 📥 Step-by-Step: Install Oracle XE Successfully

Follow these steps **exactly** to avoid rollback issues.

---

## ✅ Pre-Installation Checklist

Before you start, check these:

### 1. Check Disk Space
```cmd
# Open File Explorer → Right-click C: drive → Properties
# Need at least 12 GB free space
```

### 2. Check RAM
```cmd
# Open Task Manager (Ctrl+Shift+Esc)
# Close unnecessary programs
# Should have at least 2 GB RAM free
```

### 3. Stop Conflicting Services
```cmd
# Open Command Prompt as Administrator
netstat -ano | findstr :1521

# If you see output, something is using port 1521
# Open Services (services.msc) and stop:
# - OracleServiceXE
# - OracleXETNSListener
# - Any other Oracle services
```

### 4. Uninstall Previous Oracle (If Any)
```cmd
# Control Panel → Programs and Features
# Uninstall all Oracle components:
# - Oracle Database XE
# - Oracle Client
# - Any Oracle-related software
# Restart computer after uninstalling
```

### 5. Disable Antivirus Temporarily
- Temporarily disable antivirus during installation
- Or add installer to exclusions

---

## 🚀 Installation Steps

### Step 1: Download Oracle XE

1. Go to: **https://www.oracle.com/database/technologies/xe-downloads.html**
2. Click **"Download Oracle Database Express Edition"**
3. Choose **Windows x64** version
4. Accept license agreement
5. Download the ZIP file (about 2.5 GB)
   - File will be like: `OracleXE233_Windows.zip` or similar

### Step 2: Extract the Installer

1. Extract the ZIP file to a folder (e.g., `C:\OracleInstaller`)
2. You should see files like:
   - `setup.exe`
   - Other installation files

### Step 3: Run Installer as Administrator ⚠️ CRITICAL

**IMPORTANT:** Must run as Administrator!

1. **Right-click** on `setup.exe`
2. Select **"Run as administrator"**
3. Click **"Yes"** on UAC prompt

### Step 4: Installation Wizard

Follow these screens:

#### Screen 1: Welcome
- Click **"Next"**

#### Screen 2: Installation Location
- **Default location is fine**: `C:\app\oracle\product\...`
- Click **"Next"**

#### Screen 3: Configuration
- Select **"Use Windows Built-in Accounts"**
- Click **"Next"**

#### Screen 4: Database Passwords ⚠️ IMPORTANT

**This is the password you'll use in your .env file!**

1. **SYS Password**: Enter a strong password
   - Must be 8+ characters
   - Mix of uppercase, lowercase, numbers
   - Example: `MySysPass123!`
   - **Write this down!**

2. **SYSTEM Password**: Enter a strong password
   - Must be 8+ characters
   - Mix of uppercase, lowercase, numbers
   - Example: `MySystemPass123!`
   - **Write this down! (You'll use this one)**

3. **Confirm passwords** by entering them again
4. Click **"Next"**

#### Screen 5: Port Configuration
- **Port 1521** - Leave default (1521)
- **Enterprise Manager Port** - Leave default (5500)
- Click **"Next"**

#### Screen 6: Summary
- Review settings
- Click **"Install"**

### Step 5: Wait for Installation

**This takes 10-15 minutes. DO NOT:**
- ❌ Close the installer window
- ❌ Shut down computer
- ❌ Cancel the installation
- ❌ Run other heavy programs

**You'll see:**
- Progress bar showing installation progress
- Status messages
- Eventually: "Installation completed successfully" ✅

### Step 6: Post-Installation

After installation completes:

1. **Write down your passwords** (if you didn't already):
   - SYSTEM password: ________________
   - SYS password: ________________

2. **Click "Finish"** or "Close"

3. **Verify installation:**
   ```cmd
   # Open Command Prompt
   sqlplus SYSTEM/your_system_password@localhost:1521/XE
   ```
   
   If you see `SQL>` prompt → ✅ **Installation successful!**

---

## 🧪 Verify Installation

### Test 1: Check Services
```cmd
# Open Services (Win+R → services.msc)
# Look for:
# - OracleServiceXE (Status: Running)
# - OracleXETNSListener (Status: Running)
```

### Test 2: Test Connection
```cmd
# Open Command Prompt
sqlplus SYSTEM/your_password@localhost:1521/XE
```

**Should connect and show `SQL>` prompt.**

### Test 3: Check Port
```cmd
netstat -ano | findstr :1521
```

**Should show port 1521 listening.**

---

## 📝 Your .env File Setup

After successful installation, create `.env` file:

```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XE
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=your_SYSTEM_password_from_step_4

OPENAI_API_KEY=sk-your-openai-key
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

**Replace `your_SYSTEM_password_from_step_4` with the SYSTEM password you set!**

---

## 🎯 What to Do After Installation

### 1. Test Connection
```bash
python test_connection.py
```

**Should show:** ✅ Database connection successful!

### 2. Setup Database Schema
```bash
python setup_database.py
```

**Should create tables and insert sample data.**

### 3. Start Your Application
```bash
# Terminal 1: Backend
python -m uvicorn backend.main:app --reload

# Terminal 2: Frontend
streamlit run frontend/app.py
```

---

## 🐛 If Installation Fails/Rollbacks

### Check Installation Logs

**Location:**
```
C:\Program Files\Oracle\Inventory\logs
```

**Look for:**
- `installActions*.log` - Main installation log
- Files with "error" in name

**Common errors:**

#### Error: "Port 1521 already in use"
**Fix:**
```cmd
# Stop conflicting services
services.msc
# Stop OracleServiceXE if running
# Or uninstall previous Oracle
```

#### Error: "Insufficient disk space"
**Fix:**
- Free up at least 12 GB on C: drive
- Move files to another drive
- Clean temp files: `%TEMP%`

#### Error: "Service failed to start"
**Fix:**
```cmd
# Run Command Prompt as Administrator
sc query OracleServiceXE
# If exists, delete it:
sc delete OracleServiceXE
# Then reinstall
```

#### Error: "Access denied"
**Fix:**
- Run installer as Administrator
- Temporarily disable UAC (not recommended)
- Check antivirus isn't blocking

---

## ✅ Success Checklist

After installation, verify:

- [ ] Installation shows "completed successfully"
- [ ] OracleServiceXE service is running
- [ ] OracleXETNSListener service is running
- [ ] Can connect with `sqlplus SYSTEM/password@localhost:1521/XE`
- [ ] Port 1521 is listening (`netstat -ano | findstr :1521`)
- [ ] `.env` file created with correct SYSTEM password
- [ ] `python test_connection.py` works

**All checked?** → You're ready to use Oracle! 🎉

---

## 🆘 Still Having Issues?

### Option 1: Try Docker Instead
See `DOCKER_ORACLE_SETUP.md` - Much easier, no installation!

### Option 2: Oracle Cloud Free Tier
No installation needed - use cloud database.

### Option 3: Get Help
1. Check installation logs in `C:\Program Files\Oracle\Inventory\logs`
2. Look at last few lines for error messages
3. Share error with me for specific troubleshooting

---

## 💡 Tips for Success

✅ **Run as Administrator** - Most important!
✅ **Close other programs** - Free up RAM
✅ **Check disk space first** - At least 12 GB
✅ **Wait patiently** - Takes 10-15 minutes
✅ **Don't interrupt** - Let it complete
✅ **Write down passwords** - You'll need them!

---

## 🎉 You're Almost There!

Once installation completes successfully:
1. ✅ Create `.env` file with your SYSTEM password
2. ✅ Run `python test_connection.py`
3. ✅ Run `python setup_database.py`
4. ✅ Start backend and frontend
5. ✅ Start using your AI SQL Assistant!

**Good luck with the installation!** 🚀

