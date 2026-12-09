
from config import get_groq_api_key


api_key = get_groq_api_key()

print("Groq API key loaded successfully!")
print("API key length:", len(api_key))
