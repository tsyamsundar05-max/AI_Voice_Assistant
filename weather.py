import requests

API_KEY = "52895d93b4049eb56b3a3b7ad8d854b2"

def get_weather(city):

    try:

        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

        response = requests.get(url)

        data = response.json()

        print(data)

        if data["cod"] != 200:

            return "City not found"

        temperature = data["main"]["temp"]

        description = data["weather"][0]["description"]

        return f"The temperature in {city} is {temperature} degree Celsius with {description}"

    except Exception as e:

        print(e)

        return "Sorry, weather service is not working."