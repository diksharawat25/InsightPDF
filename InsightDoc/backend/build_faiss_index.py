
import numpy as np
import faiss
from pathlib import Path


def build_faiss_index():


    storage_dir = Path(__file__).resolve().parent / "storage"


    embedding_path = storage_dir / "embeddings.npy"

    if not embedding_path.exists():
        raise FileNotFoundError("Embeddings file not found.")

    embeddings = np.load(embedding_path)

    if embeddings.ndim != 2 or embeddings.shape[0] == 0:
        raise ValueError("Invalid or empty embeddings.")

    embeddings = embeddings.astype("float32")


    faiss.normalize_L2(embeddings)

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)
                                              
    index_path = storage_dir / "faiss_index.index"

    faiss.write_index(index, str(index_path))

    print("FAISS index created successfully!")
    print("Total vectors:", index.ntotal)
    print("Vector dimensions:", dimension)
    print("Index saved at:", index_path)

    return {
        "total_vectors": index.ntotal,
        "vector_dimensions": dimension,
        "message": "FAISS index created successfully."
    }


if __name__ == "__main__":
    result = build_faiss_index()
    print("\nResult:", result)
