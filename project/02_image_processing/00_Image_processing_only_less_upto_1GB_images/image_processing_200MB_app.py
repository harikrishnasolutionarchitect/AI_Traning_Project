import streamlit as st
import pandas as pd
import io
from PIL import Image
from datetime import datetime

# Import SQLAlchemy's text function for safe queries
from sqlalchemy import text

# ... (Previous code for image processing) ...
def process_image_in_chunks(uploaded_file):
    """Processes large image by reading in chunks to prevent memory issues."""
    try:
        # Read the uploaded file as a byte stream
        img_bytes = io.BytesIO(uploaded_file.getvalue())
        
        # Open the image using Pillow
        with Image.open(img_bytes) as img:
            st.write(f"Original image size: {img.size}")
            
            # Example: Convert image to grayscale and resize
            # For a huge image, you would use a more sophisticated, tiled approach
            with st.spinner("Processing large image..."):
                img_grayscale = img.convert('L')
                
                # Resize (this is an example, real tiled processing would be more complex)
                img_grayscale.thumbnail((1024, 1024))
                
                return img_grayscale

    except Exception as e:
        st.error(f"Error processing image: {e}")
        return None

# Streamlit UI for image upload
st.title("Large Image Processor")
uploaded_file = st.file_uploader("Choose a large image file...", type=["jpg", "png", "tif"])

if uploaded_file is not None:
    st.image(uploaded_file, caption="Original Image", use_column_width=True)
    
    # Process the large image and display the result
    processed_image = process_image_in_chunks(uploaded_file)
    if processed_image:
        st.image(processed_image, caption="Processed Image (Grayscale and Resized)", use_column_width=True)

# Database interaction
conn = st.connection("postgresql", type="sql")

def create_table_if_not_exists():
    """Initializes the metadata table in PostgreSQL."""
    with conn.session as s:
        s.execute(text("""
            CREATE TABLE IF NOT EXISTS image_metadata (
                id SERIAL PRIMARY KEY,
                filename VARCHAR(255) NOT NULL,
                processed_date TIMESTAMP NOT NULL,
                original_width INTEGER,
                original_height INTEGER,
                processed_details TEXT
            );
        """))
        s.commit()
    st.toast("Database table initialized!")

def save_metadata(filename, original_size, processed_details):
    """Saves image processing metadata to the database."""
    with conn.session as s:
        s.execute(
            text("""
                INSERT INTO image_metadata (filename, processed_date, original_width, original_height, processed_details)
                VALUES (:filename, :processed_date, :original_width, :original_height, :processed_details);
            """),
            params={
                "filename": filename,
                "processed_date": datetime.now(),
                "original_width": original_size[0],
                "original_height": original_size[1],
                "processed_details": processed_details
            }
        )
        s.commit()
    st.toast("Metadata saved to database!")

# --- Streamlit UI ---
st.title("Large Image Processor with PostgreSQL")

# Display a button to initialize the database
if st.button("Initialize Database"):
    create_table_if_not_exists()

uploaded_file = st.file_uploader("Choose a large image file...", type=["jpg", "png", "tif"])

if uploaded_file is not None:
    # Use a progress bar for the long-running task
    with st.status("Processing image...", expanded=True) as status:
        status.update(label="Starting image processing...", state="running")
        
        # Simulate heavy processing (replace with your actual deep learning model)
        processed_image = process_image_in_chunks(uploaded_file)
        
        if processed_image:
            status.update(label="Image processed!", state="complete", expanded=False)
            st.image(processed_image, caption="Processed Image", use_column_width=True)
            
            # Get metadata from the original image file
            original_img = Image.open(uploaded_file)
            
            # Save metadata to the database
            save_metadata(
                filename=uploaded_file.name,
                original_size=original_img.size,
                processed_details="Converted to grayscale and resized to 1024x1024."
            )
        else:
            status.update(label="Image processing failed.", state="error")

st.subheader("Image Processing History")

# Cache query results to prevent re-running on every interaction
@st.cache_data(ttl="10m")
def get_metadata():
    return conn.query("SELECT * FROM image_metadata ORDER BY processed_date DESC;")

# Display the image metadata from the database
df = get_metadata()
st.dataframe(df)

