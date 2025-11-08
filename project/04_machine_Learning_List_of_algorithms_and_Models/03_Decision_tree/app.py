import streamlit as st
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

# --- Page configuration ---
st.set_page_config(
    page_title="Decision Tree App",
    page_icon="🌳",
    layout="centered"
)

# --- App title and description ---
st.title("Interactive Decision Tree Classifier")
st.write("This app uses a Decision Tree model to classify species of Iris flowers.")
st.write("Adjust the input features using the sliders in the sidebar and get a real-time prediction.")

# --- Load the Iris dataset ---
@st.cache_data
def load_data():
    iris = load_iris()
    df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
    df['species'] = iris.target
    return df, iris.feature_names, iris.target_names

df, feature_names, target_names = load_data()
X = df[feature_names]
y = df['species']

# --- Train the Decision Tree model ---
@st.cache_resource
def train_model(X_train, y_train):
    model = DecisionTreeClassifier(random_state=42)
    model.fit(X_train, y_train)
    return model

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = train_model(X_train, y_train)

# --- Sidebar for user input ---
st.sidebar.header("User Input Features")

def get_user_input():
    sepal_length = st.sidebar.slider("Sepal Length (cm)", float(X['sepal length (cm)'].min()), float(X['sepal length (cm)'].max()), float(X['sepal length (cm)'].mean()))
    sepal_width = st.sidebar.slider("Sepal Width (cm)", float(X['sepal width (cm)'].min()), float(X['sepal width (cm)'].max()), float(X['sepal width (cm)'].mean()))
    petal_length = st.sidebar.slider("Petal Length (cm)", float(X['petal length (cm)'].min()), float(X['petal length (cm)'].max()), float(X['petal length (cm)'].mean()))
    petal_width = st.sidebar.slider("Petal Width (cm)", float(X['petal width (cm)'].min()), float(X['petal width (cm)'].max()), float(X['petal width (cm)'].mean()))
    
    data = {'sepal length (cm)': sepal_length,
            'sepal width (cm)': sepal_width,
            'petal length (cm)': petal_length,
            'petal width (cm)': petal_width}
    
    features = pd.DataFrame(data, index=[0])
    return features

input_df = get_user_input()

# --- Display user input and prediction ---
st.subheader("User Input")
st.write(input_df)

prediction = model.predict(input_df)
prediction_proba = model.predict_proba(input_df)

st.subheader("Prediction")
st.write(f"The predicted species is: **{target_names[prediction][0]}**")
st.write(f"This prediction has a probability of: **{prediction_proba.max() * 100:.2f}%**")

# --- Visualize the Decision Tree ---
st.subheader("Decision Tree Visualization")
st.write("This is a visualization of the trained Decision Tree. The darker leaves represent higher purity.")

fig, ax = plt.subplots(figsize=(20, 10))
plot_tree(model,
          feature_names=feature_names,
          class_names=target_names,
          filled=True,
          ax=ax)
st.pyplot(fig)
