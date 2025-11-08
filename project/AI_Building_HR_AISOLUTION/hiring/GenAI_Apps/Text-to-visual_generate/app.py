import streamlit as st
import torch
from diffusers import StableDiffusionPipeline
from PIL import Image
from io import BytesIO

# --- Configuration ---
MODEL_NAME = "CompVis/stable-diffusion-v1-4"
# Using a less demanding model for demonstration.
# For higher quality, you might use a more recent model like stabilityai/stable-diffusion-2-1.

# --- Backend: Model Loading and Generation ---
@st.cache_resource(show_spinner=False)
def load_model():
    """Loads the Stable Diffusion model and caches it to avoid reloading."""
    with st.spinner("Loading model... This may take a moment."):
        # Load the pipeline from Hugging Face Hub
        pipe = StableDiffusionPipeline.from_pretrained(MODEL_NAME, torch_dtype=torch.float16)
        # Move the model to the GPU for faster inference if available
        if torch.cuda.is_available():
            pipe = pipe.to("cuda")
        return pipe

def generate_image(pipe, prompt):
    """Generates an image from a text prompt."""
    if not prompt:
        return None
    
    with st.spinner("Generating image..."):
        # The `autocast` context manager is used to automatically convert tensor types for mixed-precision training.
        with torch.autocast("cuda"):
            image = pipe(prompt).images[0]
        return image

# --- Frontend: Streamlit App UI ---
def main():
    """Defines the Streamlit user interface."""
    st.set_page_config(page_title="Text-to-Image Generator", page_icon="🖼️", layout="centered")
    
    st.title("🖼️ Text-to-Image Generator")
    st.write("Enter a text prompt below and click 'Generate' to create an image.")
    
    # Text input for the user's prompt
    user_prompt = st.text_input(
        "Enter your prompt:",
        placeholder="A fantasy landscape of a floating city in the sky..."
    )
    
    # Button to trigger image generation
    if st.button("Generate Image"):
        if user_prompt:
            # Load the model
            pipe = load_model()
            
            # Generate the image
            generated_image = generate_image(pipe, user_prompt)
            
            if generated_image:
                st.subheader("Generated Image:")
                st.image(generated_image, caption=user_prompt)
                
                # Add a download button for the generated image
                buf = BytesIO()
                generated_image.save(buf, format="PNG")
                byte_im = buf.getvalue()
                
                st.download_button(
                    label="Download Image",
                    data=byte_im,
                    file_name="generated_image.png",
                    mime="image/png"
                )
        else:
            st.warning("Please enter a prompt to generate an image.")

if __name__ == "__main__":
    # Load the model once at startup to improve performance on subsequent interactions
    # st.session_state is used here to avoid reloading the model on every rerun.
    if 'pipeline' not in st.session_state:
        st.session_state.pipeline = load_model()
        
    main()
