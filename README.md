# AI-Powered Oracle SQL & PL/SQL Assistant

A comprehensive full-stack web application that leverages AI (OpenAI GPT) to convert natural language queries into Oracle SQL, execute them, provide explanations, generate PL/SQL code, and suggest performance optimizations.

## 🎯 Features

- ✅ **Natural Language to SQL**: Convert plain English queries to Oracle SQL
- ✅ **SQL Execution**: Execute queries and view results in a clean table format
- ✅ **Query Explanation**: Get plain English explanations of SQL queries
- ✅ **PL/SQL Generator**: Generate procedures, functions, and triggers from descriptions
- ✅ **Index Suggestions**: AI-powered performance optimization recommendations
- ✅ **Schema Introspection**: Browse database schema metadata
- ✅ **Query Logging**: Track all queries with execution times and results
- ✅ **Error Handling**: Graceful error handling with fix suggestions
- ✅ **Professional UI**: Modern Streamlit dashboard with multiple pages

## 🏗️ Architecture

```
PROJECT/
├── backend/              # FastAPI backend
│   ├── main.py          # FastAPI app entry point
│   ├── config.py        # Configuration management
│   ├── database.py      # Oracle DB connection & utilities
│   ├── services/        # Business logic services
│   │   ├── llm_service.py      # OpenAI integration
│   │   ├── query_service.py    # SQL execution service
│   │   └── log_service.py      # Query logging service
│   └── routers/         # API endpoints
│       ├── sql.py       # SQL query endpoints
│       ├── plsql.py     # PL/SQL generation endpoints
│       ├── schema.py    # Schema metadata endpoints
│       ├── logs.py      # Logs endpoints
│       └── suggestions.py  # Index suggestions endpoints
├── frontend/            # Streamlit UI
│   └── app.py           # Main Streamlit application
├── database/            # Database scripts
│   ├── schema.sql       # Table creation scripts
│   ├── seed_data.sql    # Sample data
│   └── ER_Diagram.md    # Entity relationship diagram
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variables template
├── Dockerfile           # Backend Docker image
├── Dockerfile.frontend  # Frontend Docker image
├── docker-compose.yml   # Docker Compose configuration
└── README.md            # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.11+
- Oracle Database (Oracle XE, Oracle Cloud Free Tier, or OCI Autonomous DB)
- OpenAI API key
- Oracle Instant Client (for local development)

### Installation Steps

1. **Clone the repository and navigate to project directory**

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and fill in:
   - Oracle database credentials
   - OpenAI API key

4. **Set up Oracle Database**

   **Option A: Using existing Oracle database**
   - Ensure Oracle database is running and accessible
   - Note your connection details (host, port, service name, user, password)

   **Option B: Using Oracle XE (local)**
   ```bash
   # Download Oracle XE from Oracle website
   # Install and start Oracle service
   # Default connection: localhost:1521/XE
   ```

   **Option C: Using Oracle Cloud Free Tier**
   - Create a free Oracle Cloud account
   - Provision an Always Free Autonomous Database
   - Download wallet and configure connection

5. **Initialize database schema**
   ```bash
   # Connect to Oracle database using SQL*Plus or SQL Developer
   sqlplus SYSTEM/password@localhost:1521/XE
  
   # Run schema script
   @database/schema.sql
  
   # Run seed data script
   @database/seed_data.sql
   ```

6. **Start the backend server**
   ```bash
   # From project root
   python -m backend.main
   # OR
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```

7. **Start the frontend (in a new terminal)**
   ```bash
   streamlit run frontend/app.py
   ```

8. **Access the application**
   - Frontend: http://localhost:8501
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

## 🐳 Docker Deployment

### Using Docker Compose (Recommended)

```bash
# Make sure .env file is configured
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Using Docker individually

**Backend:**
```bash
docker build -t sql-assistant-backend .
docker run -p 8000:8000 --env-file .env sql-assistant-backend
```

**Frontend:**
```bash
docker build -f Dockerfile.frontend -t sql-assistant-frontend .
docker run -p 8501:8501 sql-assistant-frontend
```

## 🔧 Configuration

### Environment Variables

Edit `.env` file with your settings:

```env
# Oracle Database
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XE
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=your_password

# OpenAI
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-4  # or gpt-3.5-turbo for faster/cheaper

# Application
MAX_QUERY_LENGTH=1000
LOG_QUERIES=true
```

### Oracle Instant Client Setup (Local Development)

**Windows:**
1. Download Oracle Instant Client Basic Package
2. Extract to `C:\oracle\instantclient_19_19`
3. Add to PATH environment variable

