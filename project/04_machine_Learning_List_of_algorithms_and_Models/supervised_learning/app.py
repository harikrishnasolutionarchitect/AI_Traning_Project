import streamlit as st
import joblib
import pandas as pd

# Load the pre-trained model [1.6.3]
model = joblib.load("C:\\Users\\hapalakila\\Downloads\\AI_Basic_Project_19_09_2025\\project\\04_machine_Learning_List_of_algorithms_and_Models\\supervised_learning\\model.pkl")

# Set the title of the app [1.5.6]
st.title("Iris Species Classifier")

# Add a description
st.write("Enter the flower measurements to classify the species.") #[1.6.3]

# Create sliders for user input in the sidebar [1.5.2, 1.3.5]
st.sidebar.header("Input Features")
sepal_length = st.sidebar.slider("Sepal Length (cm)", min_value=4.0, max_value=8.0, step=0.1)
sepal_width = st.sidebar.slider("Sepal Width (cm)", min_value=2.0, max_value=5.0, step=0.1)
petal_length = st.sidebar.slider("Petal Length (cm)", min_value=1.0, max_value=7.0, step=0.1)
petal_width = st.sidebar.slider("Petal Width (cm)", min_value=0.1, max_value=2.5, step=0.1)

# Create a button to make predictions [1.5.2]
if st.sidebar.button("Predict"):
    # Prepare the input data for the model
    input_data = pd.DataFrame({
        'sepal length (cm)': [sepal_length],
        'sepal width (cm)': [sepal_width],
        'petal length (cm)': [petal_length],
        'petal width (cm)': [petal_width]
    })

    # Make a prediction [1.5.2]
    prediction = model.predict(input_data)

    # Get the species name from the prediction
    iris_species = {0: 'Setosa', 1: 'Versicolor', 2: 'Virginica'}
    species_name = iris_species.get(prediction[0], 'Unknown')

    # Display the prediction
    st.success(f"The predicted species is: **{species_name}**")
