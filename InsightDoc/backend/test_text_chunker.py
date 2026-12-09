
from pdf_reader import extract_pdf
from text_cleaner import clean_extracted_pages
from text_chunker import chunk_text


pdf_path = "../data/ASSIGNMENT.pdf"

pages = extract_pdf(pdf_path)
cleaned_pages = clean_extracted_pages(pages)

chunks = chunk_text(
    cleaned_pages,
    chunk_size=200,
    overlap=40
)

print("Total pages:", len(cleaned_pages))
print("Total chunks:", len(chunks))

for chunk in chunks:
    print("\n----------------------------")
    print("Chunk ID:", chunk["chunk_id"])
    print("Source pages:", chunk["source_pages"])
    print("Word count:", len(chunk["text"].split()))
    print("Text preview:")
    print(chunk["text"][:300])
