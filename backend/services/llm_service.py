"""
LLM service for SQL generation, explanation, and PL/SQL generation using Groq or OpenAI
"""
import json
from typing import Dict, Any, Optional
from backend.config import settings

# Initialize LLM clients based on configuration
groq_client = None
openai_client = None

try:
    if settings.GROQ_API_KEY:
        from groq import AsyncGroq
        groq_client = AsyncGroq(api_key=settings.GROQ_API_KEY)
except ImportError:
    pass

try:
    if settings.OPENAI_API_KEY:
        from openai import AsyncOpenAI
        openai_client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
except ImportError:
    pass

def _get_client():
    """Get the appropriate LLM client (Groq preferred)"""
    if groq_client:
        return groq_client, "groq", settings.GROQ_MODEL
    elif openai_client:
        return openai_client, "openai", settings.OPENAI_MODEL
    return None, None, None

async def _call_llm(messages: list, temperature: float = 0.3, max_tokens: int = 500) -> str:
    """Call LLM with messages and return response"""
    client, provider, model = _get_client()
    
    if not client:
        raise Exception("No LLM provider configured. Please set GROQ_API_KEY or OPENAI_API_KEY in .env file.")
    
    try:
        if provider == "groq":
            response = await client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
        else:  # openai
            response = await client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens
            )
        
        return response.choices[0].message.content.strip()
    except Exception as e:
        raise Exception(f"Failed to call LLM ({provider}): {str(e)}")

