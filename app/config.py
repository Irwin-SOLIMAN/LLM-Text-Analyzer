import os

OLLAMA_URL = os.getenv("OLLAMA_HOST", "http://localhost:11434")

# docker exec -it ollama bash && ollama pull llama3.1:8b-instruct-q4_K_M

LLM_MODELS = {
    "slow": "mistral",         # lent mais stable
    "medium": "qwen2.5:7b-instruct-q4_K_M", # équilibré
    "medium-2": "llama3" # rapide 
    # "medium": "mistral-nemo",  # équilibré
    # "fast": "lllama3.1:8b-instruct-q4_K_M" # performant 
}

DEFAULT_MODEL = "medium"
