"""
Script to set up the database schema and seed data
Run this after configuring your .env file
"""
import os
import sys
from dotenv import load_dotenv

load_dotenv()

try:
    import oracledb
except ImportError:
    print("❌ oracledb not installed. Run: pip install oracledb")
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

def read_sql_file(filename):
    """Read SQL file and split into statements"""
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            content = f.read()
        # Split by semicolon, but keep PL/SQL blocks together
        statements = []
        current_statement = ""
        in_plsql_block = False
        
        for line in content.split('\n'):
            stripped = line.strip()
            # Check for PL/SQL block markers
            if '/CREATE' in stripped.upper() or '/BEGIN' in stripped.upper():
                in_plsql_block = True
            if stripped == '/' or (stripped.startswith('/') and in_plsql_block):
                in_plsql_block = False
                if current_statement.strip():
                    statements.append(current_statement.strip())
                current_statement = ""
                continue
            
            current_statement += line + '\n'
            
            # Regular SQL statement end
            if not in_plsql_block and stripped.endswith(';'):
                if current_statement.strip():
                    statements.append(current_statement.strip())
                current_statement = ""
        
        # Add remaining statement
        if current_statement.strip():
            statements.append(current_statement.strip())
        
        return statements
    except FileNotFoundError:
        print(f"❌ File not found: {filename}")
        return []

def execute_statements(conn, statements, description):
    """Execute SQL statements"""
    cursor = conn.cursor()
    success_count = 0
    error_count = 0
    
    print(f"\n📝 {description}...")
    
    for i, statement in enumerate(statements, 1):
        if not statement or statement.strip().startswith('--'):
            continue
        
        try:
            # Remove trailing semicolons for DDL
            stmt = statement.rstrip(';').strip()
            if stmt:
                cursor.execute(stmt)
                success_count += 1
        except Exception as e:
            error_count += 1
            # Only show first few errors to avoid spam
            if error_count <= 3:
                print(f"  ⚠️  Statement {i} error (may be expected): {str(e)[:100]}")
    
    conn.commit()
    cursor.close()
    
    print(f"  ✅ Executed {success_count} statements successfully")
    if error_count > 0:
        print(f"  ⚠️  {error_count} statements had errors (may be expected for existing objects)")

def main():
    print("🚀 Setting up Oracle database...")
    print(f"Connecting to {host}:{port}/{service} as {user}")
    
    try:
        # Initialize Oracle client
        try:
            oracledb.init_oracle_client()
        except Exception:
            pass  # Already initialized or using thin mode
        
        # Connect
        dsn = f"{host}:{port}/{service}"
        conn = oracledb.connect(
            user=user,
            password=password,
            dsn=dsn
        )
        print("✅ Connected to database\n")
        
        # Execute schema script
        schema_file = "database/schema.sql"
        if os.path.exists(schema_file):
            statements = read_sql_file(schema_file)
            execute_statements(conn, statements, "Creating database schema")
        else:
            print(f"⚠️  Schema file not found: {schema_file}")
        
        # Execute seed data script
        seed_file = "database/seed_data.sql"
        if os.path.exists(seed_file):
            statements = read_sql_file(seed_file)
            execute_statements(conn, statements, "Inserting seed data")
        else:
            print(f"⚠️  Seed data file not found: {seed_file}")
        
        # Verify tables
        print("\n📊 Verifying tables...")
        cursor = conn.cursor()
        cursor.execute("SELECT table_name FROM user_tables ORDER BY table_name")
        tables = cursor.fetchall()
        
        expected_tables = ['CUSTOMERS', 'PRODUCTS', 'ORDERS', 'ORDER_ITEMS']
        found_tables = [t[0] for t in tables]
        
        print(f"  Found {len(found_tables)} tables:")
        for table in found_tables:
            marker = "✅" if table in expected_tables else "ℹ️ "
            print(f"  {marker} {table}")
        
        # Count rows
        print("\n📈 Row counts:")
        for table in ['CUSTOMERS', 'PRODUCTS', 'ORDERS', 'ORDER_ITEMS']:
            try:
                cursor.execute(f"SELECT COUNT(*) FROM {table}")
                count = cursor.fetchone()[0]
                print(f"  {table}: {count} rows")
            except Exception as e:
                print(f"  {table}: Error - {str(e)[:50]}")
        
        cursor.close()
        conn.close()
        
        print("\n✅ Database setup complete!")
        print("\nNext steps:")
        print("1. Start backend: python -m uvicorn backend.main:app --reload")
        print("2. Start frontend: streamlit run frontend/app.py")
        
    except oracledb.Error as e:
        error, = e.args
        print(f"\n❌ Database error!")
        print(f"Error code: {error.code}")
        print(f"Error message: {error.message}")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()

