# app.py
import streamlit as st
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
import numpy as np

# Set up the Streamlit app title
st.title("Bharath - Logistic Regression Model - Interactive Logistic Regression")
st.write("An app to predict the Iris species based on sepal and petal measurements.")

# --- 1. Load and prepare the data ---
@st.cache_data
def load_data():
    """Loads the Iris dataset from scikit-learn."""
    iris = load_iris()
    df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
    df['target'] = iris.target
    return df, iris.target_names

df, target_names = load_data()

# --- 2. Train the logistic regression model ---
@st.cache_resource
def train_model(data):
    """Trains a Logistic Regression model."""
    X = data.drop('target', axis=1)
    y = data['target']
    model = LogisticRegression(max_iter=1000) # Increased max_iter for stability
    model.fit(X, y)
    return model

model = train_model(df)

# --- 3. Create the sidebar for user input ---
st.sidebar.header("Input Features")
def user_input_features():
    """Create sliders for user input features."""
    sepal_length = st.sidebar.slider(
        'Sepal length (cm)', 
        float(df['sepal length (cm)'].min()), 
        float(df['sepal length (cm)'].max()), 
        float(df['sepal length (cm)'].mean())
    )
    sepal_width = st.sidebar.slider(
        'Sepal width (cm)', 
        float(df['sepal width (cm)'].min()), 
        float(df['sepal width (cm)'].max()), 
        float(df['sepal width (cm)'].mean())
    )
    petal_length = st.sidebar.slider(
        'Petal length (cm)', 
        float(df['petal length (cm)'].min()), 
        float(df['petal length (cm)'].max()), 
        float(df['petal length (cm)'].mean())
    )
    petal_width = st.sidebar.slider(
        'Petal width (cm)', 
        float(df['petal width (cm)'].min()), 
        float(df['petal width (cm)'].max()), 
        float(df['petal width (cm)'].mean())
    )
    data = {
        'sepal length (cm)': sepal_length,
        'sepal width (cm)': sepal_width,
        'petal length (cm)': petal_length,
        'petal width (cm)': petal_width
    }
    features = pd.DataFrame(data, index=[0])
    return features

input_df = user_input_features()

# --- 4. Display user input and prediction ---
st.subheader("User Input Parameters")
st.write(input_df)

prediction_proba = model.predict_proba(input_df)
prediction = model.predict(input_df)

st.subheader("Prediction")
st.success(f"The predicted Iris species is: **{target_names[prediction][0]}**")

st.subheader("Prediction Probability")
# Display probabilities for each class
probabilities_df = pd.DataFrame(prediction_proba, columns=target_names)
st.bar_chart(probabilities_df.T)
st.write(probabilities_df)

# --- 5. Optional: Display original data ---
if st.checkbox('Show raw data'):
    st.subheader("Raw Data")
    st.write(df)

