import streamlit as st
from sentence_transformers import SentenceTransformer

st.title("Text to Semantic Vector")

# Load a pre-trained model. This will be cached for efficiency.
@st.cache_resource
def load_model():
    return SentenceTransformer('all-MiniLM-L6-v2')

model = load_model()

# Get text input from the user
user_text = st.text_area("Enter your text here:")

if st.button("Generate Embedding"):
    if user_text:
        # Encode the text into a vector
        embedding = model.encode(user_text)

        st.success("Text converted to semantic vector!")
        st.write("Embedding (first 20 dimensions):")
        st.write(embedding[:50])  # Display first 50 dimensions for brevity
        st.write(f"Vector size: {len(embedding)}")
    else:
        st.warning("Please enter some text.")
