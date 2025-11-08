# model.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load the dataset
iris_df = pd.read_csv("iris.csv")

# Prepare data
X = iris_df.drop('Species', axis=1)
y = iris_df['Species']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save the trained model to a file
with open("classifier.pkl", "wb") as model_file:
    pickle.dump(model, model_file)

print("Model trained and saved as classifier.pkl")

