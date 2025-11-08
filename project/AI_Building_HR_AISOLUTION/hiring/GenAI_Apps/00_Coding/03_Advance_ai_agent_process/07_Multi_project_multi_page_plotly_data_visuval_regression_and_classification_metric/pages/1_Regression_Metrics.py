# pages/1_Regression_Metrics.py
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
import plotly.express as px

def regression_page():
    st.set_page_config(page_title="Regression Metrics", page_icon="📈")
    st.title("📈 Regression Metrics Demo")

    st.write("This page demonstrates key metrics for a regression model.")

    # Generate synthetic data for a linear regression model
    @st.cache_data
    def generate_data():
        np.random.seed(0)
        X = np.random.rand(100, 1) * 10
        y = 2 * X + 1 + np.random.randn(100, 1) * 2
        df = pd.DataFrame({'Feature': X.flatten(), 'Target': y.flatten()})
        return df

    df = generate_data()
    st.subheader("Synthetic Data")
    st.write(df.head())
    
    # Split data
    X = df[['Feature']]
    y = df['Target']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train a model
    model = LinearRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    # Calculate metrics
    mse = mean_squared_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)

    st.subheader("Model Evaluation Metrics")
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Mean Squared Error (MSE)", value=f"{mse:.2f}")
    with col2:
        st.metric(label="R-squared (R²)", value=f"{r2:.2f}")

    st.subheader("Visualization: Predicted vs. Actual")
    pred_vs_actual = pd.DataFrame({'Actual': y_test, 'Predicted': y_pred.flatten()})
    fig = px.scatter(
        pred_vs_actual, 
        x='Actual', 
        y='Predicted',
        title="Predicted vs. Actual Values",
        labels={'Actual': 'Actual Target Value', 'Predicted': 'Predicted Target Value'},
        hover_data=['Actual', 'Predicted']
    )
    st.plotly_chart(fig, use_container_width=True)

regression_page()