class LLMService:
    """Service for interacting with LLM (Groq or OpenAI)"""
    
    @staticmethod
    def _filter_relevant_schema(schema_info: Dict[str, Any], query: str) -> Dict[str, Any]:
        """Filter schema to only include tables/columns mentioned in query"""
        query_lower = query.lower()
        filtered = {'schema': {}}
        
        if 'schema' not in schema_info:
            return schema_info
        
        # Simple keyword matching - include tables that might be relevant
        for table_name, table_info in schema_info['schema'].items():
            table_lower = table_name.lower()
            # Include if table name appears in query or common keywords match
            if (table_lower in query_lower or 
                any(col['COLUMN_NAME'].lower() in query_lower for col in table_info.get('columns', [])[:5])):
                filtered['schema'][table_name] = table_info
            # Always include if we have few tables
            elif len(schema_info['schema']) <= 5:
                filtered['schema'][table_name] = table_info
        
        # If no matches, return all (but truncated)
        if not filtered['schema']:
            filtered = schema_info
            
        return filtered
    
    @staticmethod
    async def generate_sql(natural_language_query: str, schema_info: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate SQL query from natural language
        
        Args:
            natural_language_query: Natural language query
            schema_info: Database schema information
            
        Returns:
            Dictionary with generated SQL and explanation
        """
        # Filter schema to reduce tokens
        filtered_schema = LLMService._filter_relevant_schema(schema_info, natural_language_query)
        schema_prompt = LLMService._format_schema_for_prompt(filtered_schema)
        
        prompt = f"""Convert to Oracle SQL. Schema: {schema_prompt[:500]} Query: {natural_language_query}. Return ONLY SQL, no markdown."""
        
        try:
            _, provider, model = _get_client()
            sql_query = await _call_llm(
                messages=[
                    {"role": "system", "content": "You are an expert Oracle SQL developer. Generate only SQL queries, no explanations."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            
            # Remove markdown code blocks if present
            if sql_query.startswith("```sql"):
                sql_query = sql_query[6:]
            if sql_query.startswith("```"):
                sql_query = sql_query[3:]
            if sql_query.endswith("```"):
                sql_query = sql_query[:-3]
            sql_query = sql_query.strip()
            
            return {
                "sql": sql_query,
                "model": model,
                "provider": provider
            }
        except Exception as e:
            raise Exception(f"Failed to generate SQL: {str(e)}")
    
    @staticmethod
    async def explain_sql(sql_query: str, execution_result: Optional[Dict] = None) -> str:
        """
        Explain SQL query in plain English
        
        Args:
            sql_query: SQL query to explain
            execution_result: Optional execution result information
            
        Returns:
            Plain English explanation
        """
        result_info = ""
        if execution_result:
            result_info = f"\n\nExecution Results:\n- Rows returned: {execution_result.get('row_count', 0)}\n- Execution time: {execution_result.get('execution_time_ms', 0)} ms"
        
        prompt = f"""Explain this Oracle SQL query in plain English: {sql_query[:200]}{result_info}"""
        
        try:
            explanation = await _call_llm(
                messages=[
                    {"role": "system", "content": "You are a database expert who explains SQL queries in simple, clear language."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=500
            )
            return explanation
        except Exception as e:
            raise Exception(f"Failed to explain SQL: {str(e)}")
    
    @staticmethod
    async def suggest_indexes(sql_query: str, schema_info: Dict[str, Any], execution_plan: Optional[str] = None) -> str:
        """
        Suggest indexes for performance improvement
        
        Args:
            sql_query: SQL query to analyze
            schema_info: Database schema information
            execution_plan: Optional EXPLAIN PLAN output
            
        Returns:
            Index suggestions
        """
        schema_prompt = LLMService._format_schema_for_prompt(schema_info)
        plan_info = f"\n\nEXPLAIN PLAN:\n{execution_plan}" if execution_plan else ""
        
        prompt = f"""Suggest indexes for Oracle SQL: {sql_query[:200]}. Schema: {schema_prompt[:300]}{plan_info[:200] if plan_info else ''}. Format as numbered list with CREATE INDEX statements."""
        
        try:
            suggestions = await _call_llm(
                messages=[
                    {"role": "system", "content": "You are an Oracle database performance tuning expert."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.4,
                max_tokens=800
            )
            return suggestions
        except Exception as e:
            raise Exception(f"Failed to suggest indexes: {str(e)}")
    
    @staticmethod
    async def generate_plsql(description: str, schema_info: Dict[str, Any], plsql_type: str = "procedure") -> Dict[str, Any]:
        """
        Generate PL/SQL code based on description
        
        Args:
            description: Natural language description of what PL/SQL should do
            schema_info: Database schema information
            plsql_type: Type of PL/SQL (procedure, function, trigger)
            
        Returns:
            Dictionary with generated PL/SQL code and explanation
        """
        schema_prompt = LLMService._format_schema_for_prompt(schema_info)
        
        prompt = f"""Generate Oracle {plsql_type}. Schema: {schema_prompt[:400]}. Description: {description}. Return ONLY PL/SQL code with error handling."""
        
        try:
            _, provider, model = _get_client()
            plsql_code = await _call_llm(
                messages=[
                    {"role": "system", "content": f"You are an expert PL/SQL developer. Generate only {plsql_type} code."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=1500
            )
            
            # Remove markdown code blocks if present
            if "```sql" in plsql_code or "```plsql" in plsql_code:
                lines = plsql_code.split('\n')
                plsql_code = '\n'.join([line for line in lines if not line.strip().startswith('```')])
            plsql_code = plsql_code.strip()
            
            # Generate explanation
            explanation = await LLMService._explain_plsql(plsql_code)
            
            return {
                "code": plsql_code,
                "type": plsql_type,
                "explanation": explanation,
                "model": model,
                "provider": provider
            }
        except Exception as e:
            raise Exception(f"Failed to generate PL/SQL: {str(e)}")
    
    @staticmethod
    async def _explain_plsql(plsql_code: str) -> str:
        """Explain generated PL/SQL code"""
        prompt = f"""Explain the following PL/SQL code in plain English:

{plsql_code}

Provide a clear explanation of what this code does, its purpose, and how it works.
"""
        
        try:
            explanation = await _call_llm(
                messages=[
                    {"role": "system", "content": "You are a PL/SQL expert who explains code clearly."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.5,
                max_tokens=400
            )
            return explanation
        except Exception:
            return "Explanation not available."
    
    @staticmethod
    def _format_schema_for_prompt(schema_info: Dict[str, Any]) -> str:
        """Format schema information for LLM prompt (concise to reduce token usage)"""
        if not schema_info or 'schema' not in schema_info:
            return "No schema information available."
        
        # More concise format to reduce tokens
        schema_text = "Tables:\n"
        for table_name, table_info in schema_info['schema'].items():
            # Only include essential columns (limit to 10 most important)
            columns = table_info.get('columns', [])[:10]
            col_list = ", ".join([col['COLUMN_NAME'] for col in columns])
            
            schema_text += f"{table_name}({col_list})"
            
            # Add primary key info if exists
            if table_info.get('primary_keys'):
                schema_text += f" [PK: {', '.join(table_info['primary_keys'])}]"
            
            # Add foreign keys (concise format)
            if table_info.get('foreign_keys'):
                fk_list = [f"{fk['COLUMN_NAME']}->{fk['FOREIGN_TABLE_NAME']}" 
                          for fk in table_info['foreign_keys'][:3]]  # Limit to 3 FKs
                if fk_list:
                    schema_text += f" [FK: {', '.join(fk_list)}]"
            
            schema_text += "\n"
        
        return schema_text
