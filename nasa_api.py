import requests
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("NASA_API_KEY")
nasa_url = "https://api.nasa.gov/neo/rest/v1/feed"


def fetch_asteroids(date):
    response = requests.get(
        nasa_url, params={"start_date": date, "api_key": API_KEY})

    data = response.json()

    return data["near_earth_objects"][date]


def format_asteroid_info(asteroid):
    return {
        'name': asteroid['name'],
        'hazardous': asteroid['is_potentially_hazardous_asteroid'],
        'distance_km': float(asteroid['close_approach_data'][0]["miss_distance"]['kilometers'])
    }


def format_asteroid_list(asteroids):
    asteroid_list = []

    for asteroid in asteroids:
        asteroid_list.append(format_asteroid_info(asteroid))

    return asteroid_list
