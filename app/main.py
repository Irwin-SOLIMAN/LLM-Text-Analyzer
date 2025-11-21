from fastapi import FastAPI
import logging

from models import AnalyzeRequest
from prompts import build_prompt
from config import LLM_MODELS, DEFAULT_MODEL
from services.ollama_client import call_ollama

app = FastAPI()
logger = logging.getLogger("main")

@app.post("/analyze")
def analyze(req: AnalyzeRequest):

    model_key = req.model if req.model else DEFAULT_MODEL
    model_to_use = LLM_MODELS.get(model_key, LLM_MODELS[DEFAULT_MODEL])

    prompt = build_prompt(
        req.instructions,
        req.text,
        req.schema
    )

    logger.info(f"Model used: {model_to_use}")
    logger.info(f"Prompt built:\n{prompt[:500]}")

    result = call_ollama(model_to_use, prompt)
    return result
