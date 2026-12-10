
from groq import Groq
from config import get_groq_api_key

client = Groq(
    api_key=get_groq_api_key()
)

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

answer = response.choices[0].message.content

print("\nGroq API connected successfully!")
print("\nAI Response:")
print(answer)
