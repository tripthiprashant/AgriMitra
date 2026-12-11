from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
from pathlib import Path

from .database import engine, Base
from .routers import health, crops, disease, weather, recommendations

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI app
app = FastAPI(
    title="AgriMitra API",
    description="Smart Crop Advisory System - Backend API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create uploads directory if it doesn't exist
UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

# Mount static files for uploaded images
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Include routers
app.include_router(health.router, prefix="/api", tags=["Health"])
app.include_router(crops.router, prefix="/api", tags=["Crops"])
app.include_router(disease.router, prefix="/api", tags=["Disease Detection"])
app.include_router(weather.router, prefix="/api", tags=["Weather"])
app.include_router(recommendations.router, prefix="/api", tags=["Recommendations"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to AgriMitra API",
        "version": "1.0.0",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
