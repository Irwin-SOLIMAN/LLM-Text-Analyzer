from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os
import json
import re
import logging

# Configure logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

OLLAMA_URL = os.getenv("OLLAMA_HOST", "http://localhost:11434")

app = FastAPI()

class AnalyzeRequest(BaseModel):
    text: str
    schema: dict

@app.post("/analyze")
def analyze(req: AnalyzeRequest):

    prompt = f"""
Tu es un assistant infirmier. À partir du texte suivant, remplis strictement le JSON fourni. Ne rajoute aucun champ et ne modifie pas le format JSON. Répond STRICTEMENT en JSON, sans texte supplémentaire.
Texte :
{req.text}
Structure JSON à remplir :
{json.dumps(req.schema, indent=2)}
"""
    logger.info(f"Prompt: {prompt}")
    
    try:
        response = requests.post(
            f"{OLLAMA_URL}/api/generate",
            json={
                "model": "mistral",
                "prompt": prompt,
                "stream": False
            },
            timeout=120
        )
        response.raise_for_status()
    except requests.RequestException as e:
        logger.error("Error contacting Ollama: %s", e)
        return {"error": str(e)}

    # Loguer la réponse brute
    raw_text = response.text
    logger.info("Ollama raw response:\n%s", raw_text[:1000])

    try:
        # La réponse d'Ollama contient un objet avec un champ "response"
        ollama_response = response.json()
        
        # Le texte généré est dans le champ "response"
        generated_text = ollama_response.get("response", "")
        logger.info("Generated text:\n%s", generated_text[:500])
        
        # Extraire le JSON du texte généré
        match = re.search(r'(\{.*\})', generated_text, re.DOTALL)
        if match:
            json_text = match.group(1)
            model_output = json.loads(json_text)
        else:
            logger.warning("No JSON found in generated text")
            model_output = {"raw_response": generated_text}
            
    except json.JSONDecodeError as e:
        logger.error("JSON decoding failed: %s", e)
        model_output = {"raw_response": raw_text}
    except Exception as e:
        logger.error("Unexpected error: %s", e)
        model_output = {"error": str(e), "raw_response": raw_text}

    return model_output