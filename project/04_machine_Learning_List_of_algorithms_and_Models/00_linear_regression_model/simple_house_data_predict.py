
# ------------------------------------   Artificial Intelligence ---------------------------------



# --------------    Machine Learning - Linear Regression Model  - LinearRegression model -----------------


# ---   Business Data  / House Data - Need to find and understand Current Data and Generate / Predict Future House Data Base on House Size and House Price [Future Increse Price] ---
# ---   Straight Forward - Need to use Current House Size and House Price Data and Find or Generate Predict -- Future Increse Values i.e House Price Values

#
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


# ---   Business Data  / House Data - Need to find and understand Current Data and Generate / Predict Future House Data Base on House Size and House Price [Future Increse Price]---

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

# --- 1. Provide Business Data to Algorithm + model [Linear Alog + train_model () ] & Generate Output Data [Generate synthetic house data ] ---

data = pd.read_csv(r'C:\Users\hapalakila\Downloads\AI_Basic_Project_19_09_2025\project\04_machine_Learning_List_of_algorithms_and_Models\00_linear_regression_model\Business_House_Data_Vizag_MVP_Data.csv')
 

# --- 2. Analysis Business Data Based on House Size to predict/find future House Prices & Generate Output Data [Generate synthetic house data ] ---

house_sizes = data ['HouseSize'].values
house_prices = data['HousePrice'].values



# --- 3. Disply Analysis Business Data Graphs Based on House Size and House Prices & Generate Output Data [Generate synthetic house data / Future Prediction Data ] ---

plt.scatter(house_sizes, house_prices, marker ='o', color ='blue')
plt.title('Uday - Vizag MVP - Business House Data - Actual Size and Price Details - House Prices vs. House Size')
plt.xlabel('House Size (sq.ft)')
plt.ylabel('House Price (Rs)')
plt.show()


# --- 4. Business Data Analysis [ House Size and House Prices ] - Test Data Used only 20% (0.2) - while remaining 80% (0.8) Data used for Traning & Generate Output Data [Generate synthetic house data / Future Prediction Data ] ---

x_train, x_test, y_train, y_test = train_test_split(house_sizes, house_prices, test_size=0.2, random_state=20)


# --- 5. Reshape  Business Data Analysis [ House Size and House Prices ] Using NumPy lib & Generate Output Data [Generate synthetic house data / Future Prediction Data ] ---
x_train = x_train.reshape(-1, 1)
x_test = x_test.reshape(-1, 1,)



# --- 6. Create LinearRegression Modle and train LinearRegression model using Business Data Analysis [ House Size and House Prices ] & Generate Output Data [Generate synthetic house data / Future Prediction Data ] ---
model = LinearRegression()
model.fit(x_train, y_train)


# --- 7. Using LinearRegression Modle and train LinearRegression model using Business Data Analysis [ House Size and House Prices ] - Generate Predict prices for the test Data ---
predictions = model.predict(x_test)

# --- 8. Generated Final Output Data i.e [Generate Synthetic House Predict Data ] Need to Visualize for Business Data Predictions --- 
# --- 1. We can modify visualization as per Your Business Data Requirements Based on Locations & Demand ---

plt.scatter(x_test, y_test, marker='o', color='blue', label='Actual Prices')
plt.plot(x_test, predictions, color='red', linewidth=2, label='Predicted Prices')
plt.title('Vizag MVP - Business House Data - Price Prediction with Linear Regression - House Prices Prediction Based on House Size')
plt.xlabel('House Size (sq.ft)')
plt.ylabel('House Price (Rs. Lakhs)')
plt.legend()
plt.show()

