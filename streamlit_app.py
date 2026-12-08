
import streamlit as st
import pandas as pd
import joblib

# Load the saved model
import os
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "house_price_model.pkl"
)

model = joblib.load(MODEL_PATH)

# Configure the application
st.set_page_config(
    page_title="House Price Prediction",
    page_icon="🏠",
    layout="centered"
)

# Application title
st.title("🏠 California House Price Prediction")

st.write(
    "Enter the housing information below "
    "to estimate the median house value."
)

st.divider()

st.subheader("Enter Housing Information")

# First column of inputs
col1, col2 = st.columns(2)

with col1:
    medinc = st.number_input(
        "Median Income",
        min_value=0.0,
        max_value=20.0,
        value=5.0
    )

    houseage = st.number_input(
        "House Age",
        min_value=1.0,
        max_value=100.0,
        value=20.0
    )

    averooms = st.number_input(
        "Average Rooms",
        min_value=0.5,
        max_value=100.0,
        value=5.0
    )

    avebedrms = st.number_input(
        "Average Bedrooms",
        min_value=0.2,
        max_value=30.0,
        value=1.0
    )

with col2:
    population = st.number_input(
        "Population",
        min_value=1.0,
        max_value=40000.0,
        value=1000.0
    )

    aveoccup = st.number_input(
        "Average Occupancy",
        min_value=0.5,
        max_value=100.0,
        value=3.0
    )

    latitude = st.number_input(
        "Latitude",
        min_value=32.0,
        max_value=42.0,
        value=34.0
    )

    longitude = st.number_input(
        "Longitude",
        min_value=-125.0,
        max_value=-114.0,
        value=-118.0
    )

st.divider()

# Prediction button
if st.button("Predict House Price", use_container_width=True):

    house = pd.DataFrame({
        "MedInc": [medinc],
        "HouseAge": [houseage],
        "AveRooms": [averooms],
        "AveBedrms": [avebedrms],
        "Population": [population],
        "AveOccup": [aveoccup],
        "Latitude": [latitude],
        "Longitude": [longitude]
    })

    # Make prediction
    prediction = model.predict(house)[0]

    # Convert to dollars
    predicted_price = prediction * 100000

    st.success("House Price Prediction Completed!")

    st.subheader("Estimated House Value")

    st.metric(
        "Predicted House Price",
        f"${predicted_price:,.2f}"
    )

    st.info(
        "This is an estimated median house value "
        "based on the California Housing dataset."
    )

    st.caption(
        "The prediction is an estimate, not a guaranteed "
        "market selling price."
    )
