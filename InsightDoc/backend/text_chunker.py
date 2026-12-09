
def chunk_text(pages, chunk_size=200, overlap=40):
    """
    Divide cleaned page-wise text into overlapping chunks.

    Each chunk stores its text and source page information.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than 0")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "overlap must be non-negative and smaller than chunk_size"
        )

    words_with_pages = []

    for page in pages:
        page_number = page["page_number"]
        text = page.get("text", "")

        for word in text.split():
            words_with_pages.append((word, page_number))

    chunks = []
    start = 0

    while start < len(words_with_pages):

        end = min(start + chunk_size, len(words_with_pages))
        selected_words = words_with_pages[start:end]

        chunk_words = [
            word for word, page_number in selected_words
        ]

        source_pages = list(dict.fromkeys(
            page_number
            for word, page_number in selected_words
        ))

        chunks.append({
            "chunk_id": len(chunks) + 1,
            "text": " ".join(chunk_words),
            "source_pages": source_pages
        })

        if end == len(words_with_pages):
            break

        start = end - overlap

    return chunks