**Linux:**
```bash
# Install via package manager or download from Oracle
# Ensure libaio1 is installed
sudo apt-get install libaio1
```

**macOS:**
```bash
brew install instantclient-basic
```

## 🔌 Connecting to OCI Autonomous Database

To connect to Oracle Cloud Infrastructure (OCI) Autonomous Database:

1. **Download wallet** from OCI console
2. **Update `.env`**:
   ```env
   ORACLE_HOST=your_adb_host.adb.region.oraclecloud.com
   ORACLE_PORT=1522
   ORACLE_SERVICE=your_adb_service_name_high.oraclecloud.internal
   ORACLE_USER=ADMIN
   ORACLE_PASSWORD=your_admin_password
   ```

3. **Configure TNS** (if using wallet):
   - Extract wallet files
   - Set `TNS_ADMIN` environment variable to wallet directory
   - Update `ORACLE_SERVICE` to use TNS entry name

4. **SSL/TLS**: OCI ADB requires SSL. The `oracledb` Python package handles this automatically with wallet configuration.

## 📖 Usage Examples

### Natural Language Query
```
Query: "Show me all customers who have placed orders worth more than $1000"

Generated SQL:
SELECT c.*
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
WHERE o.total_amount > 1000
GROUP BY c.customer_id, c.first_name, c.last_name, c.email, c.phone, c.address, c.city, c.state, c.zip_code, c.country, c.created_at, c.updated_at
```

### PL/SQL Generation
```
Description: "Create a procedure that updates customer order totals and logs the changes"

Generates complete PL/SQL procedure with:
- Error handling
- Transaction management
- Logging functionality
```

### Index Suggestions
```
SQL: "SELECT * FROM orders WHERE customer_id = 123 AND order_date > SYSDATE - 30"

Suggests:
1. Composite index on (customer_id, order_date)
2. Index on order_date for date range queries
```

## 🔒 Security Considerations

- **SQL Injection Prevention**: The app uses parameterized queries where applicable
- **API Key Security**: Never commit `.env` file to version control
- **Database Credentials**: Use strong passwords and restrict database user permissions
- **Network Security**: In production, restrict CORS origins and use HTTPS
- **Rate Limiting**: Consider implementing rate limiting for API endpoints

## 🧪 Testing

```bash
# Run tests (when test files are added)
pytest backend/tests/

# Test API endpoints
curl http://localhost:8000/health
curl http://localhost:8000/api/schema/metadata
```

## 🐛 Troubleshooting

### Connection Issues

**Problem**: Cannot connect to Oracle database
- **Solution**: Verify Oracle service is running and credentials are correct
- Check firewall rules for Oracle port (1521/1522)
- For OCI ADB, ensure wallet is configured correctly

**Problem**: `oracledb` module not found
- **Solution**: `pip install oracledb`

**Problem**: Oracle Instant Client errors
- **Solution**: Ensure Instant Client is installed and in PATH/LD_LIBRARY_PATH

### LLM Issues

**Problem**: OpenAI API errors
- **Solution**: Verify API key is correct and has sufficient credits
- Check rate limits and quota

### Frontend Issues

**Problem**: Cannot connect to backend
- **Solution**: Ensure backend is running on port 8000
- Check CORS settings if accessing from different origin

## 📊 Database Schema

See `database/ER_Diagram.md` for entity relationship diagram.

**Tables:**
- `customers`: Customer information
- `products`: Product catalog
- `orders`: Customer orders
- `order_items`: Order line items
- `query_logs`: Application query logs (auto-created)

## 🔮 Future Enhancements

- [ ] Support for multiple database connections
- [ ] Query performance analytics dashboard
- [ ] Saved query templates
- [ ] User authentication and authorization
- [ ] Export query results to Excel/PDF
- [ ] Query optimization recommendations based on actual execution plans
- [ ] Support for other LLM providers (Anthropic, local models)
- [ ] Real-time query monitoring
- [ ] Query result caching

## 📝 License

This project is provided as-is for demonstration and educational purposes.

## 🤝 Contributing

Contributions welcome! Please ensure:
- Code follows PEP 8 style guidelines
- Functions are well-documented
- Error handling is implemented
- Tests are added for new features

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Oracle and OpenAI documentation
3. Check application logs for detailed error messages

## 🎓 Learning Resources

- [Oracle SQL Documentation](https://docs.oracle.com/en/database/)
- [PL/SQL Language Reference](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)

---

**Built with ❤️ using FastAPI, Streamlit, Oracle Database, and OpenAI GPT**

