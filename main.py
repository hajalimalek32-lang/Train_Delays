import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=51.23&longitude=6.78&current=temperature_2m"

response = requests.get(url)
data = response.json()

print(data["current"]["temperature_2m"])


# Load the tool that lets Python talk to websites
import requests

# Our cities: each name has a location (latitude, longitude)
cities = {
    "Düsseldorf": (51.23, 6.78),
    "Essen": (51.46, 7.01),
    "Köln": (50.94, 6.96),
}

# Repeat the indented lines once for each city
for name, (lat, lon) in cities.items():
    # Build the address; the f lets us put {lat} and {lon} inside it
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m"

    # Ask the website and turn its answer into Python data
    data = requests.get(url).json()

    # Show the city name and its temperature
    print(name, data["current"]["temperature_2m"])