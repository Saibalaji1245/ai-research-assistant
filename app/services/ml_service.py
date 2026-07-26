import tensorflow as tf
import numpy as np
import pickle
import os
from langchain_openai import OpenAIEmbeddings

class MLService:
    def __init__(self):
        self.model_path = "data/models/document_classifier.h5"
        self.categories_path = "data/models/categories.pkl"
        self.embeddings = OpenAIEmbeddings()
        
        if os.path.exists(self.model_path):
            self.model = tf.keras.models.load_all_models(self.model_path) # Simplified, usually load_model
            self.model = tf.keras.models.load_model(self.model_path)
        else:
            self.model = None
            
        if os.path.exists(self.categories_path):
            with open(self.categories_path, "rb") as f:
                self.categories = pickle.load(f)
        else:
            self.categories = []

    def classify_document(self, text: str):
        if not self.model or not self.categories:
            return "Unclassified (Model not loaded)"
            
        # 1. Generate embedding for the text
        embedding = self.embeddings.embed_query(text[:5000]) # Use first 5000 chars
        
        # 2. Predict
        prediction = self.model.predict(np.array([embedding]))
        category_index = np.argmax(prediction)
        
        return self.categories[category_index]
