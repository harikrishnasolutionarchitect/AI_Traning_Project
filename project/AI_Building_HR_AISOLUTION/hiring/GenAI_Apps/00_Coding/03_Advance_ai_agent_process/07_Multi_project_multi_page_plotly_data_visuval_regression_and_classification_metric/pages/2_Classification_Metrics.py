# pages/2_Classification_Metrics.py
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, confusion_matrix
import seaborn as sns
import matplotlib.pyplot as plt

def classification_page():
    st.set_page_config(page_title="Classification Metrics", page_icon="🎯")
    st.title("🎯 Classification Metrics Demo")

    st.write("This page demonstrates key metrics for a classification model.")

    # Load data
    @st.cache_data
    def load_data():
        iris = load_iris()
        df = pd.DataFrame(data=np.c_[iris['data'], iris['target']],
                          columns=iris['feature_names'] + ['target'])
        return df, iris.target_names

    df, target_names = load_data()
    st.subheader("Iris Dataset (First 5 rows)")
    st.write(df.head())
    
    # Split data
    X = df.drop('target', axis=1)
    y = df['target']
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

    # Train a model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    # Calculate metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(y_test, y_pred, average='macro')
    recall = recall_score(y_test, y_pred, average='macro')

    st.subheader("Model Evaluation Metrics")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(label="Accuracy", value=f"{accuracy:.2f}")
    with col2:
        st.metric(label="Precision", value=f"{precision:.2f}")
    with col3:
        st.metric(label="Recall", value=f"{recall:.2f}")
    
    st.subheader("Confusion Matrix")
    cm = confusion_matrix(y_test, y_pred)
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax, xticklabels=target_names, yticklabels=target_names)
    ax.set_title('Confusion Matrix')
    ax.set_ylabel('Actual')
    ax.set_xlabel('Predicted')
    st.pyplot(fig)

classification_page()
