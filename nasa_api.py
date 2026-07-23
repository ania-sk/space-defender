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
