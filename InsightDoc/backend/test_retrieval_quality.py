
from retrieval_service import search_chunks


# Questions for retrieval quality testing
test_questions = [
    "Which technologies, tools and datasets are used in HealthIQ?",
    "What future features and improvements are proposed for HealthIQ?"
]


for question in test_questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)

    # Retrieve top 5 relevant chunks
    results = search_chunks(
        question,
        top_k=5
    )

    print("\nRETRIEVED RESULTS:")

    for chunk in results:

        print("\n" + "-" * 60)

        print("Chunk ID:", chunk["chunk_id"])
        print("Pages:", chunk["source_pages"])
        print(
            "Similarity Score:",
            round(chunk["similarity_score"], 4)
        )

        print("\nFull Chunk Text:")
        print(chunk["text"])
