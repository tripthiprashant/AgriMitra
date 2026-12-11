from fastapi import APIRouter
from datetime import datetime
from ..schemas import HealthResponse

router = APIRouter()

@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "message": "AgriMitra API is running successfully",
        "timestamp": datetime.utcnow()
    }
