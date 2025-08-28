import pickle
import streamlit as st
import requests

def fetch_poster(movie_name):
    api_key = "2c43bd75"   
    url = f"http://www.omdbapi.com/?t={movie_name}&apikey={api_key}"
    data = requests.get(url).json()
    
    if "Poster" in data and data["Poster"] != "N/A":
        return data["Poster"]
    else:
        return "https://via.placeholder.com/300x450?text=No+Poster"


def recommender(movie_name):
    index = movies[movies['title'] == movie_name].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])

    recommended_movies_name = []
    recommended_movies_poster = []

    for i in distances[1:6]:  
        movie_title = movies.iloc[i[0]].title
        recommended_movies_poster.append(fetch_poster(movie_title))
        recommended_movies_name.append(movie_title)

    return recommended_movies_name, recommended_movies_poster


movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))


st.title("🎬 Movie Recommender System")

movies_list = movies['title'].values
selected_movie = st.selectbox("Type or select a movie you like:", movies_list)

if st.button('Show Recommendation'):
    names, posters = recommender(selected_movie)
    cols = st.columns(5)
    for i in range(5):
        with cols[i]:
            st.text(names[i])
            st.image(posters[i])
