"""
Weather tool for getting weather information
Fetches from OpenWeatherMap API or uses demo data
"""

import os
import requests

# Demo weather data
DEMO_WEATHER = {
    "london": {"temp": 8, "feels_like": 5, "humidity": 72, "description": "rainy", "wind_speed": 4.2},
    "paris": {"temp": 9, "feels_like": 6, "humidity": 65, "description": "cloudy", "wind_speed": 3.1},
    "tokyo": {"temp": 15, "feels_like": 14, "humidity": 58, "description": "sunny", "wind_speed": 2.5},
    "new york": {"temp": 5, "feels_like": 2, "humidity": 68, "description": "clear skies", "wind_speed": 5.3},
    "sydney": {"temp": 24, "feels_like": 23, "humidity": 55, "description": "sunny", "wind_speed": 3.8},
    "dubai": {"temp": 28, "feels_like": 27, "humidity": 45, "description": "clear", "wind_speed": 2.1},
    "mumbai": {"temp": 26, "feels_like": 28, "humidity": 82, "description": "humid", "wind_speed": 4.5},
    "berlin": {"temp": 3, "feels_like": 1, "humidity": 70, "description": "snowy", "wind_speed": 6.2},
    "pune": {"temp": 22, "feels_like": 20, "humidity": 60, "description": "pleasant", "wind_speed": 3.5},
    "delhi": {"temp": 18, "feels_like": 16, "humidity": 65, "description": "clear", "wind_speed": 2.8},
    "moscow": {"temp": -5, "feels_like": -10, "humidity": 85, "description": "snowy", "wind_speed": 7.5},
    "toronto": {"temp": 2, "feels_like": -2, "humidity": 70, "description": "cloudy", "wind_speed": 4.3},
}

def get_weather(city: str) -> str:
    """
    Get weather for ANY city using OpenWeatherMap API or demo data.
    
    Args:
        city: City name (e.g., "London", "Tokyo", "New York")
        
    Returns:
        Formatted weather string
    """
    city_lower = city.lower().strip()
    api_key = os.getenv("OPENWEATHER_API_KEY", "").strip()
    
    # Try real API first if key exists
    if api_key and api_key != "demo":
        try:
            url = "https://api.openweathermap.org/data/2.5/weather"
            params = {"q": city, "appid": api_key, "units": "metric"}
            response = requests.get(url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                temp = round(data["main"]["temp"], 1)
                feels_like = round(data["main"]["feels_like"], 1)
                humidity = data["main"]["humidity"]
                description = data["weather"][0]["description"]
                wind_speed = round(data["wind"]["speed"], 1)
                
                return (
                    f"Weather in {city}:\n"
                    f"🌡️ Temperature: {temp}°C (feels like {feels_like}°C)\n"
                    f"☁️ Condition: {description.capitalize()}\n"
                    f"💧 Humidity: {humidity}%\n"
                    f"💨 Wind Speed: {wind_speed} m/s"
                )
            elif response.status_code == 404:
                # City not found in API, try demo data
                pass
        except Exception as e:
            # API error, use demo data
            pass
    
    # Use demo data if available
    if city_lower in DEMO_WEATHER:
        data = DEMO_WEATHER[city_lower]
        return (
            f"Weather in {city}:\n"
            f"🌡️ Temperature: {data['temp']}°C (feels like {data['feels_like']}°C)\n"
            f"☁️ Condition: {data['description'].capitalize()}\n"
            f"💧 Humidity: {data['humidity']}%\n"
            f"💨 Wind Speed: {data['wind_speed']} m/s"
        )
    
    # Return list of available cities
    cities = ", ".join(list(DEMO_WEATHER.keys())[:8])
    return f"Weather for '{city}' not found. Try one of these cities: {cities}..."


def get_weather_tool(city: str) -> str:
    """
    Get weather information for a city
    
    Args:
        city: City name (e.g., "London", "Tokyo", "Pune")
        
    Returns:
        Weather information formatted as string
    """
    city_lower = city.lower().strip()
    
    if city_lower in DEMO_WEATHER:
        data = DEMO_WEATHER[city_lower]
        temp = data["temp"]
        feels_like = data["feels_like"]
        humidity = data["humidity"]
        description = data["description"]
        wind_speed = data["wind_speed"]
        
        weather_info = (
            f"🌤️ Weather in {city}:\n"
            f"🌡️ Temperature: {temp}°C (feels like {feels_like}°C)\n"
            f"☁️ Condition: {description.capitalize()}\n"
            f"💧 Humidity: {humidity}%\n"
            f"💨 Wind Speed: {wind_speed} m/s"
        )
        return weather_info
    else:
        cities = ", ".join(list(DEMO_WEATHER.keys())[:5])
        return f"❌ City '{city}' not found. Try: {cities}... and more!"
