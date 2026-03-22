import os 
import requests
from dotenv import load_dotenv

load_dotenv()

api = os.getenv("TMDB_API_KEY")
movie = input("Movie name: ")

params = {
    'api_key': api,
    'query': movie,
    'language': 'en-US'
        }
response = requests.get('https://api.themoviedb.org/3/search/movie?', params=params)

data = response.json()
movie_id = data["results"][0]["id"]

params = {
        'api_key': api,
        'query': movie,
        'language': 'en-US'
        }
response2 = requests.get(f'https://api.themoviedb.org/3/movie/{movie_id}/similar', params=params)

data2 = response2.json()
data2["results"][:5]

for i, item in enumerate(data2["results"][:5], start=1):
    print(f"{i} . {item['title']} - Nota: {item['vote_average']}")


