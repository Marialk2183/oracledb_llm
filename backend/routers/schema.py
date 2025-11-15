"""
Schema introspection endpoints
"""
from fastapi import APIRouter, HTTPException

from backend.database import get_schema_metadata

router = APIRouter()

@router.get("/metadata")
async def get_schema():
    """
    Get database schema metadata
    """
    try:
        schema_info = await get_schema_metadata()
        return schema_info
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

