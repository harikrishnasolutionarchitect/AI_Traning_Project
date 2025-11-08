import streamlit as st
import requests
from PIL import Image
from io import BytesIO

# App title
st.title("Text to Graphic (Image) AI Generator")

# User input for Hugging Face API Token
hf_api_token = st.sidebar.text_input("Enter your Hugging Face API Token", type="password")

# Hugging Face model API URL for Stable Diffusion
API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-xl-base-1.0"

def generate_image(prompt, api_token):
    """Sends a request to the Hugging Face API to generate an image."""
    if not api_token:
        st.warning("Please enter your Hugging Face API token!")
        return None

    headers = {"Authorization": f"Bearer {api_token}"}
    payload = {"inputs": prompt}

    with st.spinner("Generating image... Please wait, this might take a minute."):
        response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code != 200:
        st.error(f"Error: {response.status_code} - {response.content.decode('utf-8')}")
        return None

    # Read the image bytes from the response
    image_bytes = response.content
    image = Image.open(BytesIO(image_bytes))
    return image

# Main app logic
user_prompt = st.text_area("Enter your text prompt to generate a graphic:", "A photo of a futuristic car on Mars")

if st.button("Generate Graphic"):
    if user_prompt and hf_api_token:
        generated_image = generate_image(user_prompt, hf_api_token)
        if generated_image:
            st.image(generated_image, caption="Generated Graphic", use_column_width=True)
            # Optional: Add a download button for the image (requires some additional handling)
    else:
        st.warning("Please enter both a prompt and your HF API token.")

# Information in the sidebar
st.sidebar.info("This app uses a text-to-image AI model from Hugging Face. Get your free API token from the Hugging Face website.")
