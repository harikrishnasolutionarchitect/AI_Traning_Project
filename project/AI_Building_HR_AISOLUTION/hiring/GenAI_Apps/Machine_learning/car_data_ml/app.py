import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import pickle

# Load the dataset
try:
    car_df = pd.read_csv('CAR_DETAILS_FROM_CAR_DEKHO.csv')
except FileNotFoundError:
    print("Error: car_data.csv not found. Please provide the dataset.")
    exit()

# Drop unnecessary columns
car_df.drop(columns=['Car_Name'], inplace=True)

# Encode categorical features
categorical_cols = ['Fuel_Type', 'Seller_Type', 'Transmission']
for col in categorical_cols:
    le = LabelEncoder()
    car_df[col] = le.fit_transform(car_df[col])

# Feature engineering (create car age)
car_df['Age'] = 2025 - car_df['Year']
car_df.drop(columns=['Year'], inplace=True)

# Split the data
X = car_df.drop('Selling_Price', axis=1)
y = car_df['Selling_Price']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the Random Forest Regressor model
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)

# Save the trained model
with open('model.pkl', 'wb') as file:
    pickle.dump(rf_model, file)
print("Model trained and saved as 'model.pkl'.")

# Save the encoders for the Streamlit app to use
with open('encoders.pkl', 'wb') as file:
    pickle.dump({
        'Fuel_Type': le, # Note: This assumes all are LabelEncoders. For different ones, save them separately.
        'Seller_Type': le,
        'Transmission': le
    }, file)
print("Encoders saved as 'encoders.pkl'.")
