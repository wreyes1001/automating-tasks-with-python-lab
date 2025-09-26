# automate.py
import requests
import datetime

# ✅ Replace with your city and your own API key
CITY = "McAllen"
API_KEY = "e4abecb0c732dddcafbf738f67a4e496"

# Use 'imperial' units to get Fahrenheit
URL = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=imperial"

def get_weather():
    """Fetch the current weather from OpenWeatherMap API."""
    response = requests.get(URL)
    if response.status_code == 200:
        data = response.json()
        temp = data['main']['temp']
        description = data['weather'][0]['description']
        return f"The current temperature in {CITY} is {temp}°F with {description}."
    else:
        return f"Failed to fetch weather data. Error: {response.status_code} - {response.text}"

def log_weather():
    """Save the weather report to a text file with a timestamp."""
    weather = get_weather()
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("weather_log.txt", "a") as f:
        f.write(f"[{now}] {weather}\n")
    print(weather)

if __name__ == "__main__":
    log_weather()
