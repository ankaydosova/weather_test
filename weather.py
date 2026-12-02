import requests
from datetime import datetime

# Coordinates for the weather data (default: New York City)
# You can change these to your preferred location
LATITUDE = 40.7128
LONGITUDE = -74.0060

# Open-Meteo is a free weather API that does not require an API key
url = f"https://api.open-meteo.com/v1/forecast?latitude={LATITUDE}&longitude={LONGITUDE}&current_weather=true"

try:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    
    current_weather = data.get("current_weather", {})
    temperature = current_weather.get("temperature")
    windspeed = current_weather.get("windspeed")
    
    # Get current local date and time
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Format the weather log entry
    log_entry = f"[{now}] Temp: {temperature}°C, Wind Speed: {windspeed} km/h\n"
    
    # Append the entry to weather_history.txt
    with open("weather_history.txt", "a", encoding="utf-8") as file:
        file.write(log_entry)
        
    print("Weather logged successfully:")
    print(log_entry.strip())

except Exception as e:
    print(f"An error occurred: {e}")