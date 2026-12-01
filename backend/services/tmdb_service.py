import requests
from dotenv import load_dotenv
import os

load_dotenv()

TMDB_API = os.getenv("TMDB_API")

def search_movie(title):

    url = (
        f"https://api.themoviedb.org/3/search/movie"
        f"?api_key={TMDB_API}"
        f"&query={title}"
    )

    try:
        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException:
        return {
            "results": []
        }

def get_movie_details(movie_id):

    url = (
        f"https://api.themoviedb.org/3/movie/"
        f"{movie_id}"
        f"?api_key={TMDB_API}"
    )

    response = requests.get(url)

    return response.json()