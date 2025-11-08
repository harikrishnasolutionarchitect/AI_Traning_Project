import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps
import numpy as np

# Cache the model loading for efficiency
@st.cache_resource
def load_model():
    """Loads the pre-trained TensorFlow model."""
    model = tf.keras.models.load_model('mnist_model.h5')
    return model

# Function to preprocess the image for the model
def preprocess_image(image_data):
    """Converts and resizes image data for model prediction."""
    # Convert image to grayscale and resize to 28x28
    img = Image.open(image_data).convert("L")
    img = ImageOps.invert(img) # Invert colors as MNIST is white on black
    img = img.resize((28, 28))
    img_array = np.array(img)
    # Normalize pixel values and add batch dimension
    img_array = img_array / 255.0
    img_array = np.expand_dims(img_array, (0, -1))
    return img_array

# --- Streamlit App Interface ---
st.title("MNIST Digit Classifier")
st.header("Upload an image of a handwritten digit")

# Load the model once
model = load_model()

uploaded_file = st.file_uploader("Choose a PNG or JPG file", type=["png", "jpg"])

if uploaded_file is not None:
    # Display the uploaded image
    st.image(uploaded_file, caption="Uploaded Image", use_container_width=True,width='stretch')

    # Preprocess and predict
    preprocessed_img = preprocess_image(uploaded_file)
    prediction = model.predict(preprocessed_img)
    predicted_class = np.argmax(prediction)

    st.subheader(f"Prediction: {predicted_class}")
    st.markdown("---")
    st.subheader("Prediction Probabilities")
    
    # Display a bar chart of probabilities
    st.bar_chart(prediction.flatten())

else:
    st.info("Awaiting image upload...")

