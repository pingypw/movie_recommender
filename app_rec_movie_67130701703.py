import streamlit as st
import pickle
from myfunction_67130701703 import get_movie_recommendations

# --- Page setup ---
st.set_page_config(page_title="🎬 Movie Recommendation System", page_icon="🍿", layout="centered")
st.title("🎥 Movie Recommendation System")
st.write("Get personalized movie recommendations based on user similarity.")

# --- Load data ---
@st.cache_resource
def load_data():
    with open('recommendation_data.pkl', 'rb') as file:
        user_similarity_df, user_movie_ratings = pickle.load(file)
    return user_similarity_df, user_movie_ratings

user_similarity_df, user_movie_ratings = load_data()

# --- Input user ID ---
user_id = st.number_input("Enter your User ID (1 - 610):", min_value=1, max_value=610, step=1)

# --- Button to get recommendations ---
if st.button("🎯 Get Recommendations"):
    try:
        recommendations = get_movie_recommendations(user_id, user_similarity_df, user_movie_ratings, 10)
        if recommendations:
            st.success(f"Top 10 Movie Recommendations for User {user_id}:")
            for i, movie_title in enumerate(recommendations, 1):
                st.markdown(f"**{i}.** {movie_title}")
        else:
            st.warning("No recommendations found for this user.")
    except Exception as e:
        st.error(f"Error: {e}")
