"""
Service for executing SQL queries and handling results
"""
import time
from typing import Dict, Any, Optional, List
from datetime import datetime

from backend.database import get_db_connection, execute_query, execute_ddl, execute_plsql
from backend.services.llm_service import LLMService
from backend.services.log_service import LogService
from backend.config import settings

class QueryService:
    """Service for handling SQL queries"""
    
    @staticmethod
    async def execute_natural_language_query(
        natural_language_query: str,
        schema_info: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Execute natural language query by converting to SQL and running it
        
        Args:
            natural_language_query: Natural language query
            schema_info: Optional schema information (will fetch if not provided)
            
        Returns:
            Dictionary with results, SQL, explanation, and metadata
        """
        from backend.database import get_schema_metadata
        
        # Get schema if not provided
        if not schema_info:
            schema_info = await get_schema_metadata()
        
        # Generate SQL from natural language
        sql_result = await LLMService.generate_sql(natural_language_query, schema_info)
        sql_query = sql_result['sql']
        
        # Execute SQL query
        start_time = time.time()
        conn = None
        try:
            conn = await get_db_connection()
            results = await execute_query(conn, sql_query)
            execution_time_ms = (time.time() - start_time) * 1000
            
            # Generate explanation
            execution_result = {
                "row_count": len(results),
                "execution_time_ms": execution_time_ms
            }
            explanation = await LLMService.explain_sql(sql_query, execution_result)
            
            # Log the query
            if settings.LOG_QUERIES:
                await LogService.log_query(
                    query_text=sql_query,
                    query_type="SELECT",
                    execution_time_ms=execution_time_ms,
                    rows_returned=len(results),
                    explanation=explanation
                )
            
            return {
                "success": True,
                "sql": sql_query,
                "results": results,
                "row_count": len(results),
                "execution_time_ms": execution_time_ms,
                "explanation": explanation,
                "error": None
            }
        except Exception as e:
            execution_time_ms = (time.time() - start_time) * 1000
            error_msg = str(e)
            
            # Log error
            if settings.LOG_QUERIES:
                await LogService.log_query(
                    query_text=sql_query,
                    query_type="SELECT",
                    execution_time_ms=execution_time_ms,
                    rows_returned=0,
                    explanation=None,
                    error_message=error_msg
                )
            
            # Try to suggest fix
            fix_suggestion = await QueryService._suggest_fix(sql_query, error_msg, schema_info)
            
            return {
                "success": False,
                "sql": sql_query,
                "results": [],
                "row_count": 0,
                "execution_time_ms": execution_time_ms,
                "explanation": None,
                "error": error_msg,
                "fix_suggestion": fix_suggestion
            }
        finally:
            if conn:
                from backend.database import _connection_pool
                import asyncio
                loop = asyncio.get_event_loop()
                await loop.run_in_executor(None, _connection_pool.release, conn)
    
    @staticmethod
    async def execute_raw_sql(sql_query: str) -> Dict[str, Any]:
        """
        Execute raw SQL query directly
        
        Args:
            sql_query: SQL query string
            
        Returns:
            Dictionary with results and metadata
        """
        from backend.database import get_schema_metadata
        
        start_time = time.time()
        conn = None
        try:
            conn = await get_db_connection()
            
            # Determine query type
            query_upper = sql_query.strip().upper()
            if query_upper.startswith(('SELECT', 'WITH')):
                results = await execute_query(conn, sql_query)
                execution_time_ms = (time.time() - start_time) * 1000
                
                explanation = await LLMService.explain_sql(sql_query, {
                    "row_count": len(results),
                    "execution_time_ms": execution_time_ms
                })
                
                # Log the query
                if settings.LOG_QUERIES:
                    await LogService.log_query(
                        query_text=sql_query,
                        query_type="SELECT",
                        execution_time_ms=execution_time_ms,
                        rows_returned=len(results),
                        explanation=explanation
                    )
                
                return {
                    "success": True,
                    "sql": sql_query,
                    "results": results,
                    "row_count": len(results),
                    "execution_time_ms": execution_time_ms,
                    "explanation": explanation,
                    "error": None
                }
            else:
                # DDL or DML
                await execute_ddl(conn, sql_query)
                execution_time_ms = (time.time() - start_time) * 1000
                
                # Log the query
                if settings.LOG_QUERIES:
                    await LogService.log_query(
                        query_text=sql_query,
                        query_type="DDL/DML",
                        execution_time_ms=execution_time_ms,
                        rows_returned=0,
                        explanation=None
                    )
                
                return {
                    "success": True,
                    "sql": sql_query,
                    "results": [],
                    "row_count": 0,
                    "execution_time_ms": execution_time_ms,
                    "explanation": "Query executed successfully.",
                    "error": None
                }
        except Exception as e:
            execution_time_ms = (time.time() - start_time) * 1000
            error_msg = str(e)
            
            # Log error
            if settings.LOG_QUERIES:
                await LogService.log_query(
                    query_text=sql_query,
                    query_type="UNKNOWN",
                    execution_time_ms=execution_time_ms,
                    rows_returned=0,
                    explanation=None,
                    error_message=error_msg
                )
            
            # Get schema for fix suggestion
            schema_info = await get_schema_metadata()
            fix_suggestion = await QueryService._suggest_fix(sql_query, error_msg, schema_info)
            
            return {
                "success": False,
                "sql": sql_query,
                "results": [],
                "row_count": 0,
                "execution_time_ms": execution_time_ms,
                "explanation": None,
                "error": error_msg,
                "fix_suggestion": fix_suggestion
            }
        finally:
            if conn:
                from backend.database import _connection_pool
                import asyncio
                loop = asyncio.get_event_loop()
                await loop.run_in_executor(None, _connection_pool.release, conn)
    
    @staticmethod
    async def get_explain_plan(sql_query: str) -> str:
        """
        Get EXPLAIN PLAN for SQL query
        
        Args:
            sql_query: SQL query to explain
            
        Returns:
            EXPLAIN PLAN output as string
        """
        conn = None
        try:
            conn = await get_db_connection()
            
            # Generate EXPLAIN PLAN
            explain_query = f"EXPLAIN PLAN FOR {sql_query}"
            await execute_ddl(conn, explain_query)
            
            # Fetch plan
            plan_query = """
            SELECT 
                LPAD(' ', 2*(LEVEL-1)) || operation || ' ' || options || ' ' || object_name AS plan_line,
                cost, cardinality, bytes
            FROM plan_table
            START WITH id = 0
            CONNECT BY PRIOR id = parent_id
            ORDER BY id
            """
            
            plan_results = await execute_query(conn, plan_query)
            
            # Format plan
            plan_lines = []
            for row in plan_results:
                plan_line = row.get('PLAN_LINE', '')
                cost = row.get('COST', '')
                card = row.get('CARDINALITY', '')
                bytes_val = row.get('BYTES', '')
                plan_lines.append(f"{plan_line} (Cost={cost}, Cardinality={card}, Bytes={bytes_val})")
            
            return "\n".join(plan_lines) if plan_lines else "No plan available."
        except Exception as e:
            return f"Error generating EXPLAIN PLAN: {str(e)}"
        finally:
            if conn:
                from backend.database import _connection_pool
                import asyncio
                loop = asyncio.get_event_loop()
                await loop.run_in_executor(None, _connection_pool.release, conn)
    
    @staticmethod
    async def _suggest_fix(sql_query: str, error_msg: str, schema_info: Dict[str, Any]) -> str:
        """Suggest fix for SQL error using LLM"""
        try:
            prompt = f"""The following Oracle SQL query failed with an error. Suggest a fix.

SQL Query:
{sql_query}

Error Message:
{error_msg}

Database Schema:
{LLMService._format_schema_for_prompt(schema_info)}

Provide a specific fix suggestion and corrected SQL if possible.
"""
            
            from backend.services.llm_service import _call_llm
            fix_suggestion = await _call_llm(
                messages=[
                    {"role": "system", "content": "You are an expert Oracle SQL developer who fixes SQL errors."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            return fix_suggestion
        except Exception:
            return "Unable to generate fix suggestion. Please review the error message and check your SQL syntax."

