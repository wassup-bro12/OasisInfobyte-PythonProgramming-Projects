#PR ADARSH
#SIMPLE WEATHER APP USING PYTHON
#OASIS INFOBYTE INTERNSHIP TASK-3

import requests
def gets_weather(city_name, api_key):
    base_url = 'http://api.openweathermap.org/data/2.5/weather'
    params={
        "q": city_name,
        "appid": api_key,
        "units": "metric"
    }
    
    try:
        response=requests.get(base_url, params=params)
        data = response.json()
        if response.status_code != 200:
            print(f"Error: {data.get('message', 'Could not fetch data')}")
            return
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        description = data['weather'][0]['description']
        print(f"\nWeather in {city_name}:")
        print(f"Temperature: {temp} °C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {description.capitalize()}\n")
        
    except requests.exceptions.RequestException as e:
        print(f"Error: (e)")
        
#main
def main():
    print("---- Simple Python Weather App ----")
    api_key = "9173b8107d066d7a44ae19504e328c4a"
    city_name = input("Enter city name: ").strip()
    gets_weather(city_name, api_key)
    
if __name__ == "__main__":
    main()
        