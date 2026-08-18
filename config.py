import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY or not GROQ_API_KEY.strip():
    raise ValueError(
        "GROQ_API_KEY is missing or empty in the .env file. "
        "Please ensure GROQ_API_KEY is set in your .env file."
    )
