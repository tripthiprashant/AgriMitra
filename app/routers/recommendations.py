from fastapi import APIRouter, Query

from ..schemas import RecommendationRequest, RecommendationResponse
from ..services.recommendation_service import RecommendationService

router = APIRouter()

@router.get("/recommendations")
async def get_recommendations(
    crop_name: str = Query(..., min_length=1, max_length=100),
    soil_type: str = Query(..., min_length=1, max_length=50),
    location: str = Query(..., min_length=1, max_length=100)
):
    """Get farming recommendations for a specific crop and conditions"""
    recommendations = RecommendationService.get_recommendations(
        crop_name=crop_name,
        soil_type=soil_type,
        location=location
    )
    
    return recommendations
