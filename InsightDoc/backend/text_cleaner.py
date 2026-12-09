# re Python ki built-in regular expression library hai. Iska use text mein specific patterns search ya replace karne ke liye hota hai
# .Hum ise multiple spaces aur extra blank lines ko clean karne ke liye use kar rahe hain.
import re


# Ye function ek text string leta hai aur uski unnecessary formatting clean karta hai.
def clean_text(text):
    """Remove unnecessary whitespace from extracted text."""

    if not text:
        return ""

    # Replace multiple spaces and tabs with a single space
    text = re.sub(r"[ \t]+", " ", text)

    # Remove spaces at the beginning and end of each line
    text = "\n".join(
        line.strip() for line in text.splitlines()
    )

    # Reduce three or more consecutive newlines to two
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()

# Hamare pdf_reader.py se har page ka data do sources se aata hai:
# - native_text — PDF se directly extracted text
# - images — embedded images ka OCR text
# Ye function dono ko ek page-wise text mein combine karta hai.
def combine_page_text(page):

    text_parts = []

    native_text = clean_text(page.get("native_text", ""))

    if native_text:
        text_parts.append(native_text)

    for image in page.get("images", []):
        ocr_text = clean_text(image.get("ocr_text", ""))

        if ocr_text:
            text_parts.append(ocr_text)

    return "\n\n".join(text_parts)

# Ye poore PDF ke pages par loop chalata hai aur har page ka cleaned text return karta hai.
def clean_extracted_pages(pages):


    cleaned_pages = []

    for page in pages:
        cleaned_pages.append({
            "page_number": page["page_number"],
            "text": combine_page_text(page)
        })

    return cleaned_pages
