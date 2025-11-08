
# CLoudAdmin 
# DevOps 
# AI 
# ML 
# DL 
# NN ( CNN + RNN )
# ---------------------------

# DS + BA 
# ---------------


# AI Advisor 
# AI - manager [ Deputy manager, Assi Mgmt ]
# director 
# AVP 



# AI Stack [ML, DL, CNN, RNN, LSTM, NLP, CV, DevOps, CLoudAdmin, MLOps, AIOps, Data Engineering, Data Science, Big Data, Data Analytics, Data Visualization, etc.]

import numpy as np
import pandas as pd
import streamlit as st
from sklearn.linear_model import LinearRegression  # ML library -- AI Stack [ML, DL, CNN, RNN, LSTM, NLP, CV, etc.]
from sklearn.model_selection import train_test_split

# import pytorch as torch
# import torchvision
# from torchvision import datasets, transforms
# import torch.nn as nn
# import torch.optim as optim
# import torch.nn.functional as F


# This function generates synthetic house data for training ML algorithms or models on Python Programming + AI Stack [ML, DL, CNN, RNN, LSTM, NLP, CV, etc.]
# For a internal/vendor/client project applications, you would load/work/fetch your data from a CSV or database or websites, Internal applications, vendor applictions, external applications


# --- 1. Provide Business Data to Algorithm + model [Linear Alog + train_model () ] & Generate Output Data [Generate synthetic house data ] ---

# ----  range    = 500 sq/ft, 1000 sq/ft, 1500 sq/ft, 2000 sq/ft, 2500 sq/ft, 3000 sq/ft, 3500 sq/ft, 4000 sq/ft, 4500 sq/ft, 5000 sq/ft
# ----  size     = 1BHK, 2BHK, 3BHK, 4BHK, 5BHK, 6BHK, 7BHK, 8BHK, 9BHK, 10BHK
# ----  price    = Rs.20 Lakhs, Rs.30 Lakhs, Rs.40 Lakhs, Rs.50 Lakhs, Rs.60 Lakhs, Rs.70 Lakhs, Rs.80 Lakhs, Rs.90 Lakhs, Rs.1 Crore 
# ----  Location = MVP Colony, Seethammadhara, Gajuwaka, Dwaraka Nagar, Madhurawada, Rushikonda, Simhachalam, Pendurthi, Anakapalli, Vizianagaram
# ----  Age of the house = New, 1-5 years, 5-10 years, 10-20 years, 20-30 years, 30-40 years, 40-50 years, 50-60 years, 60-70 years, 70-80 years
# ----  Number of bedrooms = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
# ----  Number of bathrooms = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
# ----  Amenities = Gym, Swimming Pool, Park, Clubhouse, Security, Power Backup, Parking, Lift, Garden, Children's Play Area
# ----  Proximity to public transport = Bus Stop, Train Station, Metro Station, Airport
# ----  School district = Good, Average, Poor
# ----  Crime rate = Low, Medium, High


@st.cache_data
def generate_house_data(n_samples=100):
    np.random.seed(42)
    size = np.random.normal(500, 500, n_samples)              
    price = size * 100 + np.random.normal(0, 1000, n_samples) 
    return pd.DataFrame({'size_sqft': size, 'price': price})


# This function trains the linear regression model.
# --- 2. Train the linear regression model ---
@st.cache_resource
def train_model():
    df = generate_house_data()
    X = df[['size_sqft']]
    y = df['price']
    

    # Train-test split is not strictly necessary for this simple example,
    # but it's good practice.
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    return model

# Main function to run output.
def main():
    st.title('Vizag - MVP Colony Area - House Price Predictor - linear regression algorithm/model - AI Stack [ML, DL, CNN, RNN, LSTM, NLP, CV, etc.]')
    st.write('Use the slider to set the house size and predict its price.')
    
    # Train the model (this will only run once due to the cache decorator)
    model = train_model()
    
    # User input with a Streamlit slider
    size = st.slider(
        'House size (square feet)',
        min_value=500,
        max_value=5000,
        value=4000,
        step=50
    )
    
    # Create a button to trigger the prediction
    if st.button('Predict Price'):
        # Perform prediction with the user's input
        prediction = model.predict([[size]])
        
        # Display the result to the user
        st.success(f'**Estimated price:** Rs.{prediction[0]:,.2f}/-')
        
    st.markdown("---")
    st.subheader("Vizag - MVP Colony Area - House Price Predictor - Model Information")
    st.write(f"**Model Coeffecient:** {model.coef_[0]:.2f}")
    st.write(f"**Model Intercept:** {model.intercept_:.2f}")

if __name__ == '__main__':
    main()





# Brain --->> Human inteligence --->> Artificial Intelligence --->> Machine Learning --->> Deep Learning --->> Neural Networks --->> Convolutional Neural Networks (CNNs) --->> Recurrent Neural Networks (RNNs) --->> Long Short-Term Memory (LSTM) networks --->> Generative Adversarial Networks (GANs) --->> Transformers --->> Natural Language Processing (NLP) --->> Computer Vision (CV)


# artifical Intelligence -->> 1. data collection, 2. data preprocessing, 3. feature engineering, 4. model selection, 5. model training, 6. model evaluation, 7. hyperparameter tuning, 8. model validation, 9. deployment


# generate_house_data():  1. data collection, 2. data preprocessing, 3. feature engineering, 4. model selection, 5. model training, 6. model evaluation, 7. hyperparameter tuning, 8. model validation, 9. deployment
# train_model():          1. data collection, 2. data preprocessing, 3. feature engineering, 4. model selection, 5. model training, 6. model evaluation, 7. hyperparameter tuning, 8. model validation, 9. deployment
# main():                 1. data collection, 2. data preprocessing, 3. feature engineering, 4. model selection, 5. model training, 6. model evaluation, 7. hyperparameter tuning, 8. model validation, 9. deployment



# calling_uday():
# speaking_uay():
# listening_uday():
# reading_uday():





# synthetic -->> 0.2, 00.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.8 - vector(s)

# text    --->> hari,uday, krishna, vishnu, ram, shyam, raju, rani, saroja, sathya, sathish, sathwik, sathvika, sathvick, sathvickk
# number  -->> 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15 -
# float  -->> 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.4, 1.5 - vector(s)

# vector(s)/synthetic --> hari = 0.9,  
