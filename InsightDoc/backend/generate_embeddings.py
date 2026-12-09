# argparse: Python ki built-in library hai jo terminal se arguments leti hai. Isse PDF ka path command ke through de sakte hain.
# Path: File path ko handle aur validate karne mein help karta hai.
# model.encode(): Har chunk ko numerical embedding mein convert karta hai.
# convert_to_numpy=True: Embeddings ko NumPy array mein return karta hai, jise baad mein similarity calculations aur vector search mein use kar sakte hain.
# show_progress_bar=True: Embeddings generate hote waqt progress dikhata hai.

import argparse
from pathlib import Path
import json
import numpy as np
from sentence_transformers import SentenceTransformer

from pdf_reader import extract_pdf
from text_cleaner import clean_extracted_pages
from text_chunker import chunk_text


# 1. Get the PDF path from the command line
parser = argparse.ArgumentParser(
    description="Generate embeddings for PDF text chunks"
)
parser.add_argument("pdf_path", help="Path to the PDF file")
args = parser.parse_args()

pdf_path = Path(args.pdf_path)

if not pdf_path.is_file():
    raise SystemExit(f"PDF file not found: {pdf_path}")


# 2. Extract text from the PDF
pages = extract_pdf(str(pdf_path))
print("Pages processed:", len(pages))


# 3. Clean and combine the extracted text
cleaned_pages = clean_extracted_pages(pages)


# 4. Divide the text into chunks
chunks = chunk_text(cleaned_pages)
print("Chunks generated:", len(chunks))

if not chunks:
    raise SystemExit("No text found to generate embeddings.")


# 5. Load the Sentence-BERT model
model = SentenceTransformer("all-MiniLM-L6-v2")


# 6. Generate one embedding for each chunk
chunk_texts = [chunk["text"] for chunk in chunks]

embeddings = model.encode(
    chunk_texts,
    convert_to_numpy=True,
    show_progress_bar=True
)


# 7. Create storage directory
storage_dir = Path(__file__).parent / "storage"
storage_dir.mkdir(exist_ok=True)

# 8. Save embeddings
embedding_path = storage_dir / "embeddings.npy"

np.save(embedding_path, embeddings)

# 9. Save chunk metadata
chunks_path = storage_dir / "chunks.json"

with open(chunks_path, "w", encoding="utf-8") as file:
    json.dump(chunks, file, indent=4, ensure_ascii=False)

# 10. Display saved information
print("\nEmbeddings saved at:", embedding_path)
print("Chunks saved at:", chunks_path)

print("\nEmbedding shape:", embeddings.shape)
print("Total chunks saved:", len(chunks))