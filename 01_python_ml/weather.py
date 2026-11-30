import requests

def get_weather(city_name):
    result = []
    MY_WEATHER_API_KEY = "YOUR_API_KEY"
    CITY_NAME = city_name
    url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY_NAME}&appid={MY_WEATHER_API_KEY}"
    url += "&units=metric"
    response = requests.get(url)
    data = response.json()
    info = data["weather"][0]["main"]
    desc = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    deg = data["wind"]["deg"]
    speed = data["wind"]["speed"]
    result.append(f"{temp}")
    result.append(f"{info} | {desc}")
    result.append(f"체감 : {feels_like}도 | 습도 : {humidity}% | {deg}도 {speed}m/s")
    return result