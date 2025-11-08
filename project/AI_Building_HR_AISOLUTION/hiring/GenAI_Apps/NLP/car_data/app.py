import streamlit as st
import pandas as pd
from textblob import TextBlob
import plotly.express as px

# Sample data for demonstration. In a real application, you would load this from a file.
@st.cache_data
def load_data():
    data = {'car_model': ['Toyota Camry', 'Honda Civic', 'Ford F-150', 'Tesla Model 3', 'BMW 3 Series'],
            'customer_review': [
                "The Toyota Camry is a very reliable car. I love its fuel efficiency.",
                "My Honda Civic is great for commuting, but the interior feels a bit cheap.",
                "I am extremely happy with my Ford F-150. It's powerful and spacious.",
                "The Tesla Model 3 has amazing tech, but the price is a bit high for what it offers.",
                "The BMW 3 Series is a fantastic driving machine, but the maintenance costs are a nightmare."
            ]}
    return pd.DataFrame(data)

def analyze_sentiment(text):
    """Analyzes the sentiment of a given text and returns 'Positive', 'Neutral', or 'Negative'."""
    analysis = TextBlob(text)
    if analysis.sentiment.polarity > 0:
        return 'Positive'
    elif analysis.sentiment.polarity < 0:
        return 'Negative'
    else:
        return 'Neutral'

# --- Streamlit App ---
st.title("NLP Analysis of Car Sales Reviews")
st.write("This app analyzes customer reviews for sentiment to help understand buyer perception.")

# Load data
df = load_data()

# Perform sentiment analysis
df['sentiment'] = df['customer_review'].apply(analyze_sentiment)

st.subheader("Customer Reviews with Sentiment")
st.dataframe(df)

# --- Visualizations ---
st.subheader("Sentiment Distribution")
sentiment_counts = df['sentiment'].value_counts().reset_index()
sentiment_counts.columns = ['Sentiment', 'Count']
fig = px.bar(sentiment_counts, x='Sentiment', y='Count', 
             color='Sentiment', title='Distribution of Sentiments')
st.plotly_chart(fig)

st.subheader("Filter and Explore Reviews")
selected_car = st.selectbox("Select a car model to view reviews:", df['car_model'].unique())
filtered_reviews = df[df['car_model'] == selected_car]
for index, row in filtered_reviews.iterrows():
    st.info(f"**Review:** {row['customer_review']} \n**Sentiment:** {row['sentiment']}")

# --- More Advanced NLP (Optional) ---
st.subheader("Interactive Sentiment Analysis on Custom Text")
user_input = st.text_area("Enter a customer review here:", "This car is absolutely amazing! The features are top-notch.")
if st.button("Analyze Sentiment"):
    custom_sentiment = analyze_sentiment(user_input)
    st.success(f"The sentiment of your text is: **{custom_sentiment}**")
