import urllib.request
import json
from app.services.prompts import SYSTEM_PROMPT

# Ollama runs locally on port 11434 by default
OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "llama3.2:latest"  # Free, runs locally — no API key needed


def query_claude(prompt_template: str, user_input: str) -> str:
    """
    Send a prompt to local Ollama instance.
    Completely free — no API key, no internet, no billing.
    Runs 100% on the user's machine.
    """
    try:
        formatted_prompt = f"{SYSTEM_PROMPT}\n\n{prompt_template.format(input=user_input)}"

        payload = json.dumps({
            "model": OLLAMA_MODEL,
            "prompt": formatted_prompt,
            "stream": False
        }).encode("utf-8")

        req = urllib.request.Request(
            OLLAMA_URL,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urllib.request.urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
            return result.get("response", "No response from model.")

    except ConnectionRefusedError:
        raise RuntimeError(
            "Ollama is not running. Please start it with: ollama serve"
        )
    except Exception as e:
        raise RuntimeError(f"Ollama error: {str(e)}")
