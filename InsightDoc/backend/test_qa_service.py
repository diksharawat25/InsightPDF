
from qa_service import answer_question
from retrieval_service import search_chunks


# Different types of questions to test RAG
test_questions = [
    "What is the main topic of this document?",
    "What technologies are used in this project?",
    "What is the purpose of sentiment analysis?",
    "What are the future improvements suggested in this project?",
    "Who invented Machine Learning?"
]


for question in test_questions:

    print("\n" + "=" * 60)
    print("QUESTION:", question)

    # Step 1: Retrieve relevant chunks
    retrieved_chunks = search_chunks(
        question,
        top_k=3
    )

    print("\n--- RETRIEVED CHUNKS ---")

    for chunk in retrieved_chunks:

        print("\nChunk ID:", chunk["chunk_id"])
        print("Pages:", chunk["source_pages"])
        print("Similarity Score:", round(
            chunk["similarity_score"], 4
        ))
        print("Text:", chunk["text"][:300])

    # Step 2: Generate final answer
    result = answer_question(
        question,
        top_k=3
    )

    print("\n--- GENERATED ANSWER ---")
    print(result["answer"])

    print("\n--- SOURCES ---")

    for source in result["sources"]:
        print(
            "Chunk:", source["chunk_id"],
            "| Pages:", source["source_pages"]
        )
