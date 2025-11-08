import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import make_classification
from sklearn.metrics import classification_report, confusion_matrix

st.set_page_config(layout="wide")
st.title("Model Performance Metrics Visualizer")

# Generate a sample dataset
@st.cache_data
def get_data():
    X, y = make_classification(
        n_samples=1000,
        n_features=20,
        n_informative=10,
        n_redundant=5,
        n_classes=3,
        n_clusters_per_class=2,
        random_state=42
    )
    return X, y

X, y = get_data()
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.02, random_state=42)

# Train a model
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)

# --- Display metrics using st.metric() ---
st.header("Key Performance Indicators (KPIs)")
accuracy = clf.score(X_test, y_test)
col1, col2 = st.columns(2)
col1.metric("Accuracy", f"{accuracy:.2f}")
col2.metric("Test Set Size", len(y_test))

# --- Display Classification Report using st.dataframe() ---
st.header("Classification Report")
report = classification_report(y_test, y_pred, output_dict=True)
report_df = pd.DataFrame(report).transpose()
st.dataframe(report_df.style.highlight_max(axis=0, subset=report_df.columns[:-1], color='lightgreen'))

# --- Visualize Confusion Matrix using matplotlib and seaborn ---
st.header("Confusion Matrix")
cm = confusion_matrix(y_test, y_pred)
fig, ax = plt.subplots(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', ax=ax)
ax.set_xlabel("Predicted Label")
ax.set_ylabel("True Label")
ax.set_title("Confusion Matrix")
st.pyplot(fig) # Display the matplotlib figure in Streamlit

# --- Additional visualizations (optional) ---
st.header("Feature Importance")
feature_importances = pd.DataFrame(
    {'feature': [f'feature_{i}' for i in range(X.shape[1])], 'importance': clf.feature_importances_}
)
feature_importances = feature_importances.sort_values('importance', ascending=False)
st.bar_chart(feature_importances.set_index('feature'))
