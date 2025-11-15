"""
PL/SQL generation endpoints
"""
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from backend.services.llm_service import LLMService
from backend.database import get_schema_metadata

router = APIRouter()

class PLSQLRequest(BaseModel):
    description: str
    plsql_type: str = "procedure"  # procedure, function, trigger

@router.post("/generate")
async def generate_plsql(request: PLSQLRequest):
    """
    Generate PL/SQL code from description
    """
    try:
        schema_info = await get_schema_metadata()
        result = await LLMService.generate_plsql(
            request.description,
            schema_info,
            request.plsql_type
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

