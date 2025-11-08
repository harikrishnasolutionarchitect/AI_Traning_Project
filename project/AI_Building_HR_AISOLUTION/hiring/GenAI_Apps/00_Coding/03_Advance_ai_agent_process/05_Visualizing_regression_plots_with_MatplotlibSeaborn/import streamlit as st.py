import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

st.set_page_config(layout="wide")
st.title("Regression Model Visualizer")

# Generate sample data for a regression problem
@st.cache_data
def get_regression_data():
    X = np.random.rand(200, 1) * 10
    y = 3 * X.squeeze() + 5 + np.random.randn(200) * 5
    return X, y

X, y = get_regression_data()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train a linear regression model
model = LinearRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

# --- Display metrics ---
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
st.header("Regression Model Performance")
st.metric("Mean Squared Error (MSE)", f"{mse:.2f}")
st.metric("R-squared (R²)", f"{r2:.2f}")

# --- Visualize prediction vs. actual values ---
st.header("Prediction vs. Actual Plot")
fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(y_test, y_pred, alpha=0.6, color='skyblue')
ax.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--')
ax.set_xlabel("Actual Values")
ax.set_ylabel("Predicted Values")
ax.set_title("Actual vs. Predicted")
st.pyplot(fig)

# --- Visualize residuals ---
st.header("Residual Plot")
residuals = y_test - y_pred
fig, ax = plt.subplots(figsize=(10, 6))
sns.scatterplot(x=y_pred, y=residuals, ax=ax)
ax.axhline(0, color='red', linestyle='--')
ax.set_xlabel("Predicted Values")
ax.set_ylabel("Residuals")
ax.set_title("Residuals vs. Predicted Values")
st.pyplot(fig)
