


# Load the tool that lets Python talk to websites
import requests

# Our cities: each name has a location (latitude, longitude)
cities = {
    "Düsseldorf": (51.23, 6.78),
    "Essen": (51.46, 7.01),
    "Köln": (50.94, 6.96),
    "Dortmund": (51.51, 7.47),  # my fourth city}

# Repeat the indented lines once for each city
for name, (lat, lon) in cities.items():
    # Build the address; the f lets us put {lat} and {lon} inside it
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m"

    # Ask the website and turn its answer into Python data
    data = requests.get(url).json()

    # Show the city name and its temperature
    print(name, data["current"]["temperature_2m"])
