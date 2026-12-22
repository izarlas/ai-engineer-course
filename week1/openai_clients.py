from openai import OpenAI


def get_ollama_client(): 
    OLLAMA_BASE_URL = "http://localhost:11434/v1"
    ollama_client = OpenAI(base_url=OLLAMA_BASE_URL, api_key='ollama')

    return ollama_client