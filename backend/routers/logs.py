"""
Query logs endpoints
"""
from fastapi import APIRouter, HTTPException
from typing import Optional

from backend.services.log_service import LogService

router = APIRouter()

@router.get("/")
async def get_logs(limit: int = 50):
    """
    Get query logs
    """
    try:
        logs = await LogService.get_logs(limit)
        return {"logs": logs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

