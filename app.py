#from urllib import response
import streamlit as st
import pickle
import pandas as pd
import numpy as np
import requests


# import movies pkl file
movie_pkl= pickle.load(open('movies.pkl','rb'))
# convert to data frame
movies_df= pd.DataFrame(movie_pkl)

# get movies names to display
movies_names =movies_df['title'].values

#import similarity.pkl file
similarity = pickle.load(open('similarity.pkl','rb'))



# recommendation fucntion 
def recommend(movie):
    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distance = similarity[movie_index]
    movie_list = sorted(list(enumerate(distance)),reverse=True,key=lambda x:x[1])[1:6]
    
    recommended_movie=[]
    recommended_movie_poster=[]
    for i in movie_list:
        movie_id=movies_df.loc[i[0]].movie_id
        recommended_movie.append(movies_df.loc[i[0]].title)
        #fetch Poster path
        recommended_movie_poster.append(fetch_poster(movie_id))
    return recommended_movie,recommended_movie_poster


def fetch_poster(movie_id):
    try:
        response = requests.get(
            f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=d62c55f2dcee1bfc060e180c6bed218e&language=en-US'
        )
        response.raise_for_status()
        data = response.json()
        poster_path = data.get('poster_path')
        if poster_path:
            return "https://image.tmdb.org/t/p/w500/" + poster_path
        else:
            return "https://via.placeholder.com/500x750?text=No+Image"
    except Exception as e:
        print(f"Error fetching poster: {e}")
        return "https://via.placeholder.com/500x750?text=No+Image"
      
#Web app code
#Set Title
st.title('Movie Recommender system')

#dropdown box
Selected_movie_name = st.selectbox(
"movie name?",
movies_names)

# add buttons
st.button("Reset", type="primary")
if st.button("Recomend movies"):
    names,poster = recommend(Selected_movie_name)
   
    col1, col2, col3,col4, col5 = st.columns(5)

    with col1:
      st.text(names[0])
      st.image(poster[0])

    with col2:
      st.text(names[1])
      st.image(poster[1])

    with col3:
      st.text(names[2])
      st.image(poster[2])
    with col4:
      st.text(names[3])
      st.image(poster[3])
    with col5:
      st.text(names[4])
      st.image(poster[4])    