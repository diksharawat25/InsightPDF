
import os
from pathlib import Path
from dotenv import load_dotenv


# Get the backend directory path
BASE_DIR = Path(__file__).resolve().parent

# Load environment variables from backend/.env
load_dotenv(BASE_DIR / ".env")


def get_groq_api_key():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY not found. Please check your .env file."
        )

    return api_key
