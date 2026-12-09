
from pdf_reader import extract_pdf
from text_cleaner import clean_extracted_pages


pdf_path = "../data/healthiq.pdf"

pages = extract_pdf(pdf_path)
cleaned_pages = clean_extracted_pages(pages)

print("Total cleaned pages:", len(cleaned_pages))

for page in cleaned_pages:
    print(f"\n--- Page {page['page_number']} ---")
    print(page["text"][:500])
