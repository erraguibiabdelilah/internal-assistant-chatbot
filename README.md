# Chatbot Assistant Interne

## Présentation

Le Chatbot Assistant Interne est une application basée sur une architecture **RAG (Retrieval-Augmented Generation)** permettant de répondre aux questions des collaborateurs en s'appuyant sur la documentation interne de l'entreprise.

Le chatbot exploite une base de connaissances constituée de documents métiers (PDF, DOCX, Markdown, etc.) afin de fournir des réponses contextualisées et fiables.

L'application s'appuie sur une base vectorielle (Qdrant) pour la recherche sémantique et sur un modèle de langage (LLM) pour la génération des réponses.

---

# Architecture du projet

```text
chatbot/
│
├── assets/
│
├── core/
|
├── models/
│
├── schemas/
│
├── services/
│
├── routes/
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Description des dossiers

## assets/

Contient les fichiers temporaires utilisés durant le traitement des documents 

---

## core/

Contient toute la configuration de l'application.

---

## models/

Contient les modèles représentant les données enregistrées dans MongoDB.

---

## schemas/

Contient les **DTO (Data Transfer Objects)** utilisés par FastAPI.

---

## services/

Contient toute la logique métier de l'application.

---

## routes/

- Contient les endpoints de l'API.
- Chaque route expose une fonctionnalité du chatbot,
- Les routes délèguent les traitements aux services.

---

## main.py

Point d'entrée de l'application.
---

# Installation

## 1. Cloner le dépôt

```bash
git clone <repository_url>

cd chatbot
```

---

## 2. Configurer les variables d'environnement

Créer un fichier `.env` à partir du modèle fourni.

```bash
cp .env.example .env
```

---

## 3. Démarrer les services

```bash
docker compose up -d
```

Les services suivants seront lancés :

- MongoDB
- Qdrant

---

## 4. Créer un environnement virtuel

Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

---

## 5. Installer les dépendances

```bash
pip install -r requirements.txt
```

---

## 6. Lancer l'application

```bash
uvicorn main:app --reload
```

Le serveur sera disponible sur :

```
http://localhost:8000
```

---

# Variables d'environnement

Les variables nécessaires sont décrites dans :

```
.env.example
```

---

# Auteurs

- Safia AIT HAMMOUD
- Abdelilah ERRAGUIBI


