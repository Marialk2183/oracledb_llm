"""
Simple script to test Oracle database connection
Run this to verify your database setup before starting the application
"""
import os
import sys
from dotenv import load_dotenv

load_dotenv()

try:
    import oracledb
    print("✅ oracledb module imported successfully")
except ImportError:
    print("❌ oracledb module not found. Run: pip install oracledb")
    sys.exit(1)

# Get connection parameters
host = os.getenv("ORACLE_HOST", "localhost")
port = os.getenv("ORACLE_PORT", "1521")
service = os.getenv("ORACLE_SERVICE", "XE")
user = os.getenv("ORACLE_USER", "SYSTEM")
password = os.getenv("ORACLE_PASSWORD", "")

if not password:
    print("❌ ORACLE_PASSWORD not set in .env file")
    sys.exit(1)

print(f"\nAttempting to connect to Oracle database...")
print(f"Host: {host}")
print(f"Port: {port}")
print(f"Service: {service}")
print(f"User: {user}")

try:
    # Use thin mode (no Instant Client needed)
    # This allows connection without installing Oracle Instant Client
    try:
        oracledb.init_oracle_client(lib_dir=None)  # None = use thin mode
        print("✅ Using thin mode (no Instant Client required)")
    except Exception:
        # Thin mode works without explicit init
        print("ℹ️  Using thin mode connection (default)")

    # Connect to database
    dsn = f"{host}:{port}/{service}"
    conn = oracledb.connect(
        user=user,
        password=password,
        dsn=dsn
    )
    print("✅ Database connection successful!")
    
    # Test query
    cursor = conn.cursor()
    cursor.execute("SELECT banner FROM v$version WHERE rownum = 1")
    version = cursor.fetchone()[0]
    print(f"✅ Oracle version: {version}")
    
    # Check for tables
    cursor.execute("SELECT COUNT(*) FROM user_tables")
    table_count = cursor.fetchone()[0]
    print(f"✅ Found {table_count} user tables")
    
    # List tables
    if table_count > 0:
        cursor.execute("SELECT table_name FROM user_tables ORDER BY table_name")
        tables = cursor.fetchall()
        print("\nTables:")
        for table in tables:
            print(f"  - {table[0]}")
    
    cursor.close()
    conn.close()
    print("\n✅ All tests passed! Database connection is working correctly.")
    
except oracledb.Error as e:
    error, = e.args
    print(f"\n❌ Database connection failed!")
    print(f"Error code: {error.code}")
    print(f"Error message: {error.message}")
    
    print("\nTroubleshooting tips:")
    if error.code == 12154:
        print("  - Check DSN format: host:port/service")
        print("  - Verify ORACLE_HOST, ORACLE_PORT, ORACLE_SERVICE in .env")
    elif error.code == 12541:
        print("  - Oracle database service might not be running")
        print("  - Check firewall settings for Oracle port")
    elif error.code == 1017:
        print("  - Invalid username or password")
        print("  - Verify ORACLE_USER and ORACLE_PASSWORD in .env")
    elif error.code == 1047:
        print("  - Oracle Instant Client not found")
        print("  - Install Oracle Instant Client and add to PATH")
    else:
        print(f"  - Review Oracle error documentation for code {error.code}")
    
    sys.exit(1)
except Exception as e:
    print(f"\n❌ Unexpected error: {str(e)}")
    sys.exit(1)

