import streamlit as st
import numpy as np
import pickle

# ==========================================
# LOAD MODEL
# ==========================================

model = pickle.load(
    open("model.pkl", "rb")
)

# ==========================================
# TITLE
# ==========================================

st.title("House Price Prediction")

st.write(
    "Enter house details to predict house price"
)

# ==========================================
# INPUT FIELDS
# ==========================================

square_footage = st.number_input(
    "Square Footage",
    min_value=500,
    max_value=10000,
    value=2000
)

num_bedrooms = st.number_input(
    "Number of Bedrooms",
    min_value=1,
    max_value=10,
    value=3
)

num_bathrooms = st.number_input(
    "Number of Bathrooms",
    min_value=1,
    max_value=10,
    value=2
)

year_built = st.number_input(
    "Year Built",
    min_value=1900,
    max_value=2025,
    value=2010
)

lot_size = st.number_input(
    "Lot Size",
    min_value=500,
    max_value=20000,
    value=3000
)

garage_size = st.number_input(
    "Garage Size",
    min_value=0,
    max_value=5,
    value=1
)

neighborhood_quality = st.number_input(
    "Neighborhood Quality (1-10)",
    min_value=1,
    max_value=10,
    value=5
)

# ==========================================
# PREDICT BUTTON
# ==========================================

if st.button("Predict House Price"):

    features = np.array([
        [
            square_footage,
            num_bedrooms,
            num_bathrooms,
            year_built,
            lot_size,
            garage_size,
            neighborhood_quality
        ]
    ])

    prediction = model.predict(features)

    st.success(
        f"Predicted House Price Value: {prediction[0]:,.2f}"
    )