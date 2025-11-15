# 🐳 Oracle Database Using Docker - EASIEST METHOD

If Oracle installation keeps rolling back, **use Docker instead!** No installation needed.

---

## ✅ Why Docker is Better

- ❌ **No installation rollback issues**
- ❌ **No port conflicts**
- ❌ **No disk space conflicts**
- ✅ **Runs in isolated container**
- ✅ **Easy to remove if needed**
- ✅ **Works the same way**

---

## 🚀 Quick Setup (3 Steps)

### Step 1: Install Docker Desktop

**Download:**
- Windows: https://www.docker.com/products/docker-desktop/
- Install Docker Desktop
- **Start Docker Desktop** (keep it running)

**Verify Docker works:**
```bash
docker --version
# Should show: Docker version ...
```

---

### Step 2: Pull Oracle Image (One-time Setup)

**Login to Oracle Container Registry:**

First, you need an Oracle account (free):
1. Create account: https://profile.oracle.com/myprofile/account/create-account.jsp
2. Accept terms for Oracle Container Registry

**Login:**
```bash
docker login container-registry.oracle.com
# Username: your_oracle_account_email
# Password: your_oracle_account_password
```

**Pull Oracle XE image:**
```bash
docker pull container-registry.oracle.com/database/express:latest
```

**This downloads ~3GB, takes 5-10 minutes depending on internet speed.**

---

### Step 3: Run Oracle Container

```bash
docker run -d --name oracle-xe \
  -p 1521:1521 \
  -p 5500:5500 \
  -e ORACLE_PWD=YourPassword123 \
  container-registry.oracle.com/database/express:latest
```

**What this does:**
- `-d` = Run in background (detached)
- `--name oracle-xe` = Name the container
- `-p 1521:1521` = Map port 1521
- `-p 5500:5500` = Map port 5500 (Enterprise Manager)
- `-e ORACLE_PWD=...` = Set SYSTEM password
- Last part = Oracle image to use

**Wait 10-15 minutes** for Oracle to initialize (first time only).

---

## 🧪 Verify It's Working

### Check Container Status:
```bash
docker ps
```

**Should show `oracle-xe` container running.**

### Check Logs:
```bash
docker logs oracle-xe
```

**Look for:**
```
DATABASE IS READY TO USE!
```

### Test Connection:
```bash
# Wait until you see "DATABASE IS READY TO USE!" in logs
sqlplus SYSTEM/YourPassword123@localhost:1521/XEPDB1
```

Or use Python:
```bash
python test_connection.py
```

(Update your `.env` file first - see below)

---

## 📝 Update Your .env File

Create or update `.env`:

```env
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XEPDB1
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=YourPassword123

OPENAI_API_KEY=sk-your-key
OPENAI_MODEL=gpt-4
LOG_QUERIES=true
```

**Note:** Service is `XEPDB1` (not `XE`) for Docker version.

---

## 🎯 Your Connection Details

| Setting | Value |
|---------|-------|
| Host | `localhost` |
| Port | `1521` |
| Service | `XEPDB1` |
| User | `SYSTEM` |
| Password | `YourPassword123` (what you set in docker run) |

---

## 📊 Access Oracle Enterprise Manager

Open browser: **http://localhost:5500/em**

- Username: `SYSTEM`
- Password: `YourPassword123`

---

## 🛠️ Useful Docker Commands

### Start Oracle:
```bash
docker start oracle-xe
```

### Stop Oracle:
```bash
docker stop oracle-xe
```

### View Logs:
```bash
docker logs oracle-xe
docker logs -f oracle-xe  # Follow logs in real-time
```

### Remove Oracle (if needed):
```bash
docker stop oracle-xe
docker rm oracle-xe
```

### Restart Oracle:
```bash
docker restart oracle-xe
```

---

## ✅ Complete Setup Process

```bash
# 1. Install Docker Desktop
# 2. Login to Oracle registry
docker login container-registry.oracle.com

# 3. Pull image (one time, takes 5-10 min)
docker pull container-registry.oracle.com/database/express:latest

# 4. Run container (wait 10-15 min for first init)
docker run -d --name oracle-xe \
  -p 1521:1521 \
  -p 5500:5500 \
  -e ORACLE_PWD=MyPassword123 \
  container-registry.oracle.com/database/express:latest

# 5. Check logs (wait for "DATABASE IS READY")
docker logs -f oracle-xe

# 6. Update .env file with password above
# 7. Test connection
python test_connection.py

# 8. Setup schema
python setup_database.py
```

---

## 🎉 That's It!

No installation rollback issues!
No port conflicts!
No disk space issues!

Just Docker running Oracle in a container. 🐳

---

## 🆘 Troubleshooting Docker

### Container won't start?
```bash
docker logs oracle-xe
# Check error messages
```

### Port already in use?
```bash
# Use different ports
docker run -d --name oracle-xe \
  -p 1522:1521 \
  -p 5501:5500 \
  -e ORACLE_PWD=MyPassword123 \
  container-registry.oracle.com/database/express:latest
```

Then update `.env` port to `1522`.

### Can't login to Oracle registry?
- Create free Oracle account
- Accept Container Registry terms
- Try login again

---

## 💡 Advantages Over Installation

✅ **No rollback issues**
✅ **Easy to remove** (`docker rm oracle-xe`)
✅ **Portable** (works on any machine with Docker)
✅ **Isolated** (doesn't affect system)
✅ **Quick setup** (15 minutes total)

**This is the easiest way to get Oracle running!** 🚀

