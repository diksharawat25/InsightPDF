
from concept_service import extract_important_concepts

result = extract_important_concepts()

print("\n========== CONCEPT EXTRACTION INFO ==========")

print("Total Concepts:", result["total_concepts"])

print("\n========== IMPORTANT CONCEPTS ==========")

for index, concept in enumerate(result["concepts"], start=1):

    print(f"\n{index}. {concept['name']}")

    print("Category:", concept["category"])

    print("Explanation:", concept["explanation"])

    print("Source Pages:", concept["source_pages"])
