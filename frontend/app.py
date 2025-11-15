"""
Streamlit frontend for AI-Powered Oracle SQL Assistant
"""
import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import json

# Configuration
# Can be overridden by environment variable or Streamlit config
import os
API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8000/api")

# Page configuration
st.set_page_config(
    page_title="AI-Powered Oracle SQL Assistant",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        margin-bottom: 1rem;
    }
    .result-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .error-card {
        background-color: #fee;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #f00;
    }
    .success-card {
        background-color: #efe;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #0f0;
    }
</style>
""", unsafe_allow_html=True)

def check_api_connection():
    """Check if API is accessible"""
    try:
        response = requests.get(f"{API_BASE_URL.replace('/api', '')}/health", timeout=5)
        return response.status_code == 200
    except:
        return False

# Initialize session state
if 'query_history' not in st.session_state:
    st.session_state.query_history = []

# Sidebar
with st.sidebar:
    st.title("🔍 SQL Assistant")
    st.markdown("---")
    
    # API Status
    if check_api_connection():
        st.success("✅ API Connected")
    else:
        st.error("❌ API Not Connected")
        st.info("Make sure the FastAPI backend is running on port 8000")
    
    st.markdown("---")
    
    # Navigation
    page = st.radio(
        "Navigation",
        ["Query Interface", "Query Logs", "Schema Viewer", "PL/SQL Generator"]
    )

# Main content based on selected page
if page == "Query Interface":
    st.markdown('<div class="main-header">🔍 AI-Powered SQL Query Interface</div>', unsafe_allow_html=True)
    
    # Query input
    query_type = st.radio(
        "Query Type",
        ["Natural Language", "SQL Query"],
        horizontal=True
    )
    
    if query_type == "Natural Language":
        st.info("💡 Enter your question in plain English. The AI will convert it to SQL.")
        query_input = st.text_area(
            "Enter your query:",
            height=100,
            placeholder="Example: Show me all customers who have placed orders worth more than $1000"
        )
    else:
        st.info("💡 Enter a direct SQL query to execute.")
        query_input = st.text_area(
            "Enter SQL query:",
            height=150,
            placeholder="SELECT * FROM customers WHERE customer_id = 1"
        )
    
    col1, col2, col3 = st.columns([1, 1, 4])
    execute_button = col1.button("🚀 Execute", type="primary", use_container_width=True)
    explain_button = col2.button("📊 Explain Plan", use_container_width=True)
    
    if execute_button and query_input:
        with st.spinner("Processing your query..."):
            try:
                if query_type == "Natural Language":
                    response = requests.post(
                        f"{API_BASE_URL}/sql/natural-language",
                        json={"query": query_input},
                        timeout=60
                    )
                else:
                    response = requests.post(
                        f"{API_BASE_URL}/sql/execute",
                        json={"sql": query_input},
                        timeout=60
                    )
                
                if response.status_code == 200:
                    result = response.json()
                    
                    if result.get("success"):
                        # Success
                        st.markdown('<div class="success-card">✅ Query executed successfully!</div>', unsafe_allow_html=True)
                        
                        # Metrics
                        col1, col2, col3 = st.columns(3)
                        col1.metric("Rows Returned", result.get("row_count", 0))
                        col2.metric("Execution Time", f"{result.get('execution_time_ms', 0):.2f} ms")
                        col3.metric("Status", "✅ Success")
                        
                        # Results table
                        if result.get("results"):
                            st.subheader("📊 Results")
                            df = pd.DataFrame(result["results"])
                            st.dataframe(df, use_container_width=True, height=400)
                            
                            # Download button
                            csv = df.to_csv(index=False)
                            st.download_button(
                                label="📥 Download CSV",
                                data=csv,
                                file_name=f"query_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                                mime="text/csv"
                            )
                        
                        # Explanation
                        if result.get("explanation"):
                            with st.expander("📖 Query Explanation", expanded=True):
                                st.markdown(result["explanation"])
                        
                        # Generated SQL (for natural language queries)
                        if result.get("sql") and query_type == "Natural Language":
                            with st.expander("🔧 Generated SQL", expanded=False):
                                st.code(result["sql"], language="sql")
                        
                        # Store in history
                        st.session_state.query_history.append({
                            "query": query_input,
                            "type": query_type,
                            "sql": result.get("sql"),
                            "success": True,
                            "rows": result.get("row_count", 0),
                            "time": datetime.now().isoformat()
                        })
                    else:
                        # Error
                        st.markdown('<div class="error-card">❌ Query execution failed</div>', unsafe_allow_html=True)
                        st.error(f"**Error:** {result.get('error', 'Unknown error')}")
                        
                        # Fix suggestion
                        if result.get("fix_suggestion"):
                            with st.expander("💡 Fix Suggestion", expanded=True):
                                st.markdown(result["fix_suggestion"])
                        
                        # Show attempted SQL
                        if result.get("sql"):
                            with st.expander("🔧 Attempted SQL", expanded=False):
                                st.code(result["sql"], language="sql")
                
                else:
                    st.error(f"API Error: {response.status_code} - {response.text}")
            
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error: {str(e)}")
                st.info("Make sure the FastAPI backend is running.")
            except Exception as e:
                st.error(f"Unexpected error: {str(e)}")
    
    elif explain_button and query_input:
        with st.spinner("Generating EXPLAIN PLAN..."):
            try:
                sql_to_explain = query_input
                
                # If natural language, first convert to SQL
                if query_type == "Natural Language":
                    nl_response = requests.post(
                        f"{API_BASE_URL}/sql/natural-language",
                        json={"query": query_input},
                        timeout=60
                    )
                    if nl_response.status_code == 200:
                        nl_result = nl_response.json()
                        sql_to_explain = nl_result.get("sql", query_input)
                
                # Get explain plan
                response = requests.post(
                    f"{API_BASE_URL}/sql/explain-plan",
                    json={"sql": sql_to_explain},
                    timeout=30
                )
                
                if response.status_code == 200:
                    result = response.json()
                    st.subheader("📊 EXPLAIN PLAN")
                    st.code(result.get("plan", "No plan available"), language="plaintext")
                else:
                    st.error(f"Error: {response.text}")
            
            except Exception as e:
                st.error(f"Error generating EXPLAIN PLAN: {str(e)}")

elif page == "Query Logs":
    st.markdown('<div class="main-header">📋 Query Logs & History</div>', unsafe_allow_html=True)
    
    limit = st.slider("Number of logs to display", 10, 100, 50)
    refresh_button = st.button("🔄 Refresh Logs")
    
    if refresh_button or True:  # Always load on page visit
        with st.spinner("Loading query logs..."):
            try:
                response = requests.get(f"{API_BASE_URL}/logs/?limit={limit}", timeout=10)
                
                if response.status_code == 200:
                    result = response.json()
                    logs = result.get("logs", [])
                    
                    if logs:
                        # Convert to DataFrame
                        df = pd.DataFrame(logs)
                        
                        # Format datetime
                        if 'CREATED_AT' in df.columns:
                            df['CREATED_AT'] = pd.to_datetime(df['CREATED_AT'])
                        
                        # Display table
                        st.dataframe(df, use_container_width=True, height=600)
                        
                        # Statistics
                        st.subheader("📊 Statistics")
                        col1, col2, col3, col4 = st.columns(4)
                        col1.metric("Total Logs", len(logs))
                        col2.metric("Successful Queries", len([l for l in logs if not l.get('ERROR_MESSAGE')]))
                        col3.metric("Failed Queries", len([l for l in logs if l.get('ERROR_MESSAGE')]))
                        if logs:
                            avg_time = sum([l.get('EXECUTION_TIME_MS', 0) for l in logs]) / len(logs)
                            col4.metric("Avg Execution Time", f"{avg_time:.2f} ms")
                    else:
                        st.info("No query logs found.")
                
                else:
                    st.error(f"Error loading logs: {response.status_code}")
            
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error: {str(e)}")
            except Exception as e:
                st.error(f"Error: {str(e)}")

elif page == "Schema Viewer":
    st.markdown('<div class="main-header">🗄️ Database Schema Viewer</div>', unsafe_allow_html=True)
    
    refresh_button = st.button("🔄 Refresh Schema")
    
    if refresh_button or True:  # Always load on page visit
        with st.spinner("Loading schema metadata..."):
            try:
                response = requests.get(f"{API_BASE_URL}/schema/metadata", timeout=10)
                
                if response.status_code == 200:
                    schema_info = response.json()
                    
                    # Tables list
                    tables = schema_info.get("tables", [])
                    st.subheader(f"📊 Tables ({len(tables)})")
                    
                    if tables:
                        selected_table = st.selectbox("Select a table to view details:", [""] + tables)
                        
                        if selected_table:
                            table_info = schema_info.get("schema", {}).get(selected_table, {})
                            
                            # Columns
                            st.markdown("### Columns")
                            columns_df = pd.DataFrame(table_info.get("columns", []))
                            if not columns_df.empty:
                                st.dataframe(columns_df, use_container_width=True)
                            
                            # Primary Keys
                            pk = table_info.get("primary_keys", [])
                            if pk:
                                st.markdown("### 🔑 Primary Keys")
                                st.write(", ".join(pk))
                            
                            # Foreign Keys
                            fk = table_info.get("foreign_keys", [])
                            if fk:
                                st.markdown("### 🔗 Foreign Keys")
                                fk_df = pd.DataFrame(fk)
                                st.dataframe(fk_df, use_container_width=True)
                            
                            # Row count
                            num_rows = table_info.get("num_rows", 0)
                            st.metric("Total Rows", num_rows)
                    else:
                        st.info("No tables found in the database.")
                
                else:
                    st.error(f"Error loading schema: {response.status_code}")
            
            except requests.exceptions.RequestException as e:
                st.error(f"Connection error: {str(e)}")
            except Exception as e:
                st.error(f"Error: {str(e)}")

elif page == "PL/SQL Generator":
    st.markdown('<div class="main-header">⚙️ PL/SQL Code Generator</div>', unsafe_allow_html=True)
    
    st.info("💡 Describe what you want your PL/SQL code to do, and the AI will generate it for you.")
    
    plsql_type = st.selectbox(
        "PL/SQL Type:",
        ["procedure", "function", "trigger"]
    )
    
    description = st.text_area(
        "Description:",
        height=150,
        placeholder="Example: Create a procedure that updates customer order totals and logs the changes"
    )
    
    if st.button("🚀 Generate PL/SQL", type="primary"):
        if description:
            with st.spinner("Generating PL/SQL code..."):
                try:
                    response = requests.post(
                        f"{API_BASE_URL}/plsql/generate",
                        json={
                            "description": description,
                            "plsql_type": plsql_type
                        },
                        timeout=60
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        
                        st.success("✅ PL/SQL code generated successfully!")
                        
                        # Generated code
                        st.subheader(f"📝 Generated {plsql_type.upper()}")
                        st.code(result.get("code", ""), language="sql")
                        
                        # Download button
                        code = result.get("code", "")
                        st.download_button(
                            label="📥 Download PL/SQL",
                            data=code,
                            file_name=f"{plsql_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.sql",
                            mime="text/plain"
                        )
                        
                        # Explanation
                        if result.get("explanation"):
                            with st.expander("📖 Explanation", expanded=True):
                                st.markdown(result["explanation"])
                    else:
                        st.error(f"Error: {response.status_code} - {response.text}")
                
                except requests.exceptions.RequestException as e:
                    st.error(f"Connection error: {str(e)}")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.warning("Please enter a description.")

