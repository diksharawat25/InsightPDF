import json
import faiss
import numpy as np

from pathlib import Path
from sentence_transformers import SentenceTransformer


# 1. Locate storage directory
storage_dir = Path(__file__).parent / "storage"


# 2. Load FAISS index--> faiss.read_index: Saved FAISS index load karta hai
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


# 5. Get user question
question = input("\nEnter your question: ")


# 6. Convert question into embedding--->model.encode() :	User question ko vector mein convert karta hai
question_embedding = model.encode(
    [question],
    convert_to_numpy=True
)

question_embedding = question_embedding.astype("float32")


# 7. Normalize question embedding---> faiss.normalize_L2()	Question vector normalize karta hai
faiss.normalize_L2(question_embedding)


# 8. Search top 3 relevant chunks--->index.search()	Most similar vectors search karta hai
top_k = min(3, index.ntotal)

scores, indices = index.search(
    question_embedding,
    top_k
)


# 9. Display search results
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