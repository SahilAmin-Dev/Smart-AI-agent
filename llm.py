import requests
from config import OLLAMA_URL, MODEL_NAME


def ask_llm(prompt):

    data = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(
        OLLAMA_URL,
        json=data,
        timeout=30
    )

    return response.json()["response"]