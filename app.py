import streamlit as st
import pickle

# Title
st.title("House Price Prediction ML App")

# Load Model
area = pickle.load(open("area.pkl", "rb"))

# User Input
area_sq = st.number_input(
    "Enter Area in SQ-FT",
    min_value=500
)
# Prediction Button
if st.button("Predict Price"):

    input_data = [[area_sq]]

    predicted_price = area.predict(input_data)

    st.success(f"Predicted House Price: {predicted_price[0]}")