import requests
import json
import re
import logging
from config import OLLAMA_URL

logger = logging.getLogger("ollama")

def call_ollama(model: str, prompt: str):
    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )
        response.raise_for_status()
    except requests.RequestException as e:
        logger.error("Error contacting Ollama: %s", e)
        return {"error": str(e)}

    raw_text = response.text
    logger.info("Ollama raw response: %s", raw_text[:800])

    try:
        ollama_response = response.json()
        generated_text = ollama_response.get("response", "")

        match = re.search(r'(\{.*\})', generated_text, re.DOTALL)
        if match:
            return json.loads(match.group(1))
        return {"raw_response": generated_text}

    except Exception as e:
        logger.error("Parsing error: %s", e)
        return {"error": str(e), "raw_response": raw_text}
