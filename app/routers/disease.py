from fastapi import APIRouter, File, UploadFile, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
import os
import shutil
from pathlib import Path

from ..database import get_db
from ..schemas import DiseaseDetectionResponse
from ..models import DiseaseDetection
from ..services.disease_service import DiseaseService

router = APIRouter()

# Upload directory
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

@router.post("/disease-detection", response_model=DiseaseDetectionResponse)
async def detect_disease(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """
    Detect disease from uploaded crop leaf image
    Note: This is a demo implementation. In production, this would use a trained ML model.
    """
    try:
        # Validate file type
        if not file.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="File must be an image")
        
        # Generate unique filename
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        file_extension = Path(file.filename).suffix
        filename = f"disease_{timestamp}{file_extension}"
        file_path = UPLOAD_DIR / filename
        
        # Save uploaded file
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Detect disease (demo implementation)
        detection_result = DiseaseService.detect_disease(str(file_path))
        
        # Save to database
        db_detection = DiseaseDetection(
            image_path=str(file_path),
            disease_name=detection_result["disease_name"],
            confidence=detection_result["confidence"],
            treatment=detection_result["treatment"],
            prevention=detection_result["prevention"],
            created_at=datetime.utcnow()
        )
        
        db.add(db_detection)
        db.commit()
        db.refresh(db_detection)
        
        return db_detection
    
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error processing image: {str(e)}")
