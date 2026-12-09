
from groq import Groq
from config import get_groq_api_key


# Initialize Groq client
client = Groq(
    api_key=get_groq_api_key()
)

# Send a test request to the AI model
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful AI assistant."
        },
        {
            "role": "user",
            "content": "Explain RAG in two simple sentences."
        }
    ],
    max_completion_tokens=150
)

# Extract the generated answer
answer = response.choices[0].message.content

print("\nGroq API connected successfully!")
print("\nAI Response:")
print(answer)
