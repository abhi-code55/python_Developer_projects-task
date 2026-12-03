import requests

# Enter your OpenWeatherMap API Key
API_KEY = "d14c36c0472bed723141cd69e02a5d36"
print("Weather App")
city = input("Enter city name: ").strip()
# API URL
url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

try:
    # Send request to the weather server
    response = requests.get(url, timeout=10)
    data = response.json()
    # Check if city is found
    if response.status_code == 200:
        weather = data["weather"][0]["main"]
        description = data["weather"][0]["description"]
        temperature = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]

        print("\n------ Weather Report ------")
        print("City        :", city.title())
        print("Weather     :", weather)
        print("Description :", description.title())
        print("Temperature :", temperature, "°C")
        print("Humidity    :", humidity, "%")
        print("Wind Speed  :", wind_speed, "m/s")
    else:
        message = data.get("message", "Invalid city name.")
        print("Error:", message.title())

# Internet connection problem
except requests.exceptions.ConnectionError:
    print("No internet connection.")
# Request timeout
except requests.exceptions.Timeout:
    print("Request timed out. Please try again.")
# Any other unexpected error
except Exception as error:
    print("Something went wrong.")
    print("Error:", error)