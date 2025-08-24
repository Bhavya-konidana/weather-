import os;
import requests;
# Replace with your OpenWeatherMap API key
API_KEY = "741e6d4bd7176ee0dc71ede8723af62d"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    try:
        # Build request URL
        url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            city_name = data['name']
            country = data['sys']['country']
            temp = data['main']['temp']
            feels_like = data['main']['feels_like']
            weather = data['weather'][0]['description']
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']

            print(f"\n📍 Weather in {city_name}, {country}:")
            print(f"🌡 Temperature: {temp}°C (Feels like {feels_like}°C)")
            print(f"☁️ Condition: {weather.capitalize()}")
            print(f"💧 Humidity: {humidity}%")
            print(f"💨 Wind Speed: {wind_speed} m/s\n")
        else:
            print(f"❌ Error: {data.get('message', 'Failed to retrieve data')}")

    except Exception as e:
        print(f"⚠️ Exception: {e}")

if __name__ == "__main__":
    while True:
        city = input("Enter city name (or 'exit' to quit): ")
        if city.lower() == "exit":
            print("👋 Exiting Weather App.")
            break
        get_weather(city)
