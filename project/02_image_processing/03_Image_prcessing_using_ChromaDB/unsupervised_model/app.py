import streamlit as st
import chromadb
from chromadb.utils import embedding_functions
try:
    # prefer package-style import when running from project root
    from unsupervised_model.image_embedder import ImageEmbedder
except Exception:
    # fallback to relative/local import when running from inside the folder
    from image_embedder import ImageEmbedder
from PIL import Image
import numpy as np
import uuid

@st.cache_resource
def get_chroma_client():
    """Initializes and caches the ChromaDB client."""
    client = chromadb.Client(
        settings=chromadb.config.Settings(
            persist_directory="./chroma_data", # Stores data locally
            is_persistent=True
        )
    )
    return client

@st.cache_resource
def get_embedding_model():
    """Initializes and caches the image embedding model."""
    return ImageEmbedder()

# --- ChromaDB and Model Initialization ---
client = get_chroma_client()
embedder = get_embedding_model()

# Use a specific embedding function supported by ChromaDB
# For CLIP, the `image_embedder.py` uses Sentence-Transformers, which is compatible.
# We create the collection with no default embedding function to use our custom one.
collection = client.get_or_create_collection(
    name="image_embeddings_collection"
)

# --- Streamlit UI ---
st.title("Unsupervised Image Clustering and Search")
st.markdown("Upload multiple images to find clusters and search for similar images.")

# File uploader for huge images
uploaded_files = st.file_uploader(
    "Choose images to upload (up to 1GB per file)",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

# Process images and store embeddings in ChromaDB
if uploaded_files:
    if st.button("Process Images and Build Database"):
        with st.spinner("Processing and embedding images..."):
            image_embeddings = embedder.process_and_embed(uploaded_files)
            
            # Prepare data for ChromaDB
            ids = [str(uuid.uuid4()) for _ in image_embeddings]
            metadatas = [{"source": file.name} for file in uploaded_files]
            
            # Add embeddings to the ChromaDB collection
            collection.add(
                embeddings=image_embeddings,
                metadatas=metadatas,
                ids=ids
            )
            st.success(f"Successfully processed {len(image_embeddings)} images and added to ChromaDB.")
            st.info("The image database is ready for querying.")
            
# --- Unsupervised Clustering and Search ---
if collection.count() > 0:
    st.header("Search for Similar Images")
    query_image = st.file_uploader(
        "Upload an image to query the database",
        type=["jpg", "jpeg", "png"]
    )
    n_results = st.slider("Number of similar images to retrieve", 1, 10, 3)

    if query_image:
        with st.spinner("Embedding query image..."):
            query_embedding = embedder.process_and_embed([query_image])[0]
        
        with st.spinner("Searching database for similar images..."):
            results = collection.query(
                query_embeddings=[query_embedding.tolist()], # ChromaDB expects a list
                n_results=n_results,
                include=['metadatas']
            )

        st.subheader(f"Top {n_results} Similar Images:")
        
        # Display results
        for metadata in results['metadatas'][0]:
            st.write(f"Source: {metadata['source']}")
            st.image(Image.open(f"images/{metadata['source']}"), caption=metadata['source'])
            
else:
    st.info("Please upload images and build the database first.")

