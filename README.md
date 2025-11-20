# LLM-Text-Analyzer

LLM-Text-Analyzer est une application FastAPI qui permet d’analyser un texte donné et de le transformer en JSON structuré à l’aide d’un modèle LLM (Ollama).

---

## Prérequis

- Docker & Docker Compose installés
- Ollama LLM accessible (par défaut sur `http://localhost:11434`)
- **Modèle Mistral 7B Instruct téléchargé dans Ollama**

> ⚠️ Le projet **ne contient pas le modèle**, donc chaque utilisateur devra le télécharger de son côté avec Ollama :
>
> ```bash
> ollama pull mistral
> ```

---

## Structure du projet

- FastAPI avec un endpoint `/analyze` qui s'interface avec le service ollama `/api/generate` (modèle Mistral 7B Instruct)

---

## Lancer l’application

1. **Construire et démarrer les containers :**

```bash
docker compose down
docker compose up -d --build

```

## Utiliser l'API

Exemple de JSON

````{
  "text": "Le texte à analyser...",
  "schema": {
    "champ1": "",
    "champ2": ""
  }
}```

````
