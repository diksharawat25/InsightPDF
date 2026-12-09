import numpy as np
import faiss
from pathlib import Path


# 1. Locate storage directory
storage_dir = Path(__file__).resolve().parent / "storage"

# 2. Load saved embeddings
embeddings = np.load(storage_dir / "embeddings.npy")

# 3. Convert embeddings to float32
embeddings = embeddings.astype("float32")

# 4. Normalize vectors:Har vector ko unit length mein normalize karta hai
faiss.normalize_L2(embeddings)

# 5. Get embedding dimensions
dimension = embeddings.shape[1]

# 6. Create FAISS index
index = faiss.IndexFlatIP(dimension)

# 7. Add embeddings to index
index.add(embeddings)

# 8. Save FAISS index
index_path = storage_dir / "faiss_index.index"

faiss.write_index(index, str(index_path))

# 9. Display information
print("FAISS index created successfully!")
print("Total vectors:", index.ntotal)
print("Vector dimensions:", dimension)
print("Index saved at:", index_path)