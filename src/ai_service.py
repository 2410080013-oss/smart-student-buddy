
from google import genai
from google.genai import types
from src.config import GEMINI_API_KEY


def ask_gemini(question: str) -> str:

    if not question.strip():
        return "Please enter a question."

    if not GEMINI_API_KEY:
        raise ValueError(
            "Gemini API key is missing. Please add GEMINI_API_KEY to your .env file."
        )

    client = genai.Client(
        api_key=GEMINI_API_KEY,
        http_options=types.HttpOptions(timeout=60000)
    )

    prompt = f"""
You are Smart Student Buddy, a helpful AI assistant.

Explain answers in simple language with examples.

Student's question:
{question}
"""

    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=prompt
    )

    return response.text or "No answer was generated."
