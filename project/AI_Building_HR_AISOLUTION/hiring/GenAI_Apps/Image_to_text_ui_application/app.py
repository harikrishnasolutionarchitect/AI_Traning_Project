import streamlit as st
import easyocr
from PIL import Image
import numpy as np
import io

# Set up the Streamlit page configuration
st.set_page_config(
    page_title="Image to Text Converter",
    page_icon="✍️",
    layout="centered",
)


# Set image path
#image_path = "C:\\Users\\hapalakila\\Downloads\\AI_Building\\hr-aichatGPT\\images\\hr-aisolution_logo.jpg"  # Replace with your image path
image_path="C:\\Users\\hapalakila\\Downloads\\AI_Building\\hiring\\GenAI_Apps\\Image_to_text_ui_application\\images\\hr-aisolution_logo.jpg"
image = Image.open(image_path)
st.set_page_config(page_title="HR-AISOLUTIONS-ChatGPT", page_icon=image, layout="wide")
st.sidebar.image(image, use_container_width=True,width='stretch')


# Initialize the EasyOCR reader outside the main function to prevent reloading
# Set GPU to False to use CPU for processing, which is suitable for most users.
@st.cache_resource
def get_reader():
    return easyocr.Reader(['en'], gpu=False)

def main():
    """
    This is the main function for https://hr-aisolutions.com
    It creates the user interface and handles the image-to-text conversion.
    """
    st.title("hr-aisolutions -- Image to Text Converter")
    st.markdown("---")

    # Add a file uploader widget
    uploaded_file = st.file_uploader(
        "**Upload an image**",
        type=["jpg", "jpeg", "png"],
        help="Upload a .jpg, .jpeg, or .png file containing text."
    )

    if uploaded_file is not None:
        # Display the uploaded image
        st.subheader("Uploaded Image")
        with st.container():
            col1, col2 = st.columns([1, 2])
            with col1:
                st.image(uploaded_file, caption="Input Image", use_container_width=True)
            
            with col2:
                st.subheader("Extracted Text")
                with st.spinner("Analyzing image..."):
                    try:
                        # Convert the uploaded file to a format EasyOCR can process
                        image_bytes = uploaded_file.getvalue()
                        image = Image.open(io.BytesIO(image_bytes))
                        
                        # Get the EasyOCR reader
                        reader = get_reader()

                        # Perform OCR on the image
                        results = reader.readtext(np.array(image))
                        
                        # Extract the text and display it
                        if results:
                            extracted_text = " ".join([res[1] for res in results])
                            st.text_area("Result", extracted_text, height=250)
                            st.success("Text extracted successfully!")
                        else:
                            st.info("No text was detected in the uploaded image.")

                    except Exception as e:
                        st.error(f"An error occurred: {e}")
            st.markdown("---")

    else:
        st.info("Please upload an image to begin.")

    # Add a sidebar for more information
    with st.sidebar:
        st.header("About This App")
        st.write(
            "This is ❤️***hr-aisolutions application***❤️ uses for Image Conversion Process to extract Text from Images - any Images like .jpg, .jpeg, .png files."
            "It's a simple, powerful AI Agent tool for converting "
            "visual text into editable, searchable digital text."
        )
        st.write("---")
        st.header("How to Use")
        st.markdown(
            """
            1.  Click the "Browse files" button to upload an image.
            2.  ❤️***hr-aisolutions application***❤️ will automatically process the image for text Extraction .
            3.  The extracted text will appear in the text box on the right.
            """
        )
        st.write("---")
        st.markdown(
            "Built by ❤️***HARIKRISHNA PALAKILA***❤️ for New Artifical Inteligence Company [hr-aisolutions](https://hr-aisolutions.com) Launched on 2025."
        )

if __name__ == "__main__":
    main()
