import streamlit as st
import torch
from torchvision.transforms import functional as F
from PIL import Image
import numpy as np
import cv2
import torchvision
from torchvision.models.detection import fasterrcnn_resnet50_fpn

# Load a model pre-trained on COCO
#model = torchvision.models.detection.fasterrcnn_resnet50_fpn(weights="DEFAULT")
#model = torch.hub.load('pytorch/vision:v0.10.0', 'fasterrcnn_resnet50_fpn', pretrained=True)

# Put the model in evaluation mode
#model.eval()

model = torch.hub.load("pytorch/vision", "resnet18", weights="DEFAULT")

# Load a pre-trained object detection model
# Use a cached resource to avoid reloading the model on every user interaction
@st.cache_resource
def load_model():
    model = torchvision.models.detection.fasterrcnn_resnet50_fpn(weights="DEFAULT")
    model.eval()
    return model

# Function to perform object detection
def detect_objects(model, image, confidence_threshold):
    # Convert PIL Image to PyTorch Tensor
    image_tensor = F.to_tensor(image).unsqueeze(0)
    with torch.no_grad():
        prediction = model(image_tensor)
    
    # Filter predictions based on confidence score
    scores = prediction[0]['scores']
    boxes = prediction[0]['boxes']
    labels = prediction[0]['labels']
    
    # Get the COCO dataset names for labels
    coco_names = torch.hub.load('pytorch/vision:v0.10.0', 'fasterrcnn_resnet50_fpn', pretrained=True).to(torch.device('cpu')).coco_names
    
    # Draw bounding boxes and labels on the image
    image_with_boxes = np.array(image.convert("RGB"))
    for i in range(len(scores)):
        if scores[i] > confidence_threshold:
            box = boxes[i].tolist()
            label = coco_names[labels[i].item()]
            image_with_boxes = cv2.rectangle(image_with_boxes, (int(box[0]), int(box[1])), (int(box[2]), int(box[3])), (255, 0, 0), 2)
            image_with_boxes = cv2.putText(image_with_boxes, f'{label}: {scores[i]:.2f}', (int(box[0]), int(box[1]-5)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1, cv2.LINE_AA)
            
    return image_with_boxes

### Streamlit app interface
st.title("Object Detection Tool")
st.write("Upload an image to detect objects using a pre-trained model.")

# File uploader
uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "png", "jpeg"])

# Sidebar for configuration
st.sidebar.title("Configuration")
confidence = st.sidebar.slider("Confidence Threshold", min_value=0.0, max_value=1.0, value=0.5, step=0.05)

if uploaded_file is not None:
    # Read image file
    image = Image.open(uploaded_file)
    st.image(image, caption='Uploaded Image', use_container_width=True)
    
    st.subheader("Processing...")
    
    # Load the model
    model = load_model()
    
    # Perform object detection
    detected_image = detect_objects(model, image, confidence)
    
    st.subheader("Detected Objects")
    st.image(detected_image, caption='Detected Objects', use_container_width=True)
else:
    st.write("Please upload an image to begin.")

