import streamlit as st
import pymongo
from pymongo.mongo_client import MongoClient
from gridfs import GridFS
from PIL import Image
import io
import cv2
import numpy as np
from sklearn.cluster import MiniBatchKMeans

# # --- MongoDB Connection Setup ---
# @st.cache_resource
# def get_mongodb_client():
#     """Establishes and caches a connection to MongoDB."""
#     try:
#         uri = st.secrets["mongo_uri"]
#         client = MongoClient(uri)
#         return client
#     except Exception as e:
#         st.error(f"Could not connect to MongoDB: {e}")
#         return None

# client = get_mongodb_client()
# if client:
#     db = client["image_database"]  # Use your database name
#     fs = GridFS(db)
# else:
#     st.stop()

# --- Unsupervised Learning Function (MiniBatchKMeans) ---
def process_with_unsupervised_learning(image_bytes, n_clusters=8):
    """
    Processes a huge image using MiniBatchKMeans for color quantization.
    
    MiniBatchKMeans is used to handle large datasets more efficiently than
    standard KMeans, making it suitable for huge images.
    """
    # Convert image bytes to a numpy array for processing
    image_np = np.array(Image.open(io.BytesIO(image_bytes)))
    h, w, c = image_np.shape
    
    # Reshape the image into a 2D array of pixels
    pixel_data = image_np.reshape((h * w, c))

    with st.spinner("Applying unsupervised learning..."):
        kmeans = MiniBatchKMeans(n_clusters=n_clusters, random_state=0, n_init="auto")
        kmeans.fit(pixel_data)
        
        # Get the cluster centers (new colors)
        quantized_colors = kmeans.cluster_centers_.astype(int)
        
        # Replace each pixel with its cluster center's color
        labels = kmeans.predict(pixel_data)
        quantized_image = quantized_colors[labels].reshape(h, w, c)
        
        return Image.fromarray(quantized_image.astype('uint8'))

# --- GridFS Helper Functions ---
def save_image_to_db(uploaded_file, filename):
    """Saves a huge image to MongoDB using GridFS."""
    file_id = fs.put(uploaded_file.getvalue(), filename=filename, content_type=uploaded_file.type)
    return file_id

def load_image_from_db(filename):
    """Loads a huge image from MongoDB using GridFS."""
    file_info = db.fs.files.find_one({"filename": filename})
    if file_info:
        file_data = fs.get(file_info["_id"]).read()
        return file_data
    return None

# --- Streamlit App UI ---
st.title("Huge Image Unsupervised Learning App")
st.write("Upload a large image, and the app will perform color quantization using MiniBatchKMeans.")

with st.sidebar:
    st.header("Upload Image")
    uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png"])
    n_clusters = st.slider("Number of Clusters (k)", 2, 64, 8)
    process_button = st.button("Process Image")

if uploaded_file and process_button:
    st.subheader("Original Image")
    st.image(uploaded_file, use_column_width=True)

    # Save the original image to MongoDB
    filename = uploaded_file.name
    try:
        with st.spinner("Saving original image to MongoDB..."):
            save_image_to_db(uploaded_file, filename)
        st.success(f"Image '{filename}' saved to MongoDB.")
    except Exception as e:
        st.error(f"Error saving image to DB: {e}")

    # Load the image from MongoDB and process it
    try:
        with st.spinner("Loading image from MongoDB for processing..."):
            image_bytes = load_image_from_db(filename)
        
        # Perform unsupervised learning
        processed_pil_image = process_with_unsupervised_learning(image_bytes, n_clusters)
        
        st.subheader("Processed Image (Color Quantized)")
        st.image(processed_pil_image, use_column_width=True)
        
    except Exception as e:
        st.error(f"Error processing image: {e}")

    # Option to save the processed image
    if st.button("Save Processed Image"):
        processed_filename = f"processed_{filename}"
        img_byte_arr = io.BytesIO()
        processed_pil_image.save(img_byte_arr, format=processed_pil_image.format)
        img_byte_arr.seek(0)
        
        try:
            with st.spinner("Saving processed image to MongoDB..."):
                fs.put(img_byte_arr.getvalue(), filename=processed_filename)
            st.success(f"Processed image '{processed_filename}' saved to MongoDB.")
        except Exception as e:
            st.error(f"Error saving processed image to DB: {e}")

st.subheader("Previously Processed Images")
# Display a list of saved images from MongoDB
try:
    image_list = list(db.fs.files.find({}, {"filename": 1}).distinct("filename"))
    if image_list:
        selected_image = st.selectbox("Select a processed image to view", image_list)
        if selected_image:
            image_bytes = load_image_from_db(selected_image)
            st.image(image_bytes, caption=selected_image, use_column_width=True)
    else:
        st.info("No images have been processed yet.")
except Exception as e:
    st.error(f"Error fetching image list from DB: {e}")
