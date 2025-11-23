# import google.generativeai as genai
# import os
# from dotenv import load_dotenv

# # Load API key from .env
# load_dotenv()
# GEN_KEY = os.getenv("GOOGLE_API_KEY")
# genai.configure(api_key=GEN_KEY)

# def get_embeddings(text: str):
#     """
#     Generates embeddings for the given text using Gemini's embedding model.
#     Returns a list of floats.
#     """
#     try:
#         response = genai.embed_content(
#             model="models/embedding-001",
#             content=text
#         )
#         return response.embedding  # ✅ updated attribute access
#     except Exception as e:
#         print("Embedding error:", e)
#         return []
from sentence_transformers import SentenceTransformer

# Load local Hugging Face model once
hf_model = SentenceTransformer("all-MiniLM-L6-v2")  # small, fast, works on CPU

def get_embeddings(text: str):
    """
    Generates embeddings for the given text using the local Hugging Face model.
    Returns a list of floats.
    """
    return hf_model.encode(text).tolist()

