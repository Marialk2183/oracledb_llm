"""
Index and performance suggestions endpoints
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from backend.services.llm_service import LLMService
from backend.services.query_service import QueryService
from backend.database import get_schema_metadata

router = APIRouter()

class SuggestionRequest(BaseModel):
    sql: str

@router.post("/indexes")
async def suggest_indexes(request: SuggestionRequest):
    """
    Suggest indexes for SQL query
    """
    try:
        schema_info = await get_schema_metadata()
        
        # Get EXPLAIN PLAN if possible
        execution_plan = None
        try:
            execution_plan = await QueryService.get_explain_plan(request.sql)
        except Exception:
            pass
        
        suggestions = await LLMService.suggest_indexes(
            request.sql,
            schema_info,
            execution_plan
        )
        return {"suggestions": suggestions, "execution_plan": execution_plan}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

