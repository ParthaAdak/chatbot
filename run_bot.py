#!/usr/bin/env python3
"""
run_bot.py
--------------
One-command script to initialize embeddings and start the chatbot server.
Run from the root folder:
    python root_script.py [--force] [--skip-embed]
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv

# ================================
# 1️⃣ Load environment variables
# ================================
PROJECT_ROOT = Path(__file__).resolve().parent
ENV_PATH = PROJECT_ROOT / ".env"
if ENV_PATH.exists():
    load_dotenv(dotenv_path=ENV_PATH)

# Required env vars
required_vars = ["PROJECT_ROOT", "EMBED_DIRS", "INDEX_PATH", "METADATA_PATH", "HOST", "PORT"]
missing = [v for v in required_vars if not os.getenv(v)]
if missing:
    print(f"❌ Missing required environment variables: {', '.join(missing)}")
    sys.exit(1)

PROJECT_ROOT = os.getenv("PROJECT_ROOT")
EMBED_DIRS = os.getenv("EMBED_DIRS").split(",")
INDEX_PATH = os.getenv("INDEX_PATH")
METADATA_PATH = os.getenv("METADATA_PATH")
HOST = os.getenv("HOST")
PORT = int(os.getenv("PORT"))
# MAIN_APP_PATH = os.getenv("MAIN_APP_PATH", "app.main:app")

# ================================
# 2️⃣ Import embed_and_store safely
# ================================
try:
    from app.services.embed_and_store import embed_and_store
except ImportError as e:
    print("❌ Failed to import embed_and_store. Check your project structure.")
    print("Error:", e)
    sys.exit(1)

# ================================
# 3️⃣ Command-line flags
# ================================
force_embed = "--force" in sys.argv
skip_embed = "--skip-embed" in sys.argv

# ================================
# 4️⃣ Run embedding step
# ================================
if skip_embed:
    print("⏭ Skipping embedding step (--skip-embed).")
else:
    print("📂 Generating embeddings...")
    try:
        embed_and_store(force=force_embed)
    except Exception as e:
        print("❌ Embedding failed:", e)
        sys.exit(1)

# ================================
# 5️⃣ Start FastAPI server
# ================================
print(f"🚀 Starting chatbot server at {HOST}:{PORT}...")

try:
    import uvicorn
except ImportError:
    print("❌ uvicorn not installed. Install with 'pip install uvicorn'")
    sys.exit(1)

try:
    uvicorn.run(MAIN_APP_PATH, host=HOST, port=PORT, reload=True)
except Exception as e:
    print("❌ Failed to start server:", e)
    sys.exit(1)
