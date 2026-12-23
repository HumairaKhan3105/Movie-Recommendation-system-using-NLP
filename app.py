
import streamlit as st
import pickle
import joblib
import numpy as np

st.set_page_config(page_title="Movie Recommendation System")

st.title("MOVIE RECOMMENDATION SYSTEM")


# Load files only once
@st.cache_resource
def load_data():

    with open("movies.pickle", "rb") as m:
        movies = pickle.load(m)

    similarities = joblib.load("similarity.joblib")

    return movies, similarities


movies, similarities = load_data()

movie_names = movies['title'].values


# Recommendation function
def recommend(name_movies):

    movie_index = movies.index[
        movies['title'] == name_movies
    ][0]

    recommendations = similarities[movie_index]

    # Find top 6 similar movies without sorting everything
    top_indices = np.argpartition(
        recommendations, -6
    )[-6:]

    # Sort only these selected movies
    top_indices = sorted(
        top_indices,
        key=lambda x: recommendations[x],
        reverse=True
    )

    recommended_movies = []

    for index in top_indices:

        if index != movie_index:
            recommended_movies.append(
                movies.iloc[index].title
            )

        if len(recommended_movies) == 5:
            break

    return recommended_movies


# Movie selection
name_movies = st.selectbox(
    "Enter the movie name",
    movie_names
)


# Recommend button
if st.button("Recommend"):

    with st.spinner("Finding similar movies..."):

        results = recommend(name_movies)

    st.subheader("Recommended Movies")

    for i, movie in enumerate(results, 1):
        st.write(f"{i}. {movie}")
