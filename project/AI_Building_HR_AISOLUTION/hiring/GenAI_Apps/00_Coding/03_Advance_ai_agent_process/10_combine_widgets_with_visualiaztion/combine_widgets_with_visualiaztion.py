import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_curve, auc
from sklearn.datasets import make_classification

# --- UI elements with Streamlit widgets ---
st.title("Interactive ROC Curve with Plotly")
st.write("Use the sidebar to adjust the model parameters.")

with st.sidebar:
    st.header("Model Settings")
    n_samples = st.slider("Number of Samples", 100, 1000, 500)
    n_features = st.slider("Number of Features", 2, 20, 10)
    random_state = st.slider("Random State", 0, 100, 42)

# --- Data generation and model training ---
X, y = make_classification(
    n_samples=n_samples,
    n_features=n_features,
    n_informative=int(n_features / 2),
    n_redundant=int(n_features / 4),
    random_state=random_state
)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=random_state)
model = LogisticRegression()
model.fit(X_train, y_train)

# --- ROC curve calculation ---
y_score = model.predict_proba(X_test)[:, 1]
fpr, tpr, _ = roc_curve(y_test, y_score)
roc_auc = auc(fpr, tpr)

# --- Plotly chart generation ---
fig = go.Figure()
fig.add_trace(go.Scatter(x=fpr, y=tpr, name=f'ROC Curve (AUC = {roc_auc:.2f})'))
fig.add_trace(go.Scatter(x=[0, 1], y=[0, 1], mode='lines', name='Random Guess', line=dict(dash='dash')))
fig.update_layout(
    title="Receiver Operating Characteristic (ROC) Curve",
    xaxis_title='False Positive Rate',
    yaxis_title='True Positive Rate'
)

# --- Display the Plotly chart in Streamlit ---
st.plotly_chart(fig, use_container_width=True)
