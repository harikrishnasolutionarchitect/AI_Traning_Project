import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer

st.title("Text to Vector with CountVectorizer")

# Get text input from the user
user_text = st.text_area("Enter your text here:")

if st.button("Convert to Vector"):
    if user_text:
        # Create a CountVectorizer object
        vectorizer = CountVectorizer()

        # Fit and transform the text to a vector
        vector = vectorizer.fit_transform([user_text]).toarray()

        st.success("Text converted to vector!")
        st.write("Vector Representation:")
        st.write(vector)
        st.write("Feature Names:")
        st.write(vectorizer.get_feature_names_out())
    else:
        st.warning("Please enter some text.")

