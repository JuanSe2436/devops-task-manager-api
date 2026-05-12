"""Seed data loader for the development SQLite database."""

from __future__ import annotations

import sys

from app.database import Base, SessionLocal, TaskDB, engine

TASKS: list[dict[str, str | bool]] = [
    {
        "title": "Crear estructura FastAPI",
        "description": "Scaffolding del proyecto, requirements.txt y app/",
        "completed": True,
    },
    {
        "title": "Configurar base de datos SQLite",
        "description": "Motor SQLAlchemy 2.0, SessionLocal y dependencia get_db()",
        "completed": True,
    },
    {
        "title": "Implementar CRUD de tareas",
        "description": "GET, POST, PUT y DELETE bajo el prefijo /tasks",
        "completed": True,
    },
    {
        "title": "Tests con pytest",
        "description": "11 tests con BD aislada usando dependency override",
        "completed": True,
    },
    {
        "title": "Dockerfile multistage",
        "description": "Imagen slim con usuario sin privilegios",
        "completed": False,
    },
    {
        "title": "Configurar docker-compose",
        "description": "Entorno de desarrollo con hot-reload para FastAPI",
        "completed": False,
    },
    {
        "title": "Publicar imagen en Docker Hub",
        "description": "Paso esperado para la siguiente etapa del curso",
        "completed": False,
    },
    {
        "title": "Configurar Jenkins",
        "description": "Jenkins LTS con pipelines para integracion continua",
        "completed": False,
    },
    {
        "title": "Definir manifiestos Kubernetes",
        "description": "Liveness y readiness probes usando /health",
        "completed": False,
    },
    {
        "title": "Agregar monitoreo",
        "description": "Preparar observabilidad para la orquestacion final",
        "completed": False,
    },
]


def seed() -> None:
    """Populate the database if it does not contain tasks yet."""
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    try:
        if db.query(TaskDB).count() > 0:
            print("La base de datos ya contiene registros. Usa --force para reiniciar.")
            return

        for task in TASKS:
            db.add(TaskDB(**task))

        db.commit()
        print("Seed completado: 10 tareas insertadas.")
    finally:
        db.close()


def seed_force() -> None:
    """Reset the table and insert the default seed data again."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    try:
        for task in TASKS:
            db.add(TaskDB(**task))

        db.commit()
        print("Base de datos reiniciada.")
        print("Seed completado: 10 tareas insertadas.")
    finally:
        db.close()


if __name__ == "__main__":
    if "--force" in sys.argv:
        seed_force()
    else:
        seed()

