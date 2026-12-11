from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from datetime import datetime
from ..database import Base

class CropAdvisory(Base):
    __tablename__ = "crop_advisories"
    
    id = Column(Integer, primary_key=True, index=True)
    crop_name = Column(String, index=True)
    soil_type = Column(String)
    location = Column(String)
    season = Column(String)
    recommendation = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class DiseaseDetection(Base):
    __tablename__ = "disease_detections"
    
    id = Column(Integer, primary_key=True, index=True)
    image_path = Column(String)
    disease_name = Column(String)
    confidence = Column(Float)
    treatment = Column(Text)
    prevention = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class WeatherData(Base):
    __tablename__ = "weather_data"
    
    id = Column(Integer, primary_key=True, index=True)
    location = Column(String, index=True)
    temperature = Column(Float)
    humidity = Column(Float)
    rainfall = Column(Float)
    description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
