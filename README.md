# DevOps Task Manager API

Proyecto de la Actividad de aprendizaje 2: API REST con FastAPI, SQLite, SQLAlchemy 2.0, Pydantic v2, 11 pruebas de integracion y contenedorizacion con Docker.

## Estructura

```text
devops-task-manager-api/
|-- app/
|   |-- database.py
|   |-- main.py
|   |-- models.py
|   `-- routers/
|       `-- tasks.py
|-- data/
|-- tests/
|   `-- test_tasks.py
|-- Dockerfile
|-- docker-compose.yml
|-- requirements.txt
`-- seed.py
```

## Requisitos

- Python 3.10 o superior
- Docker Desktop opcional para la ejecucion en contenedor

## Instalacion local

En Windows con Python Launcher:

```powershell
py -m pip install -r requirements.txt
py seed.py
py -m uvicorn app.main:app --reload
```

En entornos donde `py` no exista:

```powershell
python -m pip install -r requirements.txt
python seed.py
python -m uvicorn app.main:app --reload
```

Swagger UI queda disponible en `http://127.0.0.1:8000/docs`.

## Pruebas

```powershell
py -m pytest tests/ -v
```

Los tests usan `sqlite:///:memory:` y `StaticPool`, por lo que no modifican la base de datos de desarrollo.

## Docker

```powershell
docker build -t devops-task-api:local .
docker run -p 8000:8000 devops-task-api:local
docker compose up --build
```

## Endpoints

- `GET /health`
- `GET /tasks/`
- `POST /tasks/`
- `GET /tasks/{id}`
- `PUT /tasks/{id}`
- `DELETE /tasks/{id}`

