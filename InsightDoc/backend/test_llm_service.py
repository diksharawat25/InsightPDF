
from llm_service import generate_response


# Sample PDF context
context = """
Machine Learning is a branch of Artificial Intelligence.

It allows computers to learn patterns from data
and make predictions without being explicitly programmed.

Common applications include recommendation systems,
fraud detection and image recognition.
"""


# User question
question = "Who invented Machine Learning?"


# Generate answer
answer = generate_response(context, question)


# Display result
print("\nPDF Context:")
print(context)

print("\nUser Question:")
print(question)

print("\nGenerated Answer:")
print(answer)
