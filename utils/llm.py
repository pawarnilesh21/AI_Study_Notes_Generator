import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# ── Groq API Key ─────────────────────────────────────────────────────────────
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("❌ GROQ_API_KEY not found. Please check your .env file")

API_URL = "https://api.groq.com/openai/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json",
}


def call_llm(prompt: str, max_tokens: int = 1024) -> str:
    """
    Send a prompt to the Groq API and return the response text.
    Model: llama-3.3-70b-versatile
    """
    payload = {
        "model": "llama-3.3-70b-versatile",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "max_tokens": max_tokens,
        "temperature": 0.7,
    }

    try:
        response = requests.post(API_URL, headers=HEADERS, json=payload, timeout=60)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"].strip()

    except requests.exceptions.RequestException as e:
        return f"⚠️ API Error: {str(e)}\n\nCheck your API key or internet connection"
    except (KeyError, IndexError) as e:
        return f"⚠️ Response parse error: {str(e)}"