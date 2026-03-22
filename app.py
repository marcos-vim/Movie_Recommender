import streamlit as st
import os
import requests
from dotenv import load_dotenv
from streamlit_searchbox import st_searchbox

load_dotenv()

api = os.getenv("TMDB_API_KEY")

st.title("Recommend me")


#Runs every time the user types a character
def search_movies(query):
    if not query or len(query) < 2:
        return []

    params = {
        "api_key": api,
        "query": query,
        "language": "en-US",
    }
    response = requests.get(
        "https://api.themoviedb.org/3/search/movie", params=params
    )
    data = response.json()

#Return a list of (label, value)
    return [
        (
            f"{result['title']} ({result.get('release_date', 'N/A')[:4]})",
            result["id"],                                                     
        )
        for result in data.get("results", [])[:7]
    ]


#Render the searchbox
selected_movie_id = st_searchbox(
    search_movies,
    key="movie_searchbox",
    placeholder="Start typing a movie name...",
    clear_on_submit=False,
)

#Fetch similar ones
if selected_movie_id:
    params = {"api_key": api, "language": "en-US"}

    response = requests.get(
        f"https://api.themoviedb.org/3/movie/{selected_movie_id}/similar",
        params=params,
    )
    data = response.json()

    st.subheader("Similar Movies")

    for i, item in enumerate(data.get("results", [])[:10], start=1):
        col1, col2 = st.columns([1, 3])

        with col1:
            if item.get("poster_path"):
                poster_url = f"https://image.tmdb.org/t/p/w500{item['poster_path']}"
                st.image(poster_url, width=150)
            else:
                st.write("No poster available")

        with col2:
            st.markdown(f"### {i}. {item['title']}")
            st.write(f"Rating: {item['vote_average']}")
            st.write(f"Release: {item.get('release_date', 'N/A')}")
            st.write(item.get("overview", "")[:200] + "...")

        st.divider()
