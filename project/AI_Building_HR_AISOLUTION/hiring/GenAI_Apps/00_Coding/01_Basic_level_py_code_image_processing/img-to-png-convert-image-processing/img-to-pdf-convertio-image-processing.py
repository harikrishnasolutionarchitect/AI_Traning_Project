import streamlit as st
from PIL import Image
import io

# App Title and Description
st.title("hr_aisoltuion -->> JPG to PNG Converter")
st.write("Upload a JPG image to convert it to a PNG file for hr_aisoltuion.")

# File Uploader widget
uploaded_file = st.file_uploader("Choose a JPG file", type=["jpg", "jpeg"])

if uploaded_file is not None:
    # Display the uploaded image
    st.image(uploaded_file, caption="Uploaded JPG Image", use_container_width=True)
    
    # Use Pillow to open the image
    img = Image.open(uploaded_file)
    
    # Create an in-memory buffer to save the new image
    png_image_buffer = io.BytesIO()
    
    # Convert and save the image to the buffer in PNG format
    img.save(png_image_buffer, format="PNG")
    
    # Create a download button for the converted image
    st.download_button(
        label="Download PNG Image for hr_aisoltuion",
        data=png_image_buffer.getvalue(),
        file_name="hr_aisoltuion_convert_image.png",
        mime="image/png"
    )
