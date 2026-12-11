from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from ..database import get_db
from ..schemas import CropAdvisoryRequest, CropAdvisoryResponse, Crop
from ..models import CropAdvisory
from ..services.crop_service import CropService

router = APIRouter()

@router.get("/crops", response_model=List[Crop])
async def get_crops():
    """Get list of all available crops"""
    crops = CropService.get_all_crops()
    return crops

@router.post("/crop-advisory", response_model=CropAdvisoryResponse)
async def create_crop_advisory(
    request: CropAdvisoryRequest,
    db: Session = Depends(get_db)
):
    """Create crop advisory based on input parameters"""
    try:
        # Generate advisory
        recommendation = CropService.get_crop_advisory(
            request.crop_name,
            request.soil_type,
            request.location,
            request.season
        )
        
        # Save to database
        db_advisory = CropAdvisory(
            crop_name=request.crop_name,
            soil_type=request.soil_type,
            location=request.location,
            season=request.season,
            recommendation=recommendation,
            created_at=datetime.utcnow()
        )
        
        db.add(db_advisory)
        db.commit()
        db.refresh(db_advisory)
        
        return db_advisory
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error creating advisory: {str(e)}")
