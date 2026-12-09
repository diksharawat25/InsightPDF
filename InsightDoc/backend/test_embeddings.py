# util: Sentence Transformers ki utility module hai.
# util.cos_sim(): Do embeddings ki cosine similarity calculate karta hai.
# embeddings[0]: Pehle sentence ka vector.
# embeddings[1]: Dusre sentence ka vector.
# .item(): Single numerical tensor value ko normal Python number mein convert karta hai.
# round(..., 4): Result ko 4 decimal places tak display karta hai.



from sentence_transformers import SentenceTransformer
from sentence_transformers import util
# Load a pretrained sentence embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "Machine learning learns patterns from data.",
    "AI systems identify useful patterns.",
    "I enjoy reading novels."
]

# Convert sentences into numerical vectors
embeddings = model.encode(sentences)

print("Number of sentences:", len(sentences))
print("Embedding shape:", embeddings.shape)

print("\nFirst sentence embedding:")
print(embeddings[0])

similarity_1 = util.cos_sim(
    embeddings[0],
    embeddings[1]
)

similarity_2 = util.cos_sim(
    embeddings[0],
    embeddings[2]
)

print("\nSimilarity between Sentence 1 and 2:")
print(round(similarity_1.item(), 4))

print("\nSimilarity between Sentence 1 and 3:")
print(round(similarity_2.item(), 4))

