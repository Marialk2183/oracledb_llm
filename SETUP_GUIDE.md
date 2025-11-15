# Setup Guide for AI-Powered Oracle SQL Assistant

## Prerequisites Checklist

- [ ] Python 3.11 or higher installed
- [ ] Oracle Database accessible (XE, Cloud Free Tier, or OCI Autonomous)
- [ ] Oracle Instant Client installed (for local development)
- [ ] OpenAI API key obtained
- [ ] Git installed (for cloning)

## Step-by-Step Setup

### 1. Python Environment Setup

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Oracle Database Setup

#### Option A: Oracle XE (Local)

1. Download Oracle XE from [Oracle Website](https://www.oracle.com/database/technologies/xe-downloads.html)
2. Install Oracle XE
3. Start Oracle service
4. Default connection:
   - Host: `localhost`
   - Port: `1521`
   - Service: `XE`
   - User: `SYSTEM`
   - Password: (set during installation)

#### Option B: Oracle Cloud Free Tier

1. Sign up for Oracle Cloud Free Tier account
2. Create an Always Free Autonomous Database
3. Download wallet file
4. Extract wallet to a secure location
5. Note connection details from wallet's `tnsnames.ora`

#### Option C: OCI Autonomous Database (Production)

1. Provision Autonomous Database in OCI
2. Download wallet
3. Configure TNS_ADMIN environment variable
4. Update connection details in `.env`

### 3. Oracle Instant Client Setup

#### Windows:
1. Download Oracle Instant Client Basic Package
2. Extract to `C:\oracle\instantclient_19_19`
3. Add `C:\oracle\instantclient_19_19` to System PATH
4. Restart terminal/IDE

#### Linux:
```bash
# Download and install
wget https://download.oracle.com/otn_software/linux/instantclient/instantclient-basic-linux.x64-19.19.0.0.0dbru.zip
unzip instantclient-basic-linux.x64-19.19.0.0.0dbru.zip
sudo mv instantclient_19_19 /opt/oracle/
export LD_LIBRARY_PATH=/opt/oracle/instantclient_19_19:$LD_LIBRARY_PATH
```

#### macOS:
```bash
brew install instantclient-basic
```

### 4. Environment Configuration

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` file with your credentials:
   ```env
   ORACLE_HOST=localhost
   ORACLE_PORT=1521
   ORACLE_SERVICE=XE
   ORACLE_USER=SYSTEM
   ORACLE_PASSWORD=your_password
   
   OPENAI_API_KEY=sk-your-key-here
   OPENAI_MODEL=gpt-4
   ```

3. **For OCI Autonomous Database**, use:
   ```env
   ORACLE_HOST=your_adb_host.adb.region.oraclecloud.com
   ORACLE_PORT=1522
   ORACLE_SERVICE=your_service_name_high.oraclecloud.internal
   ORACLE_USER=ADMIN
   ORACLE_PASSWORD=your_admin_password
   ```

### 5. Database Schema Setup

#### Using SQL*Plus:
```bash
sqlplus SYSTEM/password@localhost:1521/XE

# Run schema script
@database/schema.sql

# Run seed data script
@database/seed_data.sql
```

#### Using SQL Developer:
1. Connect to your database
2. Open `database/schema.sql`
3. Execute the script
4. Open `database/seed_data.sql`
5. Execute the script

#### Using Python script (alternative):
```python
import oracledb
import os

# Read SQL files
with open('database/schema.sql', 'r') as f:
    schema_sql = f.read()

# Connect and execute
conn = oracledb.connect(
    user=os.getenv('ORACLE_USER'),
    password=os.getenv('ORACLE_PASSWORD'),
    dsn=f"{os.getenv('ORACLE_HOST')}:{os.getenv('ORACLE_PORT')}/{os.getenv('ORACLE_SERVICE')}"
)
cursor = conn.cursor()

# Split by semicolon and execute each statement
for statement in schema_sql.split(';'):
    if statement.strip():
        cursor.execute(statement)

conn.commit()
cursor.close()
conn.close()
```

### 6. Verify Database Connection

Test connection:
```python
import oracledb
from dotenv import load_dotenv
import os

load_dotenv()

try:
    conn = oracledb.connect(
        user=os.getenv('ORACLE_USER'),
        password=os.getenv('ORACLE_PASSWORD'),
        dsn=f"{os.getenv('ORACLE_HOST')}:{os.getenv('ORACLE_PORT')}/{os.getenv('ORACLE_SERVICE')}"
    )
    print("✅ Database connection successful!")
    cursor = conn.cursor()
    cursor.execute("SELECT table_name FROM user_tables")
    tables = cursor.fetchall()
    print(f"Found {len(tables)} tables")
    conn.close()
except Exception as e:
    print(f"❌ Connection failed: {e}")
```

### 7. Start Backend Server

```bash
# Option 1: Direct Python
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000

# Option 2: Using startup script
# Windows:
start_backend.bat
# Linux/Mac:
chmod +x start_backend.sh
./start_backend.sh
```

Verify backend is running:
- API: http://localhost:8000
- Health check: http://localhost:8000/health
- API docs: http://localhost:8000/docs

### 8. Start Frontend

In a new terminal:
```bash
# Option 1: Direct Streamlit
streamlit run frontend/app.py

# Option 2: Using startup script
# Windows:
start_frontend.bat
# Linux/Mac:
chmod +x start_frontend.sh
./start_frontend.sh
```

Access frontend at: http://localhost:8501

## Troubleshooting

### Database Connection Issues

**Error**: `ORA-12154: TNS:could not resolve the connect identifier`
- **Solution**: Check DSN format. Use `host:port/service` or configure TNS names

**Error**: `ORA-12541: TNS:no listener`
- **Solution**: Ensure Oracle database service is running
- Check firewall settings for Oracle port

**Error**: `ORA-01017: invalid username/password`
- **Solution**: Verify credentials in `.env` file

### Oracle Client Issues

**Error**: `DPI-1047: Cannot locate a 64-bit Oracle Client library`
- **Solution**: 
  - Ensure Oracle Instant Client is installed
  - Add to PATH (Windows) or LD_LIBRARY_PATH (Linux)
  - Restart terminal/IDE

**Error**: `DPI-1073: initialization failed`
- **Solution**: Check Oracle client version compatibility
- Ensure all required client libraries are present

### OpenAI API Issues

**Error**: `Invalid API key`
- **Solution**: 
  - Verify API key in `.env`
  - Check OpenAI account has credits
  - Ensure key starts with `sk-`

**Error**: `Rate limit exceeded`
- **Solution**: Wait or upgrade OpenAI plan
- Consider using `gpt-3.5-turbo` instead of `gpt-4`

### Python Dependencies

**Error**: `ModuleNotFoundError: No module named 'oracledb'`
- **Solution**: `pip install oracledb`

**Error**: `ModuleNotFoundError: No module named 'fastapi'`
- **Solution**: `pip install -r requirements.txt`

## Docker Setup (Alternative)

If you prefer Docker:

```bash
# Build and start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

**Note**: For Docker, ensure Oracle database is accessible from Docker network, or use host.docker.internal for local connections.

## Next Steps

1. ✅ Verify backend API is accessible
2. ✅ Verify frontend loads correctly
3. ✅ Test natural language query: "Show me all customers"
4. ✅ Check query logs page
5. ✅ Browse schema viewer
6. ✅ Test PL/SQL generator

## Production Deployment

For production:
1. Set `LOG_QUERIES=true` (already default)
2. Configure proper CORS origins
3. Use environment-specific `.env` files
4. Enable HTTPS
5. Set up proper database user with limited permissions
6. Implement rate limiting
7. Add authentication/authorization
8. Set up monitoring and logging

## Getting Help

- Check application logs for detailed error messages
- Review Oracle and OpenAI documentation
- Check FastAPI and Streamlit documentation
- Verify all environment variables are set correctly

