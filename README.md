# Assistant IA local avec Docker Compose

## Présentation

Ce projet permet de déployer un assistant
d'intelligence artificielle local, sans clé API
ni compte externe.

## Technologies utilisées

- Docker
- Docker Compose
- Ollama
- Llama 3.2
- Python
- Streamlit

## Architecture

Le projet repose sur deux conteneurs :

- ollama : exécute le modèle d'intelligence artificielle.
- web : affiche l'interface utilisateur avec Streamlit.

Un volume Docker permet de conserver le modèle téléchargé.

## Installation et lancement

Construire et démarrer les conteneurs :

```bash
docker compose up -d --build
```

Télécharger le modèle :

```bash
docker compose exec ollama ollama pull llama3.2:1b
```

Vérifier les conteneurs :

```bash
docker compose ps
```

## Accès à l'application

http://localhost:8501

## Améliorations réalisées

- Prompt système configurable.
- Réponses en français, simples et concises.
- Gestion des erreurs de connexion et de modèle absent.
- Healthcheck pour vérifier la disponibilité d'Ollama.

## Arrêter l'application

```bash
docker compose down
```x