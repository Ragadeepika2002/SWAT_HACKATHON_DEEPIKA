# embeddings.py
import os
import numpy as np
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

# Use AzureOpenAI for Azure deployment
client = AzureOpenAI(
    api_key=os.getenv("API_KEY"),
    api_version=os.getenv("API_VERSION"),
    azure_endpoint=os.getenv("ENDPOINT")
)

def get_embedding(text):
    return client.embeddings.create(
        input=[text], # Azure expects a list
        model=os.getenv("EMBEDDING_DEPLOYMENT") 
    ).data[0].embedding

def check_similarity(text1, text2):
    e1 = np.array(get_embedding(text1))
    e2 = np.array(get_embedding(text2))
    
    score = np.dot(e1, e2) / (np.linalg.norm(e1) * np.linalg.norm(e2))
    
    return {
        "score": float(score),
        "status": "Aligned" if score > 0.8 else "Mismatch" # Raised threshold to 0.8
    }