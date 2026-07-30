import requests
from dotenv import load_dotenv
import os
from exceptions import NASAApiError

load_dotenv()
API_KEY = os.getenv("NASA_API_KEY")
NASA_URL = "https://api.nasa.gov/neo/rest/v1/feed"


def fetch_asteroids(date):
    try:
        response = requests.get(
            NASA_URL,
            params={
                "start_date": date,
                "end_date": date,
                "api_key": API_KEY})

    except requests.exceptions.Timeout:
        raise NASAApiError(
            "NASA service timeout"
        )

    except requests.exceptions.ConnectionError:
        raise NASAApiError(
            "Unable to connect to NASA service"
        )

    if response.status_code == 429:
        raise NASAApiError(
            "NASA API request limit exceeded"
        )

    if response.status_code == 403:
        raise NASAApiError(
            "NASA API key rejected"
        )

    if response.status_code != 200:
        raise NASAApiError(
            f"NASA service unavailable ({response.status_code})"
        )

    try:
        data = response.json()
    except ValueError:
        raise NASAApiError("Invalid response from NASA")

    return data.get("near_earth_objects", {}).get(date, [])


def format_asteroid_info(asteroid):
    approach = asteroid['close_approach_data'][0]

    diameter = asteroid['estimated_diameter']['meters']

    return {
        'name': asteroid['name'],
        'hazardous': asteroid['is_potentially_hazardous_asteroid'],
        'distance_km': float(approach["miss_distance"]['kilometers']),
        'velocity_kmh': float(approach["relative_velocity"]['kilometers_per_hour']),
        'diameter_min_m': float(diameter['estimated_diameter_min']),
        'diameter_max_m': float(diameter['estimated_diameter_max'])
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


def sort_asteroids_by_diameter(asteroids):
    return sorted(
        asteroids,
        key=lambda asteroid: asteroid['diameter_max_m'],
        reverse=True
    )


def sort_asteroids_by_velocity(asteroids):
    return sorted(
        asteroids,
        key=lambda asteroid: asteroid['velocity_kmh'],
        reverse=True
    )


def get_top_asteroids(asteroids):
    return {
        "closest": sort_asteroids_by_distance(asteroids)[0],
        "largest": sort_asteroids_by_diameter(asteroids)[0],
        "fastest": sort_asteroids_by_velocity(asteroids)[0]
    }


def sort_asteroids(asteroids, sort_option):
    if sort_option == "distance":
        return sort_asteroids_by_distance(asteroids)
    if sort_option == "diameter":
        return sort_asteroids_by_diameter(asteroids)
    if sort_option == "velocity":
        return sort_asteroids_by_velocity(asteroids)
    return asteroids


def get_statistics(asteroids):
    return {
        "total": len(asteroids),
        "hazardous": sum(
            asteroid["hazardous"] for asteroid in asteroids
        ),
        "closest_distance": min(
            asteroid["distance_km"] for asteroid in asteroids
        ),
        "largest_diameter": max(
            asteroid["diameter_max_m"] for asteroid in asteroids
        ),
        "fastest_velocity": max(
            asteroid["velocity_kmh"] for asteroid in asteroids
        ),
        "average_velocity": sum(
            asteroid["velocity_kmh"] for asteroid in asteroids
        ) / len(asteroids)
    }
