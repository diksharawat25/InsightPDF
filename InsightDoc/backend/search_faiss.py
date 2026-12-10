import json
import faiss
import numpy as np

from pathlib import Path
from sentence_transformers import SentenceTransformer


storage_dir = Path(__file__).parent / "storage"


index = faiss.read_index(
    str(storage_dir / "faiss_index.index")
)


with open(
    storage_dir / "chunks.json",
    "r",
    encoding="utf-8"
) as file:
    chunks = json.load(file)


model = SentenceTransformer("all-MiniLM-L6-v2")


question = input("\nEnter your question: ")


question_embedding = model.encode(
    [question],
    convert_to_numpy=True
)

question_embedding = question_embedding.astype("float32")


faiss.normalize_L2(question_embedding)


top_k = min(3, index.ntotal)

scores, indices = index.search(
    question_embedding,
    top_k
)


print("\nRelevant PDF Content:\n")

for rank, (score, idx) in enumerate(
    zip(scores[0], indices[0]),
    start=1
):
    if idx == -1:
        continue

    chunk = chunks[int(idx)]

    print(f"Result {rank}")
    print("Chunk ID:", chunk["chunk_id"])
    print("Source Pages:", chunk["source_pages"])
    print("Similarity Score:", round(float(score), 4))
    print("Text:", chunk["text"][:500])
    print("-" * 60)