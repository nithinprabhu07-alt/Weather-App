
import requests
def get_city():
    city = input("Enter a city: ")
    if city.lower() == "exit":
        print(f"Exiting the program. Goodbye!")
        return None
    elif not city:
        print("City name cannot be empty. Please enter a valid city name.")
        return get_city()
    else:
        return city
    

def fetch_weather(city, api_key):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "imperial"  
    }
    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()
        temp = data["main"]["temp"]
        condition = data["weather"][0]["description"]
        feel = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        return temp, condition, feel, humidity
    else:
        return None, None, None, None


def display_weather(city, temp, condition, feel, humidity):
    if temp is not None and condition is not None:
        print(f"The current temp in {city} is {temp} degrees Fahrenheit with {condition}.")
        print(f"It feels like {feel} degrees Fahrenheit.")
        print(f"The humidity in {city} is {humidity}%.")
    else:
        print(f"The weather data cannot be taken for {city}. Please double check the location you provided! :)")

def main():
    api_key = "your_API_key_"
    city = get_city()
    temp, condition, feel, humidity = fetch_weather(city, api_key,)
    display_weather(city, temp, condition, feel, humidity)


if __name__ == "__main__":
    main()
