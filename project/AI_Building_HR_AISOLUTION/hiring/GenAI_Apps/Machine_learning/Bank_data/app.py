import streamlit as st
from textblob import TextBlob
import pandas as pd
import nltk
import spacy

#nltk.download()
nltk.download('punkt')
# Load spaCy model for Named Entity Recognition
# You may need to download it first by running `python -m spacy download en_core_web_sm`
nlp = spacy.load("en_core_web_sm")

# Title of the Streamlit app
st.title("NLP Analysis for Bank Data")
st.markdown("Analyze financial text for sentiment and key entities.")

# Text input for the user
text_input = st.text_area("Enter financial text for analysis:", "Example: The customer complained about a fraudulent transaction of $500 on their card. They are upset and want it resolved quickly.")

if text_input:
    # --- Perform Sentiment Analysis using TextBlob ---
    st.subheader("Sentiment Analysis")
    testimonial = TextBlob(text_input)
    sentiment_polarity = testimonial.sentiment.polarity
    sentiment_subjectivity = testimonial.sentiment.subjectivity

    # Display sentiment scores
    if sentiment_polarity > 0:
        st.success(f"**Overall Sentiment: Positive** (Polarity: {sentiment_polarity:.2f})")
    elif sentiment_polarity < 0:
        st.error(f"**Overall Sentiment: Negative** (Polarity: {sentiment_polarity:.2f})")
    else:
        st.info(f"**Overall Sentiment: Neutral** (Polarity: {sentiment_polarity:.2f})")

    st.write(f"Subjectivity: {sentiment_subjectivity:.2f}")

    # --- Perform Named Entity Recognition (NER) using spaCy ---
    st.subheader("Named Entity Recognition (NER)")
    doc = nlp(text_input)
    
    # Create a DataFrame to display entities
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    if entities:
        df_entities = pd.DataFrame(entities, columns=["Entity", "Type"])
        st.dataframe(df_entities)
    else:
        st.info("No entities found in the text.")

    # --- Display additional NLP features ---
    st.subheader("Additional NLP Insights")
    
    # Tokenization
    st.write("#### Tokenized Sentences:")
    sentences = nltk.sent_tokenize(text_input)
    for i, sent in enumerate(sentences):
        st.write(f"{i+1}. {sent}")

    # Word Frequency (a simple demonstration)
    st.write("#### Most Common Words:")
    words = [word.lower() for word in nltk.word_tokenize(text_input) if word.isalpha()]
    freq_dist = nltk.FreqDist(words)
    st.write(freq_dist.most_common(5))
