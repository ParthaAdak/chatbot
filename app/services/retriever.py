import os
import pickle
import numpy as np
from app.services.embeddings import get_embeddings

# Try to import faiss; allow startup without it (e.g., local dev without index)
try:
    import faiss  # type: ignore
    _faiss_available = True
except Exception:
    faiss = None  # type: ignore
    _faiss_available = False

# Paths to FAISS index and metadata
# Paths to FAISS index and metadata
INDEX_PATH = "app/db/faiss_index.index"
METADATA_PATH = "app/db/faiss_metadata.pkl"


# Load FAISS index and metadata once (guarded)
index = None
metadata_list = []

if _faiss_available and os.path.exists(INDEX_PATH) and os.path.exists(METADATA_PATH):
    try:
        index = faiss.read_index(INDEX_PATH)  # type: ignore
        with open(METADATA_PATH, "rb") as f:
            metadata_list = pickle.load(f)
    except Exception:
        index = None
        metadata_list = []

def retrieve_relevant_code(query: str, top_k=3):
    """
    Returns the top_k most relevant code chunks for the given query.
    """
    # If retrieval backend not available, return empty context gracefully
    if index is None or not metadata_list:
        return []

    # Generate embedding for the query
    query_embedding = get_embeddings(query)
    if not query_embedding:
        return []

    query_vector = np.array([query_embedding], dtype="float32")

    # Search FAISS index
    distances, indices = index.search(query_vector, top_k)  # type: ignore

    # Retrieve corresponding code chunks from metadata
    results = []
    for idx in indices[0]:
        if idx < len(metadata_list):
            results.append(metadata_list[idx]["text"])

    return results

# Example usage
if __name__ == "__main__":
    query = "How to create an item in React"
    top_chunks = retrieve_relevant_code(query, top_k=3)
    for i, chunk in enumerate(top_chunks):
        print(f"--- Chunk {i+1} ---")
        print(chunk)
        print()
