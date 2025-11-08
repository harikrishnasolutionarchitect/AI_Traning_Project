import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open('classifier.pkl', 'rb') as model_file:
    model = pickle.load(model_file)

st.title("Iris Species Classifier")
st.write("Enter the flower measurements to classify the species.")

# Create input widgets
sepal_length = st.slider("Sepal Length (cm)", min_value=4.0, max_value=8.0, step=0.1)
sepal_width = st.slider("Sepal Width (cm)", min_value=2.0, max_value=5.0, step=0.1)
petal_length = st.slider("Petal Length (cm)", min_value=1.0, max_value=7.0, step=0.1)
petal_width = st.slider("Petal Width (cm)", min_value=0.1, max_value=2.5, step=0.1)

# Prediction button
if st.button("Predict Species"):
    # Prepare the input data for the model
    features = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    
    # Make the prediction
    prediction = model.predict(features)
    
    st.success(f"The predicted species is: **{prediction[0]}**")
