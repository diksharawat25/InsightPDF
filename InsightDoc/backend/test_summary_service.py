
from summary_service import generate_pdf_summary


# Generate structured PDF summary
result = generate_pdf_summary(batch_size=3)


print("\n========== SUMMARY INFORMATION ==========")

print("Total Chunks:", result["total_chunks"])
print("Total Batches:", result["total_batches"])
print("Source Pages:", result["source_pages"])


print("\n========== STRUCTURED PDF SUMMARY ==========")

print(result["summary"])
