# NoSQL Explorer - ESIEA 2024-2025

Application Streamlit pour explorer MongoDB et Neo4j autour de 30 questions analytiques.

## Architecture

Le projet est maintenant organisé autour de deux zones claires :

- `app/` : code Python (front + back + config)
- `docker/` : image, scripts de demarrage, init DB

```
nosql_app/
├── app/
│   ├── back/
│   │   ├── database.py
│   │   ├── queries/
│   │   │   ├── base.py
│   │   │   ├── service.py
│   │   │   └── questions/
│   │   │       ├── mongo/
│   │   │       │   └── q01.py ... q13.py
│   │   │       ├── neo4j/
│   │   │       │   ├── _cypher.py
│   │   │       │   └── q14.py ... q26.py
│   │   │       └── cross/
│   │   │           └── q27.py ... q30.py
│   │   └── services/
│   │       └── import_to_neo4j.py
│   ├── conf/
│   │   └── settings.py
│   ├── front/
│   │   ├── main.py
│   │   ├── pages/
│   │   │   ├── home.py
│   │   │   ├── mongodb_page.py
│   │   │   ├── neo4j_page.py
│   │   │   └── cross_page.py
│   │   └── styles/
│   │       ├── theme-light.css
│   │       └── theme-dark.css
│   └── utils/
│       └── ui.py
├── docker/
│   ├── Dockerfile
│   ├── entrypoint.sh
│   └── init/
│       └── mongo-init.js
├── docker-compose.yml
├── movies.json
├── requirements.txt
└── streamlit_app.py
```

Le point d'entrée Streamlit est `streamlit_app.py`.

Chaque question est isolée dans un fichier dédié (`q01.py`, `q02.py`, etc.), contient son libellé (`question`) et est executée via un registre unique (`app/back/queries/service.py`).

## Lancement avec Docker (recommande)

Pré-requis:

- Docker Desktop installé
- `movies.json` présent à la racine

```bash
docker compose up --build
```

Services exposés:

- Streamlit: http://localhost:8501
- Mongo Express: http://localhost:8081 (admin / admin123)
- Neo4j Browser: http://localhost:7474 (neo4j / neo4j123)

Arret:

```bash
docker compose down
docker compose down -v
```

## Lancement local (sans Docker)

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Variables d'environnement

Les variables sont lues dans `app/conf/settings.py`:

- `MONGO_URI`
- `MONGO_DB_NAME`
- `NEO4J_URI`
- `NEO4J_USER`
- `NEO4J_PASSWORD`

## Import MongoDB -> Neo4j

Script principal:

```bash
python -m app.back.services.import_to_neo4j
```

Le script est aussi lancé automatiquement au démarrage Docker si Neo4j est vide.
