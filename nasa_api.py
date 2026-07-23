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
    approach = asteroid['close_approach_data'][0]

    diameter = asteroid['estimated_diameter']['meters']

    return {
        'name': asteroid['name'],
        'hazardous': asteroid['is_potentially_hazardous_asteroid'],
        'distance_km': format_number(float(approach["miss_distance"]['kilometers'])),
        'velocity_kmh': format_number(float(approach["relative_velocity"]['kilometers_per_hour'])),
        'diameter_min_m': format_number(float(diameter['estimated_diameter_min'])),
        'diameter_max_m': format_number(float(diameter['estimated_diameter_max']))
    }


def format_asteroid_list(asteroids):
    asteroid_list = []

    for asteroid in asteroids:
        asteroid_list.append(format_asteroid_info(asteroid))

    return asteroid_list


def sort_asteroids_by_distance(asteroids):
    return sorted(
        asteroids,
        key=lambda asteroid: asteroid['distance_km']
    )


def format_number(number):
    return f"{number:,.0f}".replace(",", " ")
