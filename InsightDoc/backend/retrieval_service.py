
import json
import faiss
import numpy as np

from pathlib import Path
from sentence_transformers import SentenceTransformer


# 1. Locate storage directory
storage_dir = Path(__file__).parent / "storage"


# 2. Load FAISS index
index = faiss.read_index(
    str(storage_dir / "faiss_index.index")
)


# 3. Load chunk metadata
with open(
    storage_dir / "chunks.json",
    "r",
    encoding="utf-8"
) as file:
    chunks = json.load(file)


# 4. Load Sentence-BERT model
model = SentenceTransformer("all-MiniLM-L6-v2")


# 5. Create reusable search function
def search_chunks(question, top_k=3):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    # Convert question into embedding
    question_embedding = model.encode(
        [question],
        convert_to_numpy=True
    )

    question_embedding = question_embedding.astype("float32")

    # Normalize question vector
    faiss.normalize_L2(question_embedding)

    # Search relevant chunks
    search_count = min(top_k, index.ntotal)

    scores, indices = index.search(
        question_embedding,
        search_count
    )

    # Prepare results
    results = []

    for rank, (score, idx) in enumerate(
        zip(scores[0], indices[0]),
        start=1
    ):

        if idx == -1:
            continue

        chunk = chunks[int(idx)]

        results.append({
            "rank": rank,
            "chunk_id": chunk["chunk_id"],
            "source_pages": chunk["source_pages"],
            "similarity_score": float(score),
            "text": chunk["text"]
        })

    return results
