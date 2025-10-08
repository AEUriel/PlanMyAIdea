import ollama
from dotenv import load_dotenv
import os

load_dotenv()

model = os.getenv('MODEL_NAME')

def query_llm(prompt: str, model: str) -> str:
    """
    Send prompt to local LLM with Ollama and return response
    """
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]