import pickle
import os

METADATA_PATH = "app/db/faiss_metadata.pkl"

if os.path.exists(METADATA_PATH):
    with open(METADATA_PATH, "rb") as f:
        metadata = pickle.load(f)

    # Get all unique file paths that were embedded
    embedded_files = sorted(set(item["path"] for item in metadata))
    
    print("✅ Embedded files:")
    for file_path in embedded_files:
        print("-", file_path)

    print(f"\n📦 Total chunks stored: {len(metadata)}")
else:
    print("⚠️ No metadata file found. Have you embedded your project yet?")
