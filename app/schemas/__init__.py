from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime

# Crop Advisory Schemas
class CropAdvisoryRequest(BaseModel):
    crop_name: str = Field(..., min_length=1, max_length=100)
    soil_type: str = Field(..., min_length=1, max_length=50)
    location: str = Field(..., min_length=1, max_length=100)
    season: str = Field(..., min_length=1, max_length=50)

class CropAdvisoryResponse(BaseModel):
    id: int
    crop_name: str
    soil_type: str
    location: str
    season: str
    recommendation: str
    created_at: datetime

    class Config:
        from_attributes = True

# Disease Detection Schemas
class DiseaseDetectionResponse(BaseModel):
    id: int
    image_path: str
    disease_name: str
    confidence: float
    treatment: str
    prevention: str
    created_at: datetime

    class Config:
        from_attributes = True

# Weather Schemas
class WeatherResponse(BaseModel):
    id: int
    location: str
    temperature: float
    humidity: float
    rainfall: float
    description: str
    created_at: datetime

    class Config:
        from_attributes = True

# Crop Schema
class Crop(BaseModel):
    id: int
    name: str
    scientific_name: str
    description: str
    suitable_soil: List[str]
    suitable_season: List[str]
    growth_duration: str
    water_requirement: str

# Recommendation Schema
class RecommendationRequest(BaseModel):
    crop_name: str
    soil_type: str
    location: str

class RecommendationResponse(BaseModel):
    crop_name: str
    fertilizer: str
    irrigation: str
    pest_control: str
    best_practices: List[str]

# Health Check Schema
class HealthResponse(BaseModel):
    status: str
    message: str
    timestamp: datetime
