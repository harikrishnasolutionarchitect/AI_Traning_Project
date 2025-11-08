# app.py
import streamlit as st
from PIL import Image
import numpy as np
import tensorflow as tf
from tensorflow.keras.applications.vgg16 import preprocess_input, decode_predictions

# Cache the model to avoid reloading it every time
@st.cache_resource
def load_vgg16_model():
    """Loads the saved Keras model."""
    return tf.keras.models.load_model("vgg16_classifier.h5")

# Load the model
model = load_vgg16_model()

st.title("Deep Learning Image Classifier")
st.write("Upload an image to get a classification from a pre-trained VGG16 model.")

# Create a file uploader widget
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "png"])

if uploaded_file is not None:
    # Display the uploaded image
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image, caption='Uploaded Image', use_column_width=True)
    st.write("")
    st.write("Classifying...")

    # Preprocess the image for the model
    img_resized = image.resize((224, 224))
    img_array = np.asarray(img_resized)
    img_array = np.expand_dims(img_array, axis=0) # Add batch dimension
    img_array = preprocess_input(img_array)

    # Make a prediction
    predictions = model.predict(img_array)
    decoded_predictions = decode_predictions(predictions, top=5)[0]

    # Display the predictions
    st.subheader("Top 5 Predictions")
    for i, (imagenet_id, label, score) in enumerate(decoded_predictions):
        st.write(f"{i + 1}. **{label}**: {score:.2f}%")

