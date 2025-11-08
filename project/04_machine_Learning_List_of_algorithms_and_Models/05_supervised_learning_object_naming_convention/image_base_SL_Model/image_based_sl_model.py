import streamlit as st
import pandas as pd
from PIL import Image
import os

# Define the folder containing your images
IMAGE_DIR = 'huge_image_set_folder'
if not os.path.exists(IMAGE_DIR):
    os.makedirs(IMAGE_DIR)
    # Add dummy images for demonstration
    # In a real scenario, you would have your actual images here.

# Function to get a list of images to annotate
def get_images_to_annotate():
    # In a real application, this would fetch images from your active learning queue.
    # For this example, we just list files in a directory.
    all_images = os.listdir(IMAGE_DIR)
    return [img for img in all_images if img.endswith(('.png', '.jpg', '.jpeg'))]

# Function to save annotations
def save_annotation(image_name, label):
    # This function would send the annotation to your database or server.
    # For this example, we append it to a CSV file.
    annotation_file = 'annotations.csv'
    with open(annotation_file, 'a') as f:
        f.write(f"{image_name},{label}\n")
    st.success(f"Annotation saved for {image_name}: {label}")

# Streamlit UI
st.title("Image Annotation for Supervised Learning")
st.write("Review and label the images to improve the model.")

# Get list of images to display
image_list = get_images_to_annotate()
if not image_list:
    st.info("No images to annotate.")
    st.stop()

# Use st.session_state to persist image index across reruns
if 'current_image_index' not in st.session_state:
    st.session_state.current_image_index = 0

# Navigation
col1, col2, col3 = st.columns([1, 6, 1])
with col1:
    if st.button("Previous"):
        st.session_state.current_image_index = max(0, st.session_state.current_image_index - 1)
with col3:
    if st.button("Next"):
        st.session_state.current_image_index = min(len(image_list) - 1, st.session_state.current_image_index + 1)

current_image_name = image_list[st.session_state.current_image_index]
st.write(f"Image {st.session_state.current_image_index + 1}/{len(image_list)}")

# Display the current image
image_path = os.path.join(IMAGE_DIR, current_image_name)
try:
    image = Image.open(image_path)
    with col2:
        st.image(image, caption=current_image_name, use_container_width=True,width='stretch')
except Exception as e:
    st.error(f"Could not load image {current_image_name}: {e}")

# Annotation input
st.subheader("Annotation")
label = st.selectbox("Select a label:", options=['brain', 'body', 'fullbody', 'other','Diwali', 'happy diwali', 'bank balace checking'], index=None)

# Save button
if st.button("Save Annotation"):
    if label:
        save_annotation(current_image_name, label)
        # Move to the next image after saving
        st.session_state.current_image_index = min(len(image_list) - 1, st.session_state.current_image_index + 1)
        st.rerun()
    else:
        st.warning("Please select a label.")

# Display saved annotations
st.subheader("Saved Annotations")
if os.path.exists('annotations.csv'):
    df = pd.read_csv('annotations.csv', header=None, names=['image_name', 'label'])
    st.dataframe(df)
