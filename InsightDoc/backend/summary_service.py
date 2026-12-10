
import json
from pathlib import Path

from llm_service import generate_response


storage_dir = Path(__file__).parent / "storage"


def load_chunks():

    chunks_path = storage_dir / "chunks.json"

    if not chunks_path.is_file():
        raise FileNotFoundError(
            "chunks.json not found. Generate PDF embeddings first."
        )

    with open(
        chunks_path,
        "r",
        encoding="utf-8"
    ) as file:

        chunks = json.load(file)

    if not chunks:
        raise ValueError("No chunks available for summarization.")

    return chunks


def create_batches(chunks, batch_size=3):

    if batch_size < 1:
        raise ValueError("Batch size must be at least 1.")

    batches = []

    for start in range(0, len(chunks), batch_size):

        batches.append(
            chunks[start:start + batch_size]
        )

    return batches


def prepare_context(chunks):

    context_parts = []

    for chunk in chunks:

        pages = ", ".join(
            str(page) for page in chunk["source_pages"]
        )

        context_parts.append(
            f"Source pages: {pages}\n{chunk['text']}"
        )

    return "\n\n".join(context_parts)


def generate_pdf_summary(batch_size=3):

    chunks = load_chunks()

    batches = create_batches(
        chunks,
        batch_size
    )

    partial_summaries = []

    for index, batch in enumerate(batches, start=1):

        context = prepare_context(batch)

        question = """
        Extract the important information from this part
        of the uploaded PDF.

        Include relevant details about:
        - Main topic
        - Objectives
        - Methodology
        - Technologies and tools
        - Results and findings
        - Conclusion and future scope

        Keep important facts and names of technologies.
        Do not add information that is not in the context.
        Return only the extracted information.
        """

        partial_summary = generate_response(
            context=context,
            question=question
        )

        partial_summaries.append(partial_summary)

        print(
            f"Processed batch {index}/{len(batches)}"
        )

    combined_context = "\n\n".join(
        partial_summaries
    )

    final_question = """
    Create a clear and well-organized structured summary
    of the complete uploaded PDF using only the information
    provided in the context.

    Use these headings:

    1. Document Overview
    2. Main Objectives
    3. Methodology
    4. Technologies and Tools Used
    5. Key Findings / Results
    6. Conclusion
    7. Future Scope

    Instructions:
    - Use simple and understandable language.
    - Use bullet points wherever appropriate.
    - Include only information supported by the context.
    - Do not invent facts or technologies.
    - If a section's information is unavailable,
      write "Not specified in the uploaded PDF."
    - Avoid unnecessary repetition.
    """

    final_summary = generate_response(
        context=combined_context,
        question=final_question
    )

    source_pages = sorted({
        page
        for chunk in chunks
        for page in chunk["source_pages"]
    })

    return {
        "summary": final_summary,
        "total_chunks": len(chunks),
        "total_batches": len(batches),
        "source_pages": source_pages
    }
