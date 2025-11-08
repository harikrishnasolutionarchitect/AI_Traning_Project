import streamlit as st
import chromadb
from sentence_transformers import SentenceTransformer

# Initialize ChromaDB in-memory client
client = chromadb.Client()

# Create a collection with a specific embedding function
# The default embedding function is Sentence-Transformers
# We will use 'all-MiniLM-L6-v2' for this example
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
collection = client.get_or_create_collection(
    name="my_documents",
)

# Sample documents to be stored in the vector database
documents = [
    "This is harikrishna palakila and I love programming.",
    "The quick brown fox jumps over the lazy dog.",
    "A cat sits on the mat.",
    "An agile fox is quick and agile.",
    "The dog is very lazy.",
    "A feline friend, the cat, loves to nap on soft surfaces."
]

# Generate embeddings for the documents and add them to the collection
ids = [f"doc_{i}" for i in range(len(documents))]
collection.add(
    documents=documents,
    ids=ids
)

# --- Streamlit Interface ---
st.title("Semantic Search with ChromaDB")
st.write("Enter a query to find the most semantically similar documents.")

# User input for the search query
query_text = st.text_input("Enter your search query:")

if query_text:
    # Perform the query using the text input
    with st.spinner("Searching..."):
        results = collection.query(
            query_texts=[query_text],
            n_results=3  # Get the top 3 results
        )

    st.subheader("Search Results:")
    if results['documents'][0]:
        for doc in results['documents'][0]:
            st.success(doc)
    else:
        st.warning("No similar documents found.")

