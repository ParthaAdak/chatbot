import os
import faiss
import numpy as np
import pickle
from embeddings import get_embeddings
from loader import load_project_files
from dotenv import load_dotenv

# ================================
# 🌍 LOAD ENVIRONMENT VARIABLES
# ================================
load_dotenv()  # load from .env in project root

# ================================
# 📁 ENV CONFIGURATIONS (no defaults)
# ================================
PROJECT_ROOT = os.getenv("PROJECT_ROOT")
INDEX_PATH = os.getenv("INDEX_PATH")
METADATA_PATH = os.getenv("METADATA_PATH")
EMBED_DIRS = os.getenv("EMBED_DIRS")

# Validate required environment variables
required_vars = {
    "PROJECT_ROOT": PROJECT_ROOT,
    "INDEX_PATH": INDEX_PATH,
    "METADATA_PATH": METADATA_PATH,
    "EMBED_DIRS": EMBED_DIRS,
}

missing = [k for k, v in required_vars.items() if not v]
if missing:
    raise ValueError(f"❌ Missing environment variables: {', '.join(missing)}. "
                     f"Please set them in your .env file.")

PROJECT_DIRS = [
    os.path.join(PROJECT_ROOT, folder.strip())
    for folder in EMBED_DIRS.split(",")
]

# ================================
# 🧠 MAIN EMBEDDING FUNCTION
# ================================
def embed_and_store():
    os.makedirs(os.path.dirname(INDEX_PATH), exist_ok=True)

    # 🧹 Delete old data
    for path in [INDEX_PATH, METADATA_PATH]:
        if os.path.exists(path):
            os.remove(path)
            print(f"🧹 Deleted old file: {path}")

    embeddings_list = []
    metadata_list = []

    print("📂 Starting to embed all files from project directories...\n")

    all_files = []
    for folder in PROJECT_DIRS:
        print(f"📁 Scanning folder: {folder}")
        all_files.extend(load_project_files(folder))

    if not all_files:
        print("⚠️ No files found in provided directories.")
        return

    # 🧩 Generate embeddings
    for file in all_files:
        file_path = file["path"]
        content = file["content"]

        if not content.strip():
            continue

        print(f"🔍 Embedding file: {file_path}")

        chunks = [content[i:i + 500] for i in range(0, len(content), 500)]
        for i, chunk in enumerate(chunks):
            embedding = get_embeddings(chunk)
            if embedding:
                embeddings_list.append(np.array(embedding, dtype="float32"))
                metadata_list.append({
                    "doc_id": f"{file_path}_chunk_{i}",
                    "path": file_path,
                    "chunk_index": i,
                    "text": chunk
                })

    if not embeddings_list:
        print("❌ No embeddings generated — check your folder path or embedding model.")
        return

    # 🧠 Build and save FAISS index
    embeddings_array = np.stack(embeddings_list)
    dim = embeddings_array.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(embeddings_array)

    faiss.write_index(index, INDEX_PATH)
    with open(METADATA_PATH, "wb") as f:
        pickle.dump(metadata_list, f)

    print(f"\n✅ Embeddings stored successfully!")
    print(f"📦 FAISS index saved to: {INDEX_PATH}")
    print(f"🗂️ Metadata saved to: {METADATA_PATH}")


# ================================
# 🚀 ENTRY POINT
# ================================
if __name__ == "__main__":
    embed_and_store()
