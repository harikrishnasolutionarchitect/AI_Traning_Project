import streamlit as st
import pandas as pd
from sklearn import datasets
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

st.title("Supervised Learning with Streamlit")

# 1. Load data
@st.cache_data
def load_data():
    iris = datasets.load_iris(as_frame=True)
    return iris.frame, iris.target

df, y = load_data()

st.header("1. Data Exploration")
st.write(df.head())

# 2. Model selection and parameter tuning
st.sidebar.header("2. Set Model Parameters")
n_estimators = st.sidebar.slider("Number of estimators", 1, 100, 50)
max_depth = st.sidebar.slider("Max depth", 1, 20, 5)

# 3. Train and evaluate model
if st.sidebar.button("Train Model"):
    X = df
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    model = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    
    accuracy = accuracy_score(y_test, y_pred)
    st.header("3. Model Performance")
    st.write(f"Model Accuracy: {accuracy:.2f}")
    
    # 4. Interactive prediction
    st.header("4. Predict on new data")
    with st.expander("Show interactive prediction"):
        sepal_length = st.slider("Sepal Length", 4.0, 8.0, 5.5)
        sepal_width = st.slider("Sepal Width", 2.0, 5.0, 3.0)
        petal_length = st.slider("Petal Length", 1.0, 7.0, 4.0)
        petal_width = st.slider("Petal Width", 0.1, 2.5, 1.2)
        
        new_data = pd.DataFrame([[sepal_length, sepal_width, petal_length, petal_width]], 
                                columns=df.columns)
        prediction = model.predict(new_data)
        st.write(f"The predicted species is: {prediction[0]}")
