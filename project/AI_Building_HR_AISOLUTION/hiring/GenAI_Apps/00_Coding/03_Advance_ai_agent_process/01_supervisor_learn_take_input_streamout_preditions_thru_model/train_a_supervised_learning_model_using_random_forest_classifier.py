import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import pickle

# Load the dataset from scikit-learn
df = pd.read_csv("https://raw.githubusercontent.com/plotly/datasets/master/iris-data.csv")
df.columns = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width', 'species']
df['species'] = df['species'].str.replace('Iris-', '')

# Define features (X) and target (y)
X = df[['sepal_length', 'sepal_width', 'petal_length', 'petal_width']]
y = df['species']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train the model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# Save the trained model to a file
with open('classifier.pkl', 'wb') as model_file:
    pickle.dump(model, model_file)

print("Model trained and saved as classifier.pkl")
