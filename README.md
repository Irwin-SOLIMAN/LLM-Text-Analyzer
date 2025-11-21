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

```
{
  "model": "medium",
  "text": "Patient présente une douleur abdominale modérée depuis ce matin. Température légèrement élevée à 38,1°C. Demande de l’eau et se plaint de nausées. A reçu 1 comprimé de paracétamol à 8h ainsi que du la morphine à 15h00. Mobilité réduite, marche difficile. Signes vitaux stables sinon. Informer le médecin si aggravation. Besoin de changer le pansement au genou droit demain matin. Tension à 135 85",
  "schema": {
    "patient_status": {
      "pain": "",
      "location": "",
      "vital_signs": {
        "temperature": null,
        "blood_pressure": null,
        "heart_rate": null
      },
      "mobility": ""
    },
    "symptoms": [],
    "medication_administered": [
      {
        "name": "",
        "dose": "",
        "time": ""
      }
    ],
    "requests": [],
    "instructions": []
  }
}
```
