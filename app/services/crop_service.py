from typing import List, Dict

class CropService:
    """Service for crop-related operations"""
    
    @staticmethod
    def get_all_crops() -> List[Dict]:
        """Return a list of available crops with details"""
        return [
            {
                "id": 1,
                "name": "Rice",
                "scientific_name": "Oryza sativa",
                "description": "Rice is a cereal grain and the most widely consumed staple food for a large part of the world's human population.",
                "suitable_soil": ["Clay", "Loamy", "Clay Loam"],
                "suitable_season": ["Kharif", "Rabi"],
                "growth_duration": "120-150 days",
                "water_requirement": "High"
            },
            {
                "id": 2,
                "name": "Wheat",
                "scientific_name": "Triticum aestivum",
                "description": "Wheat is a grass widely cultivated for its seed, a cereal grain which is a worldwide staple food.",
                "suitable_soil": ["Loamy", "Clay Loam", "Sandy Loam"],
                "suitable_season": ["Rabi"],
                "growth_duration": "110-130 days",
                "water_requirement": "Medium"
            },
            {
                "id": 3,
                "name": "Maize",
                "scientific_name": "Zea mays",
                "description": "Maize, also known as corn, is a cereal grain first domesticated by indigenous peoples in southern Mexico.",
                "suitable_soil": ["Loamy", "Sandy Loam", "Clay Loam"],
                "suitable_season": ["Kharif", "Summer"],
                "growth_duration": "80-110 days",
                "water_requirement": "Medium"
            },
            {
                "id": 4,
                "name": "Cotton",
                "scientific_name": "Gossypium",
                "description": "Cotton is a soft, fluffy staple fiber that grows in a boll around the seeds of cotton plants.",
                "suitable_soil": ["Black Soil", "Loamy", "Sandy Loam"],
                "suitable_season": ["Kharif"],
                "growth_duration": "150-180 days",
                "water_requirement": "Medium to High"
            },
            {
                "id": 5,
                "name": "Sugarcane",
                "scientific_name": "Saccharum officinarum",
                "description": "Sugarcane is a tropical grass that is grown for its sweet sap, which is processed into sugar.",
                "suitable_soil": ["Loamy", "Clay Loam", "Black Soil"],
                "suitable_season": ["Year-round"],
                "growth_duration": "12-18 months",
                "water_requirement": "Very High"
            },
            {
                "id": 6,
                "name": "Soybean",
                "scientific_name": "Glycine max",
                "description": "Soybean is a species of legume native to East Asia, widely grown for its edible bean.",
                "suitable_soil": ["Loamy", "Sandy Loam", "Clay Loam"],
                "suitable_season": ["Kharif"],
                "growth_duration": "90-120 days",
                "water_requirement": "Medium"
            },
            {
                "id": 7,
                "name": "Potato",
                "scientific_name": "Solanum tuberosum",
                "description": "Potato is a starchy tuber crop from the perennial nightshade Solanum tuberosum.",
                "suitable_soil": ["Sandy Loam", "Loamy", "Sandy"],
                "suitable_season": ["Rabi"],
                "growth_duration": "90-120 days",
                "water_requirement": "Medium"
            },
            {
                "id": 8,
                "name": "Tomato",
                "scientific_name": "Solanum lycopersicum",
                "description": "Tomato is an edible berry of the plant Solanum lycopersicum, commonly known as a tomato plant.",
                "suitable_soil": ["Loamy", "Sandy Loam", "Clay Loam"],
                "suitable_season": ["Rabi", "Summer"],
                "growth_duration": "60-90 days",
                "water_requirement": "Medium"
            }
        ]
    
    @staticmethod
    def get_crop_advisory(crop_name: str, soil_type: str, location: str, season: str) -> str:
        """Generate crop advisory based on inputs"""
        crops = CropService.get_all_crops()
        crop = next((c for c in crops if c["name"].lower() == crop_name.lower()), None)
        
        if not crop:
            return f"Advisory for {crop_name}: This crop can be cultivated with proper soil preparation and water management. Consult local agricultural experts for specific guidance."
        
        advisory = f"""
Crop Advisory for {crop['name']} ({crop['scientific_name']})

Location: {location}
Soil Type: {soil_type}
Season: {season}

SOIL SUITABILITY:
{'✓ Suitable' if soil_type in crop['suitable_soil'] else '⚠ Moderately Suitable - Consider soil amendments'}

SEASON SUITABILITY:
{'✓ Optimal Season' if season in crop['suitable_season'] else '⚠ Not the optimal season - Expect lower yields'}

CULTIVATION GUIDELINES:
1. Growth Duration: {crop['growth_duration']}
2. Water Requirement: {crop['water_requirement']}
3. Soil Preparation: Deep ploughing and proper leveling required
4. Seed Treatment: Use certified seeds and treat with fungicides
5. Fertilizer: Apply NPK as per soil test recommendations
6. Irrigation: Maintain optimal moisture levels as per crop requirement
7. Pest Management: Regular monitoring and integrated pest management

RECOMMENDATIONS:
- Conduct soil testing before planting
- Use quality seeds from certified sources
- Follow recommended spacing for optimal growth
- Implement drip irrigation for water efficiency
- Monitor for pests and diseases regularly
- Harvest at the right maturity stage

For detailed guidance, consult with local agricultural extension officers.
        """
        return advisory.strip()
