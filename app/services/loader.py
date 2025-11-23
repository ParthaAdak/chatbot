import os
from typing import List, Dict

def load_project_files(
    folder_path: str, 
    exts: List[str] = [".js", ".jsx", ".ts", ".tsx", ".py", ".html", ".css", ".scss", ".json"],
    ignore_dirs: List[str] = ["node_modules", ".git", "dist", ".next", "out", "__pycache__"]
) -> List[Dict[str, str]]:
    """
    Recursively loads files from a folder, filtering by extension and skipping ignored directories.

    Args:
        folder_path (str): Root folder to scan.
        exts (List[str], optional): File extensions to include.
        ignore_dirs (List[str], optional): Subdirectories to skip.

    Returns:
        List[Dict[str, str]]: List of dictionaries with 'path' and 'content' for each file.
    """
    files = []

    for root, dirs, filenames in os.walk(folder_path):
        # Skip unwanted directories
        dirs[:] = [d for d in dirs if d not in ignore_dirs]

        for file in filenames:
            # Skip environment files
            if file in [".env", ".env.local", ".env.production", ".env.development"]:
                continue

            if any(file.lower().endswith(ext.lower()) for ext in exts):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                        if content.strip():  # Skip empty files
                            files.append({
                                "path": file_path,
                                "content": content
                            })
                except Exception as e:
                    print(f"⚠️ Error reading {file_path}: {e}")

    print(f"📦 Loaded {len(files)} files from {folder_path}")
    return files
