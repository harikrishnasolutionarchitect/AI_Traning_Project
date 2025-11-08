import streamlit as st
import pickle
import numpy as np

# 1. Load the trained model
with open('iris_model.pkl', 'rb') as model_file:
    model = pickle.load(model_file)

# 2. Define the class names for the predictions
#species_map = {0: 'setosa', 1: 'versicolor', 2: 'virginica'}
species_map = {0: 'red-rose', 1: 'blue-rose', 2: 'green-rose'}

# 3. Create the Streamlit app interface
st.title("Iris Species Predictor")
st.write("Enter the flower measurements to classify the species.")

# Create input widgets for user data
sepal_length = st.slider("Sepal Length (cm)", 4.0, 8.0, 5.4, 0.1)
sepal_width = st.slider("Sepal Width (cm)", 2.0, 5.0, 3.4, 0.1)
petal_length = st.slider("Petal Length (cm)", 1.0, 7.0, 1.3, 0.1)
petal_width = st.slider("Petal Width (cm)", 0.1, 3.0, 0.2, 0.1)

# 4. Handle prediction on button click
if st.button("Predict"):
    # Create an array from the user inputs
    input_features = np.array([[sepal_length, sepal_width, petal_length, petal_width]])

    # Make the prediction
    prediction_numeric = model.predict(input_features)[0]
    predicted_species = species_map[prediction_numeric]

    # Display the result
    st.success(f"The predicted Iris species is: **{predicted_species}**")

