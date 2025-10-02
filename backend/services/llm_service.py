import ollama

def query_llm(prompt: str, model: str = "gemma3:12b") -> str:
    """
    Send prompt to local LLM with Ollama and return response
    """
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]