
from retrieval_service import search_chunks
from llm_service import generate_response


def answer_question(question, top_k=3):

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question cannot be empty.")


    retrieved_chunks = search_chunks(
        question,
        top_k=top_k
    )

 
    if not retrieved_chunks:
        return {
            "question": question,
            "answer": "No relevant information found in the uploaded PDF.",
            "sources": []
        }

    context_parts = []

    for chunk in retrieved_chunks:

        pages = ", ".join(
            str(page) for page in chunk["source_pages"]
        )

        context_parts.append(
            f"Page(s): {pages}\n{chunk['text']}"
        )

    context = "\n\n".join(context_parts)

    answer = generate_response(
        context=context,
        question=question
    )

    sources = []

    for chunk in retrieved_chunks:

        sources.append({
            "chunk_id": chunk["chunk_id"],
            "source_pages": chunk["source_pages"],
            "similarity_score": chunk["similarity_score"]
        })


    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }
