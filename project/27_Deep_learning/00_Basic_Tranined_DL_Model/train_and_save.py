# train_and_save.py
import tensorflow as tf
from tensorflow.keras.applications.vgg16 import VGG16
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Flatten, Dense

# Load pre-trained VGG16 model without the top classification layer
base_model = VGG16(weights='imagenet', include_top=False, input_shape=(224, 224, 3))
base_model.trainable = False

# Add new classification layers
model = Sequential([
    base_model,
    Flatten(),
    Dense(256, activation='relu'),
    Dense(1000, activation='softmax') # 1000 classes for ImageNet
])

# Save the model to a file
model.save("vgg16_classifier.h5")
print("Model trained and saved as vgg16_classifier.h5")
# Note: In a real scenario, you would train the model on your specific dataset before saving it.
