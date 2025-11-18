import requests
from config import settings

def get_trending_people():
    url = f"{settings.TMDB_API_URL}/trending/person/week"
    params = {"api_key": settings.TMDB_API_KEY}
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    return None

