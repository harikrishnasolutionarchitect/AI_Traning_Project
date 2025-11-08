# main_app.py
import streamlit as st
import numpy as np

st.set_page_config(
    page_title="ML Metrics Dashboard",
    page_icon="📊",
)

st.title("Machine Learning Metrics Dashboard")
st.sidebar.success("Select a demo above.")

st.markdown(
    """
    This is a multi-page Streamlit app that demonstrates both regression and classification 
    metrics. 
    
    👈 Select a demo from the sidebar to get started.

    ### What you will find here:
    *   **Regression Metrics:** An example with a regression model demonstrating metrics like 
        Mean Squared Error (MSE), R-squared (R²), and visualizations like predicted vs. actual values.
    *   **Classification Metrics:** An example with a classification model showcasing metrics 
        such as Accuracy, Precision, Recall, and a Confusion Matrix.
"""
)
