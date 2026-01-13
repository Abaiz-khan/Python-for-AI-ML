# like a waiter
import requests

# We need coordinates to get weather data
latitude = 48.85   # Paris latitude
longitude = 2.35   # Paris longitude

# Build the API URL with our parameters
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"

# Make the request
response = requests.get(url)
data = response.json()

print(response)
print(data)
type(data)
data.keys()

temp = data["longitude"]["current"]

def get_temperature_only(latitude,longitude):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m"
    response = requests.get(url) # we get the data in jason formate
    data = response.json()
    temp = data["current"]["temperature_2m"]
    print(temp)
    return temp

current_latest = get_temperature_only(48,2)
print(f"temprature of paris is {current_latest}")

