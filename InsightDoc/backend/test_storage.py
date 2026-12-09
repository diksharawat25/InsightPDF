import json
import numpy as np
from pathlib import Path


# 1. Locate storage folder
storage_dir = Path(__file__).parent / "storage"

# 2. Load saved embeddings
embeddings = np.load(storage_dir / "embeddings.npy")

# 3. Load saved chunks
with open(
    storage_dir / "chunks.json",
    "r",
    encoding="utf-8"
) as file:
    chunks = json.load(file)


# 4. Display loaded data
print("Embeddings loaded successfully!")
print("Embedding shape:", embeddings.shape)

print("\nChunks loaded successfully!")
print("Total chunks:", len(chunks))

print("\nFirst chunk ID:", chunks[0]["chunk_id"])
print("First chunk pages:", chunks[0]["source_pages"])
print("First chunk text:", chunks[0]["text"][:200])