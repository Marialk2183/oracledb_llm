"""
SQL query endpoints
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from backend.services.query_service import QueryService
from backend.database import get_schema_metadata

router = APIRouter()

class NaturalLanguageQuery(BaseModel):
    query: str

class SQLQuery(BaseModel):
    sql: str

@router.post("/natural-language")
async def execute_natural_language_query(request: NaturalLanguageQuery):
    """
    Execute natural language query
    """
    try:
        schema_info = await get_schema_metadata()
        result = await QueryService.execute_natural_language_query(
            request.query,
            schema_info
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/execute")
async def execute_sql_query(request: SQLQuery):
    """
    Execute raw SQL query
    """
    try:
        result = await QueryService.execute_raw_sql(request.sql)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/explain-plan")
async def get_explain_plan(request: SQLQuery):
    """
    Get EXPLAIN PLAN for SQL query
    """
    try:
        plan = await QueryService.get_explain_plan(request.sql)
        return {"plan": plan}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

