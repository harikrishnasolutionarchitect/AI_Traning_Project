import streamlit as st
import pandas as pd
import pickle

# Load the trained model and encoders
with open('model.pkl', 'rb') as file:
    model = pickle.load(file)
with open('encoders.pkl', 'rb') as file:
    encoders = pickle.load(file)

st.title("Car Price Predictor")
st.write("Enter the car's details to get a price prediction.")

# Create input widgets
year = st.slider("Manufacturing Year", min_value=2000, max_value=2024, value=2015)
present_price = st.number_input("Present Price (in Lakhs)", min_value=0.0, value=5.0)
kms_driven = st.number_input("Kilometers Driven", min_value=0, value=50000)
fuel_type = st.selectbox("Fuel Type", ['Petrol', 'Diesel', 'CNG'])
seller_type = st.selectbox("Seller Type", ['Dealer', 'Individual'])
transmission = st.selectbox("Transmission Type", ['Manual', 'Automatic'])
owner = st.selectbox("Number of Owners", [0, 1, 2, 3])

if st.button("Predict Price"):
    # Create a DataFrame from the user inputs
    user_data = pd.DataFrame([[
        present_price,
        kms_driven,
        owner,
        2025 - year, # Calculate car age
        encoders['Fuel_Type'].transform([fuel_type])[0],
        encoders['Seller_Type'].transform([seller_type])[0],
        encoders['Transmission'].transform([transmission])[0],
    ]], columns=['Present_Price', 'Kms_Driven', 'Owner', 'Age', 'Fuel_Type', 'Seller_Type', 'Transmission'])

    # Predict the price
    prediction = model.predict(user_data)
    
    st.success(f"The estimated selling price is {prediction[0]:.2f} Lakhs.")

