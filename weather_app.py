# weather_app.py

import requests

def get_weather(location):
    # Public weather API 
    url = f"https://wttr.in/{location}?format=j1"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        # Get current weather info
        current = data["current_condition"][0]
        temp = current["temp_C"]
        humidity = current["humidity"]
        condition = current["weatherDesc"][0]["value"]

        # Location details
        area = data["nearest_area"][0]["areaName"][0]["value"]
        country = data["nearest_area"][0]["country"][0]["value"]

        print("\n======================")
        print(f" Location: {area}, {country}")
        print(f" Temperature: {temp}°C")
        print(f" Humidity: {humidity}%")
        print(f" Condition: {condition}")
        print("======================")

    except requests.exceptions.RequestException as e:
        print(f" Network error: {e}")
    except (KeyError, IndexError):
        print(" Error: Invalid response. Try a valid city or ZIP code.")

def main():
    print(" Public Weather App (No API Key Needed)")
    print("-----------------------------------------")
    location = input("Enter city or ZIP code: ").strip()

    if not location:
        print(" Location cannot be empty.")
        return

    get_weather(location)

if __name__ == "__main__":
    main()
