import json

DEFAULT_PROMPT = """
Tu es un assistant infirmier. À partir du texte suivant, remplis strictement le JSON fourni.

RÈGLES STRICTES :
- Ne modifie jamais le texte d'origine.
- Préserve exactement tous les chiffres et caractères spéciaux (/, -, :, ., etc.).
- Si une valeur apparaît comme "135/85", elle doit être copiée telle quelle.
- Ne dérive pas, ne reformate pas, ne calcule rien.
- Réponds uniquement avec du JSON valide, sans texte ni champs supplémentaires.
"""

def build_prompt(user_prompt: str | None, text: str, schema: dict):
    base = user_prompt if user_prompt else DEFAULT_PROMPT

    return f"""
{base}

<<<TEXT
{text}
TEXT

Structure JSON à remplir :
{json.dumps(schema, indent=2)}
"""
