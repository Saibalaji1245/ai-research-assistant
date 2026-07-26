import tensorflow as tf
from tensorflow.keras import layers
import numpy as np
import os
import pickle

# Define categories
CATEGORIES = [
    "Artificial Intelligence",
    "Machine Learning",
    "Computer Vision",
    "Natural Language Processing",
    "Robotics",
    "Cyber Security",
    "Cloud Computing"
]

def create_synthetic_data():
    # Simple synthetic data for demonstration
    # In a real scenario, this would be embeddings of document text
    num_samples = 1000
    embedding_dim = 1536 # Matching OpenAI embedding dimension
    
    X = np.random.rand(num_samples, embedding_dim).astype(np.float32)
    y = np.random.randint(0, len(CATEGORIES), num_samples)
    
    return X, y

def train_model():
    X, y = create_synthetic_data()
    
    model = tf.keras.Sequential([
        layers.Dense(512, activation='relu', input_shape=(1536,)),
        layers.Dropout(0.2),
        layers.Dense(256, activation='relu'),
        layers.Dropout(0.2),
        layers.Dense(len(CATEGORIES), activation='softmax')
    ])
    
    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    model.fit(X, y, epochs=5, batch_size=32, validation_split=0.2)
    
    # Save the model
    model_path = "data/models/document_classifier.h5"
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    model.save(model_path)
    
    # Save categories
    with open("data/models/categories.pkl", "wb") as f:
        pickle.dump(CATEGORIES, f)
    
    print(f"Model trained and saved to {model_path}")

if __name__ == "__main__":
    train_model()
