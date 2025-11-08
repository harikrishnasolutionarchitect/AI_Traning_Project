import streamlit as st
import pandas as pd
import nltk
from nltk.sentiment import SentimentIntensityAnalyzer
import plotly.express as px

# Download NLTK data if not already present
nltk.download('vader_lexicon')

# --- Helper Functions ---
@st.cache_data
def load_data():
    """Load and return sample customer feedback data."""
    data = {
        'review': [
            "The customer service was excellent and the new clothing line is fantastic!",
            "I am very disappointed with my purchase. The quality is terrible.",
            "Neutral experience, nothing special to mention.",
            "Love the new store layout and variety of products.",
            "It was a decent experience, but the checkout process was very slow.",
            "Great deals, but the fitting rooms were a mess."
        ]
    }
    return pd.DataFrame(data)

@st.cache_data
def perform_sentiment_analysis(df):
    """Analyze the sentiment of each review using NLTK's VADER."""
    sia = SentimentIntensityAnalyzer()
    df['sentiment_score'] = df['review'].apply(lambda review: sia.polarity_scores(review)['compound'])
    df['sentiment'] = df['sentiment_score'].apply(
        lambda score: 'Positive' if score > 0.05 else ('Negative' if score < -0.05 else 'Neutral')
    )
    return df

# --- Streamlit App UI ---
st.set_page_config(page_title="Shopping Mall NLP Dashboard", layout="wide")

st.title("🛍️ Shopping Mall Purchase Data Analysis")
st.markdown("### Analyzing customer sentiment from reviews")

# Load and analyze data
feedback_df = load_data()
analyzed_df = perform_sentiment_analysis(feedback_df)

# Sidebar for controls
st.sidebar.header("Filter Options")
selected_sentiment = st.sidebar.multiselect(
    "Select Sentiment",
    options=['Positive', 'Negative', 'Neutral'],
    default=['Positive', 'Negative', 'Neutral']
)

# Filter data based on user selection
filtered_df = analyzed_df[analyzed_df['sentiment'].isin(selected_sentiment)]

# --- Display Results ---
st.subheader("Customer Feedback Table")
st.dataframe(filtered_df)

# --- Visualizations ---
st.subheader("Sentiment Distribution")
sentiment_counts = filtered_df['sentiment'].value_counts().reset_index()
sentiment_counts.columns = ['sentiment', 'count']

fig_sentiment = px.bar(
    sentiment_counts,
    x='sentiment',
    y='count',
    color='sentiment',
    color_discrete_map={'Positive': 'green', 'Negative': 'red', 'Neutral': 'blue'},
    title="Count of Reviews by Sentiment"
)
st.plotly_chart(fig_sentiment, use_container_width=True)

# Example of potential deeper NLP insights
st.subheader("Next Steps for Deeper NLP Analysis")
st.markdown("""
Expanding this application could involve:
- **Keyword Extraction:** Identify the most frequently mentioned keywords in positive and negative reviews.
- **Topic Modeling:** Discover underlying topics of discussion from a large corpus of reviews.
- **Product Matching:** Apply NLP to product descriptions to identify similar items across different sales records.
- **Predictive Analytics:** Use customer feedback to predict future sales trends or customer churn.
""")
