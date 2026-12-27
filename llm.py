import requests
from config import OLLAMA_URL, MODEL_NAME


def ask_llm(prompt):

    data = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }
    try:
        response = requests.post(
        OLLAMA_URL,
        json=data,
        timeout=30
        )
        response.raise_for_status()

        return response.json()["response"]
    except requests.exceptions.ConnectionError:
            return "Error: Could not connect to Ollama. Make sure Ollama is running."
    
    except requests.exceptions.HTTPError:
            return "Error: Ollama returned an HTTP error. Check the API URL."
    except requests.exceptions.Timeout:
            return "Error: Ollama took too long to respond."
    except requests.exceptions.JSONDecodeError:
            return "Error: Ollama returned an invalid JSON response."