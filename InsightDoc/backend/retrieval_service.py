
import json
import faiss
import numpy as np

from pathlib import Path
from sentence_transformers import SentenceTransformer


storage_dir = Path(__file__).resolve().parent / "storage"


model = SentenceTransformer("all-MiniLM-L6-v2")


def search_chunks(question, top_k=3):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question cannot be empty.")

    if not isinstance(top_k, int) or top_k < 1:
        raise ValueError("top_k must be at least 1.")

    index_path = storage_dir / "faiss_index.index"
    chunks_path = storage_dir / "chunks.json"

    if not index_path.exists() or not chunks_path.exists():
        raise FileNotFoundError(
            "FAISS index or chunks file not found. "
            "Please upload and process a PDF first."
        )

    index = faiss.read_index(str(index_path))

    with open(chunks_path, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    if index.ntotal == 0 or not chunks:
        return []

    if index.ntotal != len(chunks):
        raise ValueError("FAISS index and chunks count do not match.")

    question_embedding = model.encode(
        [question],
        convert_to_numpy=True
    )

    question_embedding = question_embedding.astype("float32")

    faiss.normalize_L2(question_embedding)

    search_count = min(top_k, index.ntotal)

    scores, indices = index.search(
        question_embedding,
        search_count
    )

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
