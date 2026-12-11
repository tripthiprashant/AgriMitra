import random
from typing import Dict

class DiseaseService:
    """Service for disease detection (Demo Implementation)"""
    
    # Demo disease database
    DISEASES = [
        {
            "name": "Early Blight",
            "confidence": 0.87,
            "treatment": "Apply fungicides like Mancozeb or Chlorothalonil. Remove infected leaves and destroy them. Improve air circulation around plants.",
            "prevention": "Use disease-resistant varieties. Practice crop rotation. Avoid overhead watering. Apply mulch to prevent soil splash. Maintain proper plant spacing."
        },
        {
            "name": "Late Blight",
            "confidence": 0.92,
            "treatment": "Apply copper-based fungicides or systemic fungicides. Remove and destroy infected plants immediately. Avoid working with plants when wet.",
            "prevention": "Plant resistant varieties. Ensure good air circulation. Water in the morning. Apply preventive fungicides during wet weather. Remove volunteer plants."
        },
        {
            "name": "Leaf Spot",
            "confidence": 0.85,
            "treatment": "Remove infected leaves. Apply copper-based fungicides. Improve drainage and air circulation. Avoid overhead irrigation.",
            "prevention": "Use certified disease-free seeds. Practice crop rotation. Maintain proper spacing. Remove plant debris. Apply preventive fungicides if needed."
        },
        {
            "name": "Powdery Mildew",
            "confidence": 0.89,
            "treatment": "Apply sulfur-based fungicides or potassium bicarbonate. Remove severely infected leaves. Improve air circulation around plants.",
            "prevention": "Plant in full sun locations. Avoid overcrowding. Water at soil level. Use resistant varieties. Apply preventive fungicides during favorable conditions."
        },
        {
            "name": "Bacterial Wilt",
            "confidence": 0.83,
            "treatment": "No cure available. Remove and destroy infected plants immediately. Sanitize tools and equipment. Control cucumber beetles which spread the disease.",
            "prevention": "Use disease-free transplants. Control insect vectors. Practice crop rotation. Use row covers. Plant resistant varieties if available."
        },
        {
            "name": "Healthy Leaf",
            "confidence": 0.95,
            "treatment": "No treatment needed. The plant appears healthy.",
            "prevention": "Continue current practices. Regular monitoring. Proper nutrition and watering. Good cultural practices."
        }
    ]
    
    @staticmethod
    def detect_disease(image_path: str) -> Dict:
        """
        Demo disease detection
        Note: This is a simulation. In production, this would use a trained ML model
        """
        # Randomly select a disease for demo purposes
        disease = random.choice(DiseaseService.DISEASES)
        
        # Add some randomness to confidence
        confidence = disease["confidence"] + random.uniform(-0.05, 0.05)
        confidence = max(0.5, min(0.99, confidence))
        
        return {
            "disease_name": disease["name"],
            "confidence": round(confidence, 2),
            "treatment": disease["treatment"],
            "prevention": disease["prevention"]
        }
    
    @staticmethod
    def get_disease_info(disease_name: str) -> Dict:
        """Get information about a specific disease"""
        disease = next(
            (d for d in DiseaseService.DISEASES if d["name"].lower() == disease_name.lower()),
            None
        )
        
        if disease:
            return disease
        
        return {
            "name": disease_name,
            "confidence": 0.75,
            "treatment": "Consult with local agricultural extension service for specific treatment recommendations.",
            "prevention": "Practice good sanitation, crop rotation, and use disease-resistant varieties."
        }
