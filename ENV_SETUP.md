# Environment Variables Setup

Since `.env.example` may be in `.gitignore`, create your `.env` file manually with the following template:

```env
# Oracle Database Configuration
ORACLE_HOST=localhost
ORACLE_PORT=1521
ORACLE_SERVICE=XE
ORACLE_USER=SYSTEM
ORACLE_PASSWORD=your_password_here

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4

# Application Settings
MAX_QUERY_LENGTH=1000
LOG_QUERIES=true
```

## For OCI Autonomous Database:

```env
ORACLE_HOST=your_adb_host.adb.region.oraclecloud.com
ORACLE_PORT=1522
ORACLE_SERVICE=your_adb_service_name_high.oraclecloud.internal
ORACLE_USER=ADMIN
ORACLE_PASSWORD=your_admin_password

# OpenAI Configuration
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4

# Application Settings
MAX_QUERY_LENGTH=1000
LOG_QUERIES=true
```

Save this content to a file named `.env` in the project root directory.

