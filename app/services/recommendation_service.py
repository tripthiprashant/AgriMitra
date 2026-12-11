from typing import Dict, List

class RecommendationService:
    """Service for farming recommendations"""
    
    # Fertilizer recommendations by crop
    FERTILIZER_RECOMMENDATIONS = {
        "rice": {
            "fertilizer": "NPK 20:10:10 at planting, followed by urea top-dressing at tillering and panicle initiation stages",
            "irrigation": "Maintain 2-5 cm standing water during vegetative stage. Drain field 10 days before harvest.",
            "pest_control": "Monitor for stem borers, leaf folders, and brown plant hoppers. Use IPM practices.",
            "best_practices": [
                "Use certified seeds",
                "Treat seeds with Trichoderma",
                "Maintain proper plant spacing (20x15 cm)",
                "Apply green manure before planting",
                "Use pheromone traps for pest monitoring"
            ]
        },
        "wheat": {
            "fertilizer": "NPK 120:60:40 kg/ha. Apply full P and K with 1/3 N at sowing, remaining N in two splits",
            "irrigation": "Critical stages: Crown root initiation, tillering, flowering, and grain filling (4-6 irrigations)",
            "pest_control": "Monitor for aphids, termites, and rust diseases. Treat seeds with appropriate fungicides.",
            "best_practices": [
                "Use improved varieties suited to your region",
                "Optimal sowing time is crucial",
                "Line sowing at 22.5 cm spacing",
                "Timely weed management",
                "Harvesting at physiological maturity"
            ]
        },
        "maize": {
            "fertilizer": "NPK 150:75:40 kg/ha. Apply 1/3 N and full P, K at sowing. Remaining N at knee-high stage",
            "irrigation": "Critical at flowering and grain filling. Provide 5-7 irrigations based on soil type",
            "pest_control": "Monitor for fall armyworm, stem borer, and shoot fly. Use resistant varieties and IPM",
            "best_practices": [
                "Use hybrid seeds for better yield",
                "Plant at 60x20 cm spacing",
                "Apply mulch to conserve moisture",
                "Earthing up at 25-30 days",
                "Timely harvesting when moisture is 20-22%"
            ]
        },
        "cotton": {
            "fertilizer": "NPK 100:50:50 kg/ha. Apply 1/4 N with full P, K at sowing. Remaining N in 3 splits",
            "irrigation": "7-8 irrigations depending on soil and climate. Critical at flowering and boll development",
            "pest_control": "Monitor for bollworms, aphids, and whiteflies. Use Bt cotton and IPM strategies",
            "best_practices": [
                "Deep summer ploughing",
                "Use certified Bt cotton seeds",
                "Maintain plant population of 1-1.5 lakh/ha",
                "Install pheromone and light traps",
                "Pick cotton at proper maturity"
            ]
        },
        "default": {
            "fertilizer": "Apply balanced NPK fertilizer based on soil test results. Supplement with organic manure",
            "irrigation": "Provide irrigation based on crop growth stage and soil moisture. Avoid water stress during critical periods",
            "pest_control": "Regular monitoring and integrated pest management. Use biological control agents when possible",
            "best_practices": [
                "Conduct soil testing before cultivation",
                "Use quality seeds from certified sources",
                "Follow recommended spacing and depth",
                "Practice crop rotation",
                "Maintain farm sanitation"
            ]
        }
    }
    
    @staticmethod
    def get_recommendations(crop_name: str, soil_type: str, location: str) -> Dict:
        """Get farming recommendations for a crop"""
        crop_key = crop_name.lower()
        
        # Get crop-specific recommendations or default
        if crop_key in RecommendationService.FERTILIZER_RECOMMENDATIONS:
            rec = RecommendationService.FERTILIZER_RECOMMENDATIONS[crop_key]
        else:
            rec = RecommendationService.FERTILIZER_RECOMMENDATIONS["default"]
        
        # Add soil-specific advice
        soil_advice = RecommendationService._get_soil_advice(soil_type)
        
        return {
            "crop_name": crop_name,
            "fertilizer": rec["fertilizer"],
            "irrigation": rec["irrigation"],
            "pest_control": rec["pest_control"],
            "best_practices": rec["best_practices"],
            "soil_advice": soil_advice,
            "location": location
        }
    
    @staticmethod
    def _get_soil_advice(soil_type: str) -> str:
        """Get soil-specific advice"""
        soil_advice = {
            "clay": "Clay soil retains moisture well but may have drainage issues. Add organic matter to improve structure. Avoid working when too wet.",
            "loamy": "Loamy soil is ideal for most crops with good drainage and nutrient retention. Maintain organic matter through regular additions.",
            "sandy": "Sandy soil drains quickly and may need frequent irrigation. Add organic matter and mulch to improve water retention.",
            "clay loam": "Clay loam is good for most crops. Ensure adequate drainage. Apply organic amendments regularly.",
            "sandy loam": "Sandy loam is well-suited for most crops. Maintain organic matter. Monitor moisture levels carefully.",
            "black soil": "Black soil is excellent for cotton and other crops. Rich in nutrients but may need drainage management during heavy rains."
        }
        
        soil_key = soil_type.lower()
        return soil_advice.get(soil_key, "Conduct soil testing to understand nutrient status and pH. Amend soil based on test results.")
