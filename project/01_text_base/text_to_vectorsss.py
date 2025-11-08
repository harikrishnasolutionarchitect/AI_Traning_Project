#import streamlit as st
from sentence_transformers import SentenceTransformer
import numpy as np

# Use Streamlit's caching to avoid reloading the model every time
@st.cache_resource
def get_sentence_transformer_model():
    """Loads a Sentence Transformer model from the cache."""
    return SentenceTransformer('all-MiniLM-L6-v2')

# Load the pre-trained model
model = get_sentence_transformer_model()

st.title("Single Word to Vector Converter")
st.write("Enter a word below to see its vector representation.")

# Create a text input for the user to type a word
word_input = st.text_input("Enter a word", "hello")

# Ensure there is input before processing
if word_input:
    # Encode the word into a vector
    vector = model.encode(word_input)

    st.subheader("Word Vector")

    # Display the vector as a NumPy array
    st.write(vector)

    # Optionally, you can show the dimensions of the vector
    st.write(f"Vector dimensions: {vector.shape[0]}")

    # You can also visualize the vector using a bar chart for a simple representation
    st.subheader("Vector Visualization")
    st.bar_chart(vector)
else:
    st.write("Please enter a word to convert.")
