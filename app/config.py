import os

OLLAMA_URL = os.getenv("OLLAMA_HOST", "http://localhost:11434")

LLM_MODELS = {
    "slow": "mistral",         # lent mais stable
    "medium": "mistral-nemo",  # équilibré
    "fast": "llama3.1:8b"         # performant // docker exec -it ollama bash && ollama pull  llama3.1:8b
}

DEFAULT_MODEL = "medium"
