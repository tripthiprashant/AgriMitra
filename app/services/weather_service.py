import random
from typing import Dict

class WeatherService:
    """Service for weather information (Demo Implementation)"""
    
    # Demo weather conditions
    WEATHER_CONDITIONS = [
        "Clear Sky",
        "Partly Cloudy",
        "Cloudy",
        "Light Rain",
        "Moderate Rain",
        "Sunny",
        "Foggy"
    ]
    
    @staticmethod
    def get_weather(location: str) -> Dict:
        """
        Get weather information for a location (Demo)
        Note: This is a simulation. In production, this would integrate with a weather API
        """
        # Generate demo weather data
        temperature = round(random.uniform(15, 38), 1)
        humidity = round(random.uniform(30, 95), 1)
        rainfall = round(random.uniform(0, 50), 1)
        description = random.choice(WeatherService.WEATHER_CONDITIONS)
        
        # Add weather-based farming advice
        advice = WeatherService._get_farming_advice(temperature, humidity, rainfall, description)
        
        return {
            "location": location,
            "temperature": temperature,
            "humidity": humidity,
            "rainfall": rainfall,
            "description": description,
            "advice": advice,
            "unit_temperature": "°C",
            "unit_humidity": "%",
            "unit_rainfall": "mm"
        }
    
    @staticmethod
    def _get_farming_advice(temperature: float, humidity: float, rainfall: float, description: str) -> str:
        """Generate farming advice based on weather conditions"""
        advice_parts = []
        
        # Temperature advice
        if temperature > 35:
            advice_parts.append("High temperature - Ensure adequate irrigation and consider shade netting for sensitive crops.")
        elif temperature < 15:
            advice_parts.append("Low temperature - Protect sensitive crops from cold. Consider mulching.")
        else:
            advice_parts.append("Temperature is optimal for most crops.")
        
        # Humidity advice
        if humidity > 80:
            advice_parts.append("High humidity - Monitor for fungal diseases. Ensure good air circulation.")
        elif humidity < 40:
            advice_parts.append("Low humidity - Increase irrigation frequency. Consider misting for sensitive plants.")
        
        # Rainfall advice
        if rainfall > 30:
            advice_parts.append("Heavy rainfall expected - Ensure proper drainage. Postpone fertilizer application.")
        elif rainfall > 10:
            advice_parts.append("Moderate rainfall expected - Good for crops. Reduce irrigation accordingly.")
        elif rainfall < 2:
            advice_parts.append("Low rainfall - Plan irrigation schedule carefully.")
        
        # Description-based advice
        if "Rain" in description:
            advice_parts.append("Avoid spraying pesticides or fertilizers before rain.")
        elif "Clear" in description or "Sunny" in description:
            advice_parts.append("Good weather for field operations and spraying activities.")
        
        return " ".join(advice_parts)
