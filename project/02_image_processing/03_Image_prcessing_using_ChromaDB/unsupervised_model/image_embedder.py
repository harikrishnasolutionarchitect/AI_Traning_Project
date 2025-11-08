import os
import io
import numpy as np
from PIL import Image
from sentence_transformers import SentenceTransformer
from tqdm import tqdm

class ImageEmbedder:
    """
    Handles image embedding using a pre-trained SentenceTransformer model (ViT-B-32).
    """
    def __init__(self):
        # Load the pre-trained SentenceTransformer model for image embeddings
        # This is an unsupervised approach for feature extraction.
        # Use a model that can process images, like a vision transformer.
        self.model = SentenceTransformer('clip-ViT-B-32')

    def process_and_embed(self, image_data_list):
        """
        Processes a list of image file objects and returns their embeddings.
        Args:
            image_data_list (list): A list of file objects from st.file_uploader.
        Returns:
            list: A list of NumPy arrays, where each array is an image embedding.
        """
        embeddings = []
        # Use a progress bar for large datasets
        for image_data in tqdm(image_data_list, desc="Processing images"):
            # Use Pillow to handle image data from in-memory byte streams
            with Image.open(io.BytesIO(image_data.read())) as img:
                # Resize large images to prevent out-of-memory errors
                img.thumbnail((512, 512), Image.Resampling.LANCZOS)
                embeddings.append(self.model.encode(img))
        return embeddings

