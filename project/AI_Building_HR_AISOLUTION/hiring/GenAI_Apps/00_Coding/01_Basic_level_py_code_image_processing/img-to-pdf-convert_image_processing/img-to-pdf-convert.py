import streamlit as st
from PIL import Image
from io import BytesIO

st.set_page_config(layout="centered", page_title="HR-AISOLUTION -->> JPG to PDF Converter <<---")
st.title("JPG to PDF Converter FOR HR-AISOLUTION")
st.write("Upload one or more JPG images and convert them into a single PDF file.")

# Define your custom save directory
#SAVE_DIR = "C:\\Users\\hapalakila\\Downloads\\generated_pdfs"

#def create_save_directory():
#    """Create the save directory if it doesn't exist."""
#    Path(SAVE_DIR).mkdir(exist_ok=True)

# Create a file uploader widget that accepts multiple JPG files
uploaded_files = st.file_uploader(
    "Choose JPG files", type=["jpg", "jpeg"], accept_multiple_files=True
)

if uploaded_files:
    # Use a button to trigger the conversion
    if st.button("Create PDF"):
        # Check if any files were uploaded
        if not uploaded_files:
            st.warning("Please upload one or more JPG files.")
        else:
            # Create a list to hold the image objects
            images = []
            
            # Loop through the uploaded files
            for file in uploaded_files:
                try:
                    # Open the image file using BytesIO to handle the in-memory data
                    img = Image.open(BytesIO(file.getvalue()))
                    
                    # Convert to 'RGB' mode if the image has an alpha channel (like some PNGs might)
                    if img.mode == "RGBA":
                        img = img.convert("RGB")
                    images.append(img)
                except Exception as e:
                    st.error(f"Error processing {file.name}: {e}")
            
            if images:
                # Create an in-memory buffer to save the PDF
                pdf_buffer = BytesIO()

                # Get the first image to start saving the PDF
                images[0].save(
                    pdf_buffer, 
                    "PDF", 
                    save_all=True, 
                    append_images=images[1:] # Append the rest of the images
                )
                
                # Move the buffer's cursor to the beginning
                pdf_buffer.seek(0)

                # Create a download button for the generated PDF
                st.success("PDF created successfully!")
                st.download_button(
                    label="Download PDF",
                    data=pdf_buffer,
                    file_name="HR-AISOLUTIONS-Converted_Images.pdf",
                    mime="application/pdf"
                )

#create_save_directory() 