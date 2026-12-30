import os

from openai import OpenAI


def get_ollama_client():
    OLLAMA_BASE_URL = "http://localhost:11434/v1"
    ollama_client = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")

    return ollama_client


def get_gemini_client():
    GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"
    google_api_key = os.getenv("GOOGLE_API_KEY")

    if google_api_key:
        gemini_client = OpenAI(api_key=google_api_key, base_url=GEMINI_BASE_URL)
    else:
        print("Failed to create Gemini Client. GOOGLE_API_KEY not found!")

    return gemini_client
