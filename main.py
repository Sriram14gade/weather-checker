import requests

def get_weather(city: str):
    url = f"https://wttr.in/{city}?format=3"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        print(f"Current Weather -> {response.text.strip()}")
    except requests.RequestException as e:
        print(f"Error fetching weather data: {e}")

if __name__ == "__main__":
    city_name = input("Enter a city name (e.g., London, Hyderabad): ")
    get_weather(city_name)