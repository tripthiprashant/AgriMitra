from fastapi import APIRouter, Depends, Query, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime

from ..database import get_db
from ..schemas import WeatherResponse
from ..models import WeatherData
from ..services.weather_service import WeatherService

router = APIRouter()

@router.get("/weather")
async def get_weather(
    location: str = Query(..., min_length=1, max_length=100),
    db: Session = Depends(get_db)
):
    """
    Get weather information for a location
    Note: This is a demo implementation. In production, this would integrate with a weather API.
    """
    try:
        # Get weather data (demo)
        weather_data = WeatherService.get_weather(location)
        
        # Save to database
        db_weather = WeatherData(
            location=weather_data["location"],
            temperature=weather_data["temperature"],
            humidity=weather_data["humidity"],
            rainfall=weather_data["rainfall"],
            description=weather_data["description"],
            created_at=datetime.utcnow()
        )
        
        db.add(db_weather)
        db.commit()
        db.refresh(db_weather)
        
        # Return enhanced response with advice
        return {
            **weather_data,
            "id": db_weather.id,
            "created_at": db_weather.created_at
        }
    
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=f"Error fetching weather: {str(e)}")
