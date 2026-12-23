import streamlit as st
import sklearn
import pandas
import pickle
import joblib

st.title("MOVIE RECOOMENDATION SYSTEM")

with open("movies.pickle",'rb') as m:
    movies = pickle.load(m)



similarities = joblib.load("similarity.joblib")

movie_names=movies['title'].values



def recommend(name_movies):

    movie_index = movies[movies['title'] == name_movies].index[0]

    recommendations = similarities[movie_index]

    movie_list = sorted(
        enumerate(recommendations),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies




name_movies = st.selectbox("Enter the movie names",movie_names)

if st.button("Recommend"):
    r=recommend(name_movies)
    st.write("The Recommend movies are :")

    for i in r:
        st.write(i)

