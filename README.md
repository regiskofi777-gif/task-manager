# Task Manager

Application full-stack de gestion de tâches.

## Stack

- **Backend** : FastAPI (Python 3.14), Pydantic v2
- **Base de données** : PostgreSQL (à venir, Semaine 6)
- **Frontend** : React (à venir, Semaine 7+)

## Structure du projet
task-manager/
├── backend/
│ ├── app/
│ │ ├── main.py # Point d'entrée FastAPI
│ │ ├── models.py # Modèles Pydantic
│ │ ├── routes.py # Routes CRUD
│ │ └── store.py # Stockage en mémoire (temporaire)
│ ├── tests/
│ │ └── test_tasks.py # Tests pytest
│ ├── conftest.py # Config pytest (sys.path)
│ ├── requirements.txt
│ └── pyproject.toml
└── README.md


## Lancer le backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload 
```

API disponible sur http://127.0.0.1:8000
Documentation Swagger : http://127.0.0.1:8000/docs

## Lancer un test
```bash
cd backend
source .venv/bin/activate
pytest tests/ -v
```

## API

Méthode	Route	Description
POST	/tasks	Créer une tâche
GET	/tasks	Lister les tâches
GET	/tasks/{id}	Consulter une tâche
PATCH	/tasks/{id}	Modifier une tâche
DELETE	/tasks/{id}	Supprimer une tâche
