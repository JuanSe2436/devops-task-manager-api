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

## Jenkins CI

La Semana 2 agrega automatizacion CI con Jenkins y Docker Hub. Los archivos nuevos del pipeline son:

```text
jenkins/
|-- Dockerfile
|-- docker-compose.yml
`-- docker-entrypoint.sh
Jenkinsfile
```

Para levantar Jenkins localmente con Docker:

```powershell
cd jenkins
docker compose up -d --build
```

Luego abre `http://localhost:8080` y completa:

- Setup Wizard de Jenkins
- plugins recomendados
- plugins adicionales `Docker Pipeline`, `JUnit`, `Workspace Cleanup` y `Pipeline Stage View`
- credencial `dockerhub-creds`
- job tipo `Pipeline script from SCM`

## Kubernetes y Deploy

La Semana 3 agrega orquestacion local en Kubernetes con Docker Desktop y un quinto stage `Deploy` en Jenkins.

Archivos nuevos:

```text
k8s/
|-- namespace.yaml
|-- deployment.yaml
|-- service.yaml
|-- configmap.yaml
`-- hpa.yaml
```

Antes de ejecutar el stage `Deploy`:

1. Habilita Kubernetes en Docker Desktop.
2. Verifica que exista `C:\\Users\\sebas\\.kube\\config`.
3. Reconstruye Jenkins para que tenga `kubectl`:

```powershell
cd jenkins
docker compose up -d --build
```

El pipeline ahora ejecuta:

- `Checkout`
- `Test`
- `Build`
- `Push`
- `Deploy`

Comandos de verificacion local:

```powershell
kubectl get pods -n devops-project
kubectl get svc -n devops-project
kubectl get hpa -n devops-project
```

La API desplegada debe responder en `http://localhost/health` y `http://localhost/docs`.

## Endpoints

- `GET /health`
- `GET /tasks/`
- `POST /tasks/`
- `GET /tasks/{id}`
- `PUT /tasks/{id}`
- `DELETE /tasks/{id}`
