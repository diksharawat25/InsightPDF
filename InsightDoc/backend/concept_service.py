
import json
import re
from pathlib import Path

from llm_service import generate_response

storage_dir = Path(__file__).parent / "storage"


def load_chunks():

    chunks_path = storage_dir / "chunks.json"

    if not chunks_path.is_file():
        raise FileNotFoundError(
            "chunks.json not found. Generate PDF embeddings first."
        )

    with open(chunks_path, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    if not chunks:
        raise ValueError("No PDF content available.")

    return chunks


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



def parse_json_response(response):

    if not isinstance(response, str) or not response.strip():
        raise ValueError(
            "LLM returned an empty response. "
            "Check the LLM response or API request."
        )

    response = response.strip()


    response = re.sub(
        r"^```(?:json)?\s*|\s*```$",
        "",
        response,
        flags=re.IGNORECASE
    ).strip()

    try:
        return json.loads(response)

    except json.JSONDecodeError:

        start = response.find("{")
        end = response.rfind("}")

        if start == -1 or end == -1:
            raise ValueError(
                "LLM response does not contain a JSON object. "
                f"Response received: {response[:500]!r}"
            )

        try:
            return json.loads(response[start:end + 1])

        except json.JSONDecodeError as error:
            raise ValueError(
                f"Invalid JSON returned by LLM: {error}"
            ) from error



def validate_concepts(concepts, available_pages):

    if not isinstance(concepts, list):
        raise ValueError("Concepts must be returned as a list.")

    validated_concepts = []
    seen_names = set()

    for concept in concepts:

        if not isinstance(concept, dict):
            continue

        name = concept.get("name")
        category = concept.get("category")
        explanation = concept.get("explanation")
        source_pages = concept.get("source_pages")

        if not all(
            isinstance(value, str) and value.strip()
            for value in (name, category, explanation)
        ):
            continue

        if not isinstance(source_pages, list):
            continue

        valid_pages = []

        for page in source_pages:
            if (
                isinstance(page, int)
                and not isinstance(page, bool)
                and page in available_pages
                and page not in valid_pages
            ):
                valid_pages.append(page)

        if not valid_pages:
            continue

        normalized_name = name.strip().lower()

        if normalized_name in seen_names:
            continue

        seen_names.add(normalized_name)

        validated_concepts.append({
            "name": name.strip(),
            "category": category.strip(),
            "explanation": explanation.strip(),
            "source_pages": sorted(valid_pages)
        })

    return validated_concepts


def extract_important_concepts():

    chunks = load_chunks()

    context = prepare_context(chunks)

    available_pages = {
        page
        for chunk in chunks
        for page in chunk["source_pages"]
    }

    question = """
    Identify the important concepts from the uploaded PDF.

    Focus on:
    - Important technical terms
    - Definitions and key ideas
    - Technologies, tools and frameworks
    - Algorithms, methods and techniques
    - Important datasets and models
    - Major processes and findings

    For each concept:
    1. Give a short and meaningful name.
    2. Assign a suitable category.
    3. Explain it in simple and clear language.
    4. Mention the exact source page number(s) where it appears.

    Important rules:
    - Use ONLY information explicitly present in the context.
    - Do not add outside knowledge or assumptions.
    - Do not invent concepts or page numbers.
    - Avoid duplicate concepts.
    - Prefer meaningful concepts over ordinary words.

    Return ONLY valid JSON in this structure:

    {
        "concepts": [
            {
                "name": "Concept name",
                "category": "Technology",
                "explanation": "Short explanation",
                "source_pages": [1, 2]
            }
        ]
    }
    """

    response = generate_response(
        context=context,
        question=question
    )

    data = parse_json_response(response)

    concepts = validate_concepts(
        data.get("concepts"),
        available_pages
    )

    if not concepts:
        raise ValueError(
            "No valid concepts could be extracted from the PDF."
        )

    return {
        "total_concepts": len(concepts),
        "concepts": concepts
    }
